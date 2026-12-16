"""Train one experiment (model x feature representation); keeps the best checkpoint by dev CER.

Checkpoints:
  checkpoints/<name>.pt       best by dev-subset CER (same format as before; used by 04/06/app)
  checkpoints/<name>_last.pt  latest state incl. optimizer, for --resume after a session limit

Time budget: with --max_hours the LR schedule is fitted to the time available. After the first
evaluation the script measures seconds/step + evaluation cost and sets the total number of steps so that
warm-up + cosine decay END before the budget runs out (instead of stopping mid-schedule at a high LR).
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import argparse
import json
import math
import time

import pandas as pd
import torch
import torch.nn.functional as F

from franco2egy import config
from franco2egy.infer import save_checkpoint, transliterate, get_device
from franco2egy.metrics import evaluate
from franco2egy.models import FEATURES, build_model
from franco2egy.torch_data import PairDataset, collate, make_batches
from franco2egy.vocab import Vocab, load_vocabs

ap = argparse.ArgumentParser()
ap.add_argument("--name", required=True)
ap.add_argument("--model", choices=["lstm", "transformer", "ctc", "bilstm_ctc"], default=None)
ap.add_argument("--features", choices=FEATURES, default=None)
ap.add_argument("--epochs", type=int, default=8)
ap.add_argument("--batch_size", type=int, default=16)
ap.add_argument("--lr", type=float, default=None)
ap.add_argument("--warmup", type=int, default=500, help="warm-up steps")
ap.add_argument("--label_smoothing", type=float, default=0.05)
ap.add_argument("--loss_trunc", type=float, default=0.0,
                help="loss truncation: ignore this fraction of highest-loss examples in each batch (noisy pairs: "
                     "MSA translations, extra sentences, misalignments). 0 = off")
ap.add_argument("--loss_trunc_after", type=int, default=0, help="start loss truncation after N steps")
ap.add_argument("--max_train_rows", type=int, default=0, help="0 = all rows")
ap.add_argument("--dev_eval_rows", type=int, default=3000, help="dev SEGMENTS used for checkpoint selection")
ap.add_argument("--eval_every", type=int, default=0, help="evaluate/save every N steps (0 = once per epoch)")
ap.add_argument("--max_hours", type=float, default=0, help="time budget; LR schedule is fitted to it (0 = none)")
ap.add_argument("--init_ckpt", default=None, help="warm start: weights+vocab+architecture from this checkpoint")
ap.add_argument("--resume", default=None, help="continue a run from its <name>_last.pt")
ap.add_argument("--amp", action="store_true", help="fp16 mixed precision (CUDA only)")
ap.add_argument("--num_workers", type=int, default=0, help="keep 0 on macOS/Windows (spawn start method)")
ap.add_argument("--seed", type=int, default=config.SEED)
# architecture (ignored with --init_ckpt / --resume, which bring their own)
ap.add_argument("--emb_dim", type=int, default=128)
ap.add_argument("--hid", type=int, default=256)
ap.add_argument("--layers", type=int, default=2)
ap.add_argument("--d_model", type=int, default=256)
ap.add_argument("--heads", type=int, default=4)
ap.add_argument("--enc_layers", type=int, default=3)
ap.add_argument("--dec_layers", type=int, default=3)
ap.add_argument("--ff", type=int, default=1024)
ap.add_argument("--up", type=int, default=2, help="ctc: output slots per input character")
ap.add_argument("--up_layers", type=int, default=3, help="ctc: encoder layers after upsampling")
ap.add_argument("--dropout", type=float, default=None)
a = ap.parse_args()

torch.manual_seed(a.seed)
dev_ = get_device()
P = config.PROCESSED_DIR
T0 = time.time()

# ---------------------------------------------------------------- model, vocab, state
state = None
if a.resume or a.init_ckpt:
    state = torch.load(a.resume or a.init_ckpt, map_location="cpu", weights_only=False)
    sv, tv, wv = Vocab(state["src_vocab"]), Vocab(state["tgt_vocab"]), Vocab(state["word_vocab"])
    cfg = state["cfg"]
    print(f"loaded {'resume' if a.resume else 'init'} checkpoint: {a.resume or a.init_ckpt} | cfg={cfg}")
else:
    if not (a.model and a.features):
        raise SystemExit("--model and --features are required for a run from scratch")
    sv, tv, wv = load_vocabs(P / "vocab.json")
    cfg = dict(model=a.model, features=a.features, emb_dim=a.emb_dim, hid=a.hid, layers=a.layers,
               d_model=a.d_model, heads=a.heads, enc_layers=a.enc_layers, dec_layers=a.dec_layers, ff=a.ff,
               up=a.up, up_layers=a.up_layers,
               dropout=a.dropout if a.dropout is not None else (0.2 if a.model in ("lstm", "bilstm_ctc") else 0.1),
               emb_scale=False)
is_ctc = cfg["model"] in ("ctc", "bilstm_ctc")
model = build_model(cfg, len(sv), len(tv), len(wv)).to(dev_)
if state is not None:
    model.load_state_dict(state["model_state"])
print("parameters:", sum(p.numel() for p in model.parameters()))

# ---------------------------------------------------------------- data
train = pd.read_csv(P / "train_segments.csv", dtype=str, keep_default_na=False)
dev = pd.read_csv(P / "dev_segments.csv", dtype=str, keep_default_na=False)
train = train[(train.src.str.len() <= config.MAX_TRAIN_SRC_CHARS) & (train.src.str.len() > 0) &
              (train.tgt.str.len() <= config.MAX_TRAIN_TGT_CHARS) & (train.tgt.str.len() > 0)]
if a.max_train_rows:
    train = train.sample(min(a.max_train_rows, len(train)), random_state=a.seed)
dev_sub = dev.sample(min(a.dev_eval_rows, len(dev)), random_state=a.seed)
print(f"train segments: {len(train)} | dev segments for selection: {len(dev_sub)} | device: {dev_}", flush=True)
ds = PairDataset(train.src, train.tgt, sv, tv, wv if cfg["features"] == "charword" else None)
del train

# ---------------------------------------------------------------- optimisation
peak_lr = a.lr or (1e-3 if cfg["model"] in ("lstm", "bilstm_ctc") else 5e-4)
opt = torch.optim.AdamW(model.parameters(), lr=peak_lr, weight_decay=0.01)
use_amp = a.amp and dev_.type == "cuda"
scaler = torch.amp.GradScaler("cuda", enabled=use_amp)
steps_per_epoch = math.ceil(len(ds) / a.batch_size)
total = steps_per_epoch * a.epochs
step, start_epoch, skip_batches, best, log = 0, 1, 0, 1e9, []
if a.resume:
    opt.load_state_dict(state["opt_state"])
    scaler.load_state_dict(state["scaler_state"])
    t = state["train_state"]
    step, start_epoch, skip_batches, best, total, log = (t["step"], t["epoch"], t["batch_in_epoch"],
                                                         t["best"], t["total"], t["log"])
    print(f"resuming at step {step} (epoch {start_epoch}, batch {skip_batches}), best CER {best:.4f}, total {total}")
del state
total_fitted = bool(a.resume)


def lr_at(s):
    warm = min(a.warmup, max(total // 10, 1))
    return peak_lr * min(1.0, (s + 1) / warm) * (0.05 + 0.95 * 0.5 * (1 + math.cos(math.pi * min(1.0, s / total))))


config.CKPT_DIR.mkdir(exist_ok=True)
config.RESULTS_DIR.mkdir(exist_ok=True)
best_path = config.CKPT_DIR / f"{a.name}.pt"
last_path = config.CKPT_DIR / f"{a.name}_last.pt"


def write_log():
    (config.RESULTS_DIR / f"{a.name}_train_log.json").write_text(json.dumps(
        dict(args=vars(a), cfg=cfg, total_steps=total, log=log), indent=2))


def run_eval(epoch, batch_in_epoch, train_loss):
    """Dev-subset CER; saves best + last checkpoints. Returns seconds spent."""
    global best
    t = time.time()
    bundle = dict(model=model, sv=sv, tv=tv, wv=wv, cfg=cfg, device=dev_)
    m = evaluate(dev_sub.tgt.tolist(), transliterate(bundle, dev_sub.src.tolist(), batch_size=256))
    model.train()
    rec = dict(step=step, epoch=epoch, train_loss=train_loss, lr=lr_at(step), dev_subset_CER=m["CER_test_format"],
               dev_subset_CER_raw_refs=m["CER"],
               dev_subset_WER=m["WER"], dev_subset_EM=m["exact_match"],
               hours=round((time.time() - T0) / 3600, 3), eval_seconds=round(time.time() - t, 1))
    log.append(rec)
    print(json.dumps(rec), flush=True)
    extra = dict(name=a.name, epoch=epoch, step=step, dev_subset_CER=m["CER_test_format"], train_rows=len(ds))
    if m["CER_test_format"] < best:                     # selection = CER against test-format references
        best = m["CER_test_format"]
        save_checkpoint(best_path, model, cfg, sv, tv, wv, extra=extra)
    torch.save({"cfg": cfg, "model_state": model.state_dict(), "src_vocab": sv.itos, "tgt_vocab": tv.itos,
                "word_vocab": wv.itos, "extra": extra, "opt_state": opt.state_dict(),
                "scaler_state": scaler.state_dict(),
                "train_state": dict(step=step, epoch=epoch, batch_in_epoch=batch_in_epoch, best=best,
                                    total=total, log=log)}, last_path)
    write_log()
    return time.time() - t


# ---------------------------------------------------------------- training loop
budget = a.max_hours * 3600 if a.max_hours else float("inf")
first_eval_at = 200 if a.max_hours and not total_fitted else None
eval_every = a.eval_every or steps_per_epoch
eval_sec, finished = 0.0, False
model.train()
for ep in range(start_epoch, a.epochs + 1):
    batches = make_batches(ds.lengths, a.batch_size, True, a.seed + ep)
    if ep == start_epoch and skip_batches:
        batches = batches[skip_batches:]
        bi = skip_batches
    else:
        bi = 0
    loader = torch.utils.data.DataLoader(ds, batch_sampler=batches, collate_fn=collate,
                                         num_workers=a.num_workers, persistent_workers=False)
    run, n, t_seg = 0.0, 0, time.time()
    for b in loader:
        b = {k: v.to(dev_, non_blocking=True) for k, v in b.items()}
        for g in opt.param_groups:
            g["lr"] = lr_at(step)
        with torch.autocast(device_type=dev_.type, dtype=torch.float16, enabled=use_amp):
            if is_ctc:       # per-sequence summed loss + number of target tokens
                seq_sum, ntok = model.ctc_loss(b["src"], b["src_len"], b["tgt_out"], b["words"])
            else:
                logits = model(b["src"], b["src_len"], b["tgt_in"], b["words"])
        if not is_ctc:
            tok = F.cross_entropy(logits.reshape(-1, logits.size(-1)).float(), b["tgt_out"].reshape(-1),
                                  ignore_index=config.PAD, label_smoothing=a.label_smoothing,
                                  reduction="none").view(b["tgt_out"].shape)
            mask = (b["tgt_out"] != config.PAD).float()
            seq_sum, ntok = (tok * mask).sum(1), mask.sum(1)
        loss = seq_sum.sum() / ntok.sum()               # full per-token loss (logged)
        train_loss = loss
        if a.loss_trunc > 0 and step >= a.loss_trunc_after:
            seq = (seq_sum / ntok.clamp(min=1)).detach()
            k = max(1, int(round(seq.numel() * (1 - a.loss_trunc))))
            keep = (seq <= seq.kthvalue(k).values).float()
            train_loss = (seq_sum * keep).sum() / (ntok * keep).sum()
        opt.zero_grad(set_to_none=True)
        scaler.scale(train_loss).backward()
        scaler.unscale_(opt)
        torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
        scaler.step(opt)
        scaler.update()
        step += 1; bi += 1
        run += loss.item(); n += 1
        if step % 500 == 0:
            print(f"step {step}/{total} ep {ep} loss {run / n:.4f} lr {lr_at(step):.2e} "
                  f"{(time.time() - t_seg) / n:.3f}s/step {(time.time() - T0) / 3600:.2f}h", flush=True)
        if first_eval_at and step == first_eval_at:
            sec_per_step = (time.time() - t_seg) / n
            eval_sec = run_eval(ep, bi, run / n)
            margin = min(600, 0.05 * budget)                                # safety margin
            remaining = budget - (time.time() - T0) - eval_sec - margin
            per_step = sec_per_step + eval_sec / eval_every
            total = max(step + 1, min(total, step + int(remaining / per_step)))
            total_fitted = True
            print(f"time budget: {sec_per_step:.3f}s/step + eval {eval_sec:.0f}s every {eval_every} steps "
                  f"-> total steps set to {total} (~{total / steps_per_epoch:.2f} epochs)", flush=True)
        elif step % eval_every == 0 or step >= total:
            eval_sec = run_eval(ep, bi, run / n)
        if step >= total or (time.time() - T0) + eval_sec + min(120, 0.03 * budget) > budget:
            if step % eval_every != 0 and step != first_eval_at and step < total:
                run_eval(ep, bi, run / n)
            finished = True
            break
    if finished:
        break
    if a.eval_every and step % eval_every != 0:
        run_eval(ep + 1, 0, run / max(n, 1))   # end of epoch; resume would start the next epoch
write_log()
print("best checkpoint:", best_path, "| best dev-subset CER:", best, "| steps:", step)
