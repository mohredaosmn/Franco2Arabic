"""Train one experiment (model x feature representation); keeps the best epoch by dev CER."""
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
from franco2egy.torch_data import PairDataset, make_loader
from franco2egy.vocab import load_vocabs

ap = argparse.ArgumentParser()
ap.add_argument("--name", required=True)
ap.add_argument("--model", choices=["lstm", "transformer"], required=True)
ap.add_argument("--features", choices=FEATURES, required=True)
ap.add_argument("--epochs", type=int, default=8)
ap.add_argument("--batch_size", type=int, default=128)
ap.add_argument("--lr", type=float, default=None)
ap.add_argument("--max_train_rows", type=int, default=0, help="0 = all rows")
ap.add_argument("--dev_eval_rows", type=int, default=3000, help="dev SEGMENTS used for per-epoch checkpoint selection")
ap.add_argument("--amp", action="store_true")
ap.add_argument("--num_workers", type=int, default=0, help="keep 0 on macOS/Windows (spawn start method)")
ap.add_argument("--seed", type=int, default=config.SEED)
a = ap.parse_args()

torch.manual_seed(a.seed)
dev_ = get_device()
P = config.PROCESSED_DIR
sv, tv, wv = load_vocabs(P / "vocab.json")
train = pd.read_csv(P / "train_segments.csv", dtype=str, keep_default_na=False)
dev = pd.read_csv(P / "dev_segments.csv", dtype=str, keep_default_na=False)
train = train[(train.src.str.len() <= config.MAX_TRAIN_SRC_CHARS) & (train.src.str.len() > 0) &
              (train.tgt.str.len() <= config.MAX_TRAIN_TGT_CHARS) & (train.tgt.str.len() > 0)]
if a.max_train_rows:
    train = train.sample(min(a.max_train_rows, len(train)), random_state=a.seed)
dev_sub = dev.sample(min(a.dev_eval_rows, len(dev)), random_state=a.seed)
if len(dev_sub) == 0:
    print("WARNING: no dev segments available -> cannot select by dev CER; the LAST epoch is saved.")
print(f"train segments used: {len(train)}  | dev segments for selection: {len(dev_sub)} | device: {dev_}")

cfg = dict(model=a.model, features=a.features, emb_dim=128, hid=256, layers=2, d_model=256,
           dropout=0.2 if a.model == "lstm" else 0.1)
model = build_model(cfg, len(sv), len(tv), len(wv)).to(dev_)
print("parameters:", sum(p.numel() for p in model.parameters()))
ds = PairDataset(train.src, train.tgt, sv, tv, wv if a.features == "charword" else None)
lr = a.lr or (1e-3 if a.model == "lstm" else 5e-4)
opt = torch.optim.AdamW(model.parameters(), lr=lr, weight_decay=0.01)
steps_per_epoch = math.ceil(len(ds) / a.batch_size)
total, warm = steps_per_epoch * a.epochs, min(500, steps_per_epoch)
sched = torch.optim.lr_scheduler.LambdaLR(
    opt, lambda s: min(1, (s + 1) / warm) * (0.05 + 0.95 * 0.5 * (1 + math.cos(math.pi * min(1, s / total)))))
use_amp = a.amp and dev_.type == "cuda"
scaler = torch.amp.GradScaler("cuda", enabled=use_amp)

config.CKPT_DIR.mkdir(exist_ok=True); config.RESULTS_DIR.mkdir(exist_ok=True)
log, best = [], 1e9
ckpt_path = config.CKPT_DIR / f"{a.name}.pt"
for ep in range(1, a.epochs + 1):
    model.train(); t0 = time.time(); run, n = 0.0, 0
    for b in make_loader(ds, a.batch_size, True, a.seed + ep, a.num_workers):
        b = {k: v.to(dev_) for k, v in b.items()}
        with torch.autocast(device_type=dev_.type, dtype=torch.float16, enabled=use_amp):
            logits = model(b["src"], b["src_len"], b["tgt_in"], b["words"])
            loss = F.cross_entropy(logits.reshape(-1, logits.size(-1)).float(), b["tgt_out"].reshape(-1),
                                   ignore_index=config.PAD, label_smoothing=0.05)
        opt.zero_grad(set_to_none=True)
        scaler.scale(loss).backward()
        scaler.unscale_(opt)
        torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
        scaler.step(opt); scaler.update(); sched.step()
        run += loss.item(); n += 1
    bundle = dict(model=model, sv=sv, tv=tv, wv=wv, cfg=cfg, device=dev_)
    preds = transliterate(bundle, dev_sub.src.tolist())
    m = evaluate(dev_sub.tgt.tolist(), preds)
    rec = dict(epoch=ep, train_loss=run / max(n, 1), dev_subset_CER=m["CER"], dev_subset_WER=m["WER"],
               dev_subset_EM=m["exact_match"], seconds=round(time.time() - t0, 1))
    log.append(rec); print(json.dumps(rec))
    if m["CER"] < best or len(dev_sub) == 0:
        best = m["CER"]
        save_checkpoint(ckpt_path, model, cfg, sv, tv, wv,
                        extra=dict(name=a.name, epoch=ep, dev_subset_CER=best, train_rows=len(ds)))
(config.RESULTS_DIR / f"{a.name}_train_log.json").write_text(json.dumps(
    dict(args=vars(a), cfg=cfg, log=log), indent=2))
print("best checkpoint:", ckpt_path, "| best dev-subset CER:", best)