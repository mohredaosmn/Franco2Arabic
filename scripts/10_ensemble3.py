"""Three-model ensemble: LSTM + Transformer + CTC.
Candidates per piece = LSTM beam n-best + the CTC model's own output. Every candidate is scored by all three
models; the best weighted sum of log-probs (length-normalised) wins. Weights are tuned on one half of the dev
docs and reported on the other half, next to the LSTM+Transformer ensemble (0.8/0.2) as the baseline.

  python scripts/10_ensemble3.py --dev testlike_dev.csv --ctc checkpoints/bilstm_ctc.pt \
      --tr checkpoints/transformer_full.pt --test data/test.csv --output submission_ens3.csv --cache /tmp/nbest"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import argparse
import os
import pickle
import random

import pandas as pd
import torch
from rapidfuzz.distance import Levenshtein

from franco2egy import config
from franco2egy.data import norm_arabic
from franco2egy.infer import load_bundle
from franco2egy.postprocess import to_test_format
from franco2egy.rescore import free_mps, lstm_nbest, split_docs, tr_scores
from franco2egy.torch_data import pad_seqs
from franco2egy.vocab import char_word_ids

ap = argparse.ArgumentParser()
ap.add_argument("--lstm", default=str(config.CKPT_DIR / "lstm_more_avg.pt"))
ap.add_argument("--tr", default=str(config.CKPT_DIR / "transformer_full.pt"))
ap.add_argument("--ctc", required=True)
ap.add_argument("--dev", required=True, help="CSV with Franco, Egyptian (09_rescore.py --make_dev)")
ap.add_argument("--test")
ap.add_argument("--output", default="submission_ens3.csv")
ap.add_argument("--beam", type=int, default=8)
ap.add_argument("--alpha", type=float, default=0.6)
ap.add_argument("--batch_size", type=int, default=64)
ap.add_argument("--cache", help="folder for the LSTM n-best lists (slow part; reused with the same LSTM and input)")
a = ap.parse_args()

lb, tb, cb = load_bundle(a.lstm), load_bundle(a.tr), load_bundle(a.ctc)
print("device:", lb["device"], flush=True)


@torch.no_grad()
def ctc_decode(b, pieces, bs):
    order = sorted(range(len(pieces)), key=lambda j: len(pieces[j]))
    out = [""] * len(pieces)
    for s in range(0, len(order), bs):
        free_mps(b["device"], s // bs)
        ids = order[s:s + bs]
        src = pad_seqs([b["sv"].encode(pieces[j]) for j in ids]).to(b["device"])
        words = pad_seqs([char_word_ids(pieces[j], b["wv"]) for j in ids]).to(b["device"])
        for j, o in zip(ids, b["model"].greedy_decode(src, None, words)):
            out[j] = b["tv"].decode(o)
    return out


@torch.no_grad()
def ctc_scores(b, pieces, cands, bs):
    """CTC log-prob of every candidate (encoder runs once per piece)."""
    order = sorted(range(len(pieces)), key=lambda j: len(pieces[j]))
    out = [None] * len(pieces)
    for s in range(0, len(order), bs):
        free_mps(b["device"], s // bs)
        ids = order[s:s + bs]
        src = pad_seqs([b["sv"].encode(pieces[j]) for j in ids]).to(b["device"])
        words = pad_seqs([char_word_ids(pieces[j], b["wv"]) for j in ids]).to(b["device"])
        lg, upad = b["model"].logits(src, words)
        lp = torch.log_softmax(lg.float(), -1).cpu()
        ilen = (~upad).sum(1).cpu()
        rows = [(r, b["tv"].encode(c)) for r, j in enumerate(ids) for c in cands[j]]
        rep = torch.tensor([r for r, _ in rows])
        tlen = torch.tensor([len(t) for _, t in rows])
        loss = torch.nn.functional.ctc_loss(lp[rep].transpose(0, 1), pad_seqs([t or [config.UNK] for _, t in rows]),
                                            ilen[rep], tlen, blank=config.PAD, reduction="none")
        loss = iter(loss.clamp(max=1e4).tolist())       # inf = candidate longer than the CTC slots
        for j in ids:
            out[j] = [-next(loss) for _ in cands[j]]
    return out


def run(texts, tag):
    plans, pieces, slots = split_docs(texts)
    path = a.cache and os.path.join(a.cache, f"ens3_{Path(a.lstm).stem}_{tag}_b{a.beam}.pkl")
    nb = None
    if path and os.path.exists(path):
        saved, nb = pickle.load(open(path, "rb"))
        nb = nb if saved == pieces else None
    if nb is None:
        nb = [[t for t, _ in l] for l in lstm_nbest(lb, pieces, a.beam, a.alpha, a.batch_size)]
        if path:
            os.makedirs(a.cache, exist_ok=True)
            pickle.dump((pieces, nb), open(path, "wb"))
    own = ctc_decode(cb, pieces, a.batch_size)
    cands = [l + [o] if o and o not in l else l for l, o in zip(nb, own)]
    pairs = [[(t, 0.0) for t in l] for l in cands]
    sc = [tr_scores(m, pieces, pairs, alpha=0, batch_size=2 * a.batch_size) for m in (lb, tb)]
    sc.append(ctc_scores(cb, pieces, cands, a.batch_size))
    print(f"{tag}: {len(texts)} docs, {len(pieces)} pieces, {sum(x != l[0] for x, l in zip(own, nb))} "
          "where CTC differs from the LSTM", flush=True)
    return plans, slots, cands, sc, [len(l) for l in nb], own


def join(plans, slots, pick):
    o = [[t if k == "s" else "" for k, t in it] for it in plans]
    for (d, i), t in zip(slots, pick):
        o[d][i] = to_test_format(t)
    return ["".join(x).strip() for x in o]


def build(r, w):
    """w = (lstm, transformer, ctc). Zero CTC weight = old ensemble, so only the LSTM's own candidates."""
    plans, slots, cands, (sl, st, sc), n_lstm, _ = r
    pick = []
    for i, l in enumerate(cands):
        n = len(l) if w[2] else n_lstm[i]
        pick.append(l[max(range(n), key=lambda j: (w[0] * sl[i][j] + w[1] * st[i][j] + w[2] * sc[i][j])
                          / ((6 + len(l[j])) / 6) ** a.alpha)])
    return join(plans, slots, pick)


d = pd.read_csv(a.dev, dtype=str, keep_default_na=False)
refs = [to_test_format(norm_arabic(x)) for x in d.Egyptian]
r = run(d.Franco.tolist(), f"dev{len(d)}")
idx = list(range(len(d)))
random.Random(0).shuffle(idx)
tune, held = idx[:len(idx) // 2], idx[len(idx) // 2:]


def cer(hyps, ids):
    e = [Levenshtein.distance(refs[i], norm_arabic(hyps[i])) for i in ids]
    return sum(e) / sum(len(refs[i]) for i in ids)


BASE = (0.8, 0.2, 0.0)
grid = [(round(1 - t - c, 2), t, c) for c in (0, .1, .2, .3, .4, .5, .6, .7) for t in (0, .1, .2, .3, .4) if t + c <= 1]
best = min([BASE] + grid, key=lambda w: cer(build(r, w), tune))
for name, h in [("CTC alone", join(r[0], r[1], r[5])), ("baseline .8/.2/0", build(r, BASE)),
                (f"best {best}", build(r, best))]:
    print(f"{name:28s} tune {cer(h, tune):.5f}  held-out {cer(h, held):.5f}  all {cer(h, idx):.5f}", flush=True)
if cer(build(r, best), held) >= cer(build(r, BASE), held):
    print("NOTE: no gain on the held-out half -> using the baseline weights")
    best = BASE
if a.test:
    df = pd.read_csv(a.test, dtype={"Franco": str}, keep_default_na=False, encoding="utf-8-sig")
    out = build(run(df.Franco.tolist(), "test"), best)
    pd.DataFrame({"ID": df["ID"], "Egyptian": out}).to_csv(a.output, index=False, encoding="utf-8")
    print(f"wrote {len(out)} predictions -> {a.output} with weights {best}")
