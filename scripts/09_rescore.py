"""LSTM + Transformer ensemble (n-best rescoring, see franco2egy/rescore.py).
1. Tune the weight lam on test-like dev docs (prints CER for each lam).
2. With --test: decode the test file with the best lam and write the submission.

  python scripts/09_rescore.py --dev data/testlike_dev.csv --tr checkpoints/tr_more_avg.pt \
      --test data/test.csv --output submission_ens.csv
--dev: a CSV with Franco, Egyptian columns (make one with --make_dev from dev_docs.csv)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import argparse
import os
import pickle
import re
import time

import pandas as pd

from franco2egy import config
from franco2egy.infer import load_bundle
from franco2egy.metrics import evaluate
from franco2egy.rescore import combine, lstm_nbest, split_docs, tr_scores

ap = argparse.ArgumentParser()
ap.add_argument("--lstm", default=str(config.CKPT_DIR / "lstm_more_avg.pt"))
ap.add_argument("--tr", default=str(config.CKPT_DIR / "transformer_full.pt"))
ap.add_argument("--dev", help="CSV with Franco, Egyptian (test-like dev docs)")
ap.add_argument("--dev_n", type=int, default=400)
ap.add_argument("--make_dev", help="build --dev from this dev_docs.csv (test-like filter) and exit")
ap.add_argument("--test")
ap.add_argument("--output", default="submission_ens.csv")
ap.add_argument("--beam", type=int, default=8)
ap.add_argument("--alpha", type=float, default=0.6)
ap.add_argument("--lams", default="1,0.8,0.7,0.6,0.5,0.4,0.3,0.2,0")
ap.add_argument("--lam", type=float, help="skip tuning, use this weight")
ap.add_argument("--batch_size", type=int, default=128)
ap.add_argument("--cache", help="folder to save/reuse the LSTM n-best lists (re-scoring with a new Transformer then skips the slow beam search)")
a = ap.parse_args()

if a.make_dev:   # same filter as the error analysis: no Arabic in Franco, no Latin in Egyptian, same lines
    d = pd.read_csv(a.make_dev, dtype=str, keep_default_na=False)
    ar, lat = re.compile("[ء-ي]"), re.compile("[A-Za-z]")
    nl = lambda s: len([l for l in s.split("\n") if l.strip()])
    keep = ~d.Franco.str.contains(ar) & ~d.Egyptian.str.contains(lat) & (d.Franco.map(nl) == d.Egyptian.map(nl))
    flat = lambda s: re.sub(r"\s+", " ", s).strip()
    d = d[keep].sample(a.dev_n, random_state=config.SEED).reset_index(drop=True)
    d["Franco"], d["Egyptian"] = d.Franco.map(flat), d.Egyptian.map(flat)
    d[["Franco", "Egyptian"]].to_csv(a.dev, index=False, encoding="utf-8")
    print(f"wrote {len(d)} test-like dev docs -> {a.dev}")
    sys.exit()

lb, tb = load_bundle(a.lstm), load_bundle(a.tr)
print("device:", lb["device"], "| lstm:", a.lstm, "| transformer:", a.tr, flush=True)


def run(texts, tag):
    t0 = time.time()
    plans, pieces, slots = split_docs(texts)
    path = a.cache and os.path.join(a.cache, f"nbest_{tag}_beam{a.beam}.pkl")
    if path and os.path.exists(path):
        cands = pickle.load(open(path, "rb"))
        assert len(cands) == len(pieces), "cache does not match these docs"
        print("  loaded LSTM n-best from", path, flush=True)
    else:
        cands = lstm_nbest(lb, pieces, beam=a.beam, alpha=a.alpha, batch_size=a.batch_size)
        if path:
            os.makedirs(a.cache, exist_ok=True)
            pickle.dump(cands, open(path, "wb"))
    ts = tr_scores(tb, pieces, cands, alpha=a.alpha, batch_size=2 * a.batch_size)
    print(f"  {len(texts)} docs, {len(pieces)} pieces, {sum(map(len, cands))} candidates, "
          f"{(time.time() - t0) / 60:.1f} min", flush=True)
    return plans, slots, cands, ts


lam = a.lam
if a.dev:
    d = pd.read_csv(a.dev, dtype=str, keep_default_na=False).head(a.dev_n)
    plans, slots, cands, ts = run(d.Franco.tolist(), f"dev{len(d)}")
    res = []
    for l in [float(x) for x in a.lams.split(",")]:
        m = evaluate(d.Egyptian, combine(plans, slots, cands, ts, l))
        res.append((m["CER_test_format"], l))
        print(f"lam {l:.2f}  CER {m['CER_test_format']:.5f}  WER {m['WER']:.4f}", flush=True)
    if lam is None:
        lam = min(res)[1]
    print(f"chosen lam = {lam}  (lam 1 = LSTM beam {a.beam} alone)", flush=True)

if a.test:
    if lam is None:
        raise SystemExit("give --dev to tune lam, or --lam")
    df = pd.read_csv(a.test, dtype={"Franco": str}, keep_default_na=False, encoding="utf-8-sig")
    plans, slots, cands, ts = run(df.Franco.tolist(), "test")
    preds = combine(plans, slots, cands, ts, lam)
    pd.DataFrame({"ID": df["ID"], "Egyptian": preds}).to_csv(a.output, index=False, encoding="utf-8")
    print(f"wrote {len(preds)} predictions -> {a.output} (lam {lam})")
