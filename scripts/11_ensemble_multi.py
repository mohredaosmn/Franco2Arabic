"""Score the candidates (LSTM beam n-best + every CTC model's output) with any number of models and save the scores.
Weights are then chosen from the saved scores, so nothing slow is repeated.

  python scripts/11_ensemble_multi.py --input data/testlike_dev.csv --nbest <cached n-best.pkl> --out <folder> \
      --model lstm=checkpoints/lstm_more_avg.pt --model tr1=... --model ctc1=..."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import argparse
import pickle
import time

import pandas as pd
import torch

from franco2egy import config
from franco2egy.infer import load_bundle
from franco2egy.rescore import free_mps, split_docs, tr_scores
from franco2egy.torch_data import pad_seqs
from franco2egy.vocab import char_word_ids

ap = argparse.ArgumentParser()
ap.add_argument("--input", required=True)
ap.add_argument("--nbest", required=True, help="LSTM n-best cache written by 10_ensemble3.py")
ap.add_argument("--out", required=True)
ap.add_argument("--model", action="append", required=True, help="name=path; names starting with ctc are CTC models")
ap.add_argument("--keep", type=int, default=8, help="LSTM candidates kept per piece")
ap.add_argument("--batch_size", type=int, default=64)
a = ap.parse_args()
models = dict(m.split("=", 1) for m in a.model)
out = Path(a.out)
out.mkdir(parents=True, exist_ok=True)


@torch.no_grad()
def ctc_pass(b, pieces, bs, cands=None):
    """cands None: greedy outputs. Otherwise: log-prob of every candidate."""
    order = sorted(range(len(pieces)), key=lambda j: len(pieces[j]))
    res = [None] * len(pieces)
    for s in range(0, len(order), bs):
        free_mps(b["device"], s // bs)
        ids = order[s:s + bs]
        src = pad_seqs([b["sv"].encode(pieces[j]) for j in ids]).to(b["device"])
        words = pad_seqs([char_word_ids(pieces[j], b["wv"]) for j in ids]).to(b["device"])
        if cands is None:
            for j, o in zip(ids, b["model"].greedy_decode(src, None, words)):
                res[j] = b["tv"].decode(o)
            continue
        lg, upad = b["model"].logits(src, words)
        lp, ilen = torch.log_softmax(lg.float(), -1).cpu(), (~upad).sum(1).cpu()
        rows = [(r, b["tv"].encode(c)) for r, j in enumerate(ids) for c in cands[j]]
        rep = torch.tensor([r for r, _ in rows])
        loss = torch.nn.functional.ctc_loss(
            lp[rep].transpose(0, 1), pad_seqs([t or [config.UNK] for _, t in rows]), ilen[rep],
            torch.tensor([len(t) for _, t in rows]), blank=config.PAD, reduction="none")
        loss = iter(loss.clamp(max=1e4).tolist())
        for j in ids:
            res[j] = [-next(loss) for _ in cands[j]]
    return res


d = pd.read_csv(a.input, dtype=str, keep_default_na=False, encoding="utf-8-sig")
_, pieces, _ = split_docs(d.Franco.tolist())
saved, nb = pickle.load(open(a.nbest, "rb"))
assert saved == pieces, "n-best cache was made from another input"
first = {}
for i, p in enumerate(pieces):
    first.setdefault(p, i)
uniq = list(first)                                  # score repeated pieces once
bund = {k: load_bundle(v) for k, v in models.items()}
t0 = time.time()
own = {k: ctc_pass(b, uniq, a.batch_size) for k, b in bund.items() if k.startswith("ctc")}
cands = []
for u, p in enumerate(uniq):
    l = list(nb[first[p]][:a.keep])
    for o in own.values():
        if o[u] and o[u] not in l:
            l.append(o[u])
    cands.append(l)
pickle.dump({"uniq": uniq, "cands": cands, "own": own, "n_lstm": [len(nb[first[p]][:a.keep]) for p in uniq]},
            open(out / "cands.pkl", "wb"))
print(f"{len(pieces)} pieces, {len(uniq)} unique, {sum(map(len, cands))} candidates, {time.time() - t0:.0f}s", flush=True)
for k, b in bund.items():
    t0 = time.time()
    s = (ctc_pass(b, uniq, a.batch_size, cands) if k.startswith("ctc")
         else tr_scores(b, uniq, [[(t, 0.0) for t in l] for l in cands], alpha=0, batch_size=2 * a.batch_size))
    pickle.dump(s, open(out / f"score_{k}.pkl", "wb"))
    print(f"scored {k} in {time.time() - t0:.0f}s", flush=True)
