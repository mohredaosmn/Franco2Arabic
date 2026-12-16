"""Compare weight settings on the dev scores saved by 11_ensemble_multi.py (5-fold check), or write a submission."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import argparse
import itertools
import pickle
import random

import numpy as np
import pandas as pd
from rapidfuzz.distance import Levenshtein

from franco2egy.data import norm_arabic
from franco2egy.postprocess import to_test_format
from franco2egy.rescore import split_docs


class Scored:
    def __init__(self, csv, folder, names, keep=None, alpha=0.6):
        self.df = pd.read_csv(csv, dtype=str, keep_default_na=False, encoding="utf-8-sig")
        self.plans, pieces, self.slots = split_docs(self.df.Franco.tolist())
        c = pickle.load(open(Path(folder) / "cands.pkl", "rb"))
        pos = {p: i for i, p in enumerate(c["uniq"])}
        self.ix = [pos[p] for p in pieces]
        self.cands, self.own, self.names = c["cands"], c["own"], names
        K = max(map(len, self.cands))
        self.S = np.full((len(names), len(self.cands), K), -1e6)
        ln = np.ones((len(self.cands), K))
        for i, l in enumerate(self.cands):
            for j, t in enumerate(l):
                ln[i, j] = ((6 + len(t)) / 6) ** alpha
        for m, n in enumerate(names):
            for i, l in enumerate(pickle.load(open(Path(folder) / f"score_{n}.pkl", "rb"))):
                self.S[m, i, :len(l)] = l
        self.S /= ln
        self.nl = np.array(c["n_lstm"])
        self.mask = np.zeros((len(self.cands), K), bool)        # extra (CTC) candidates
        for i, n in enumerate(self.nl):
            self.mask[i, n:] = True
            if keep:
                self.mask[i, keep:n] = False
        self.drop = np.zeros_like(self.mask)
        if keep:
            for i, n in enumerate(self.nl):
                self.drop[i, keep:n] = True

    def docs(self, w, extra=True):
        s = np.tensordot(np.array([w.get(n, 0) for n in self.names], float), self.S, 1)
        s[self.drop] = -1e9
        if not extra:
            s[self.mask] = -1e9
        pick = s.argmax(1)
        return self.join([self.cands[i][pick[i]] for i in range(len(pick))])

    def join(self, texts):
        o = [[t if k == "s" else "" for k, t in it] for it in self.plans]
        for (d, i), u in zip(self.slots, self.ix):
            o[d][i] = to_test_format(texts[u])
        return ["".join(x).strip() for x in o]


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--csv", required=True)
    ap.add_argument("--scores", required=True)
    ap.add_argument("--names", default="lstm,tr0,tr1,tr2,ctc1,ctc2")
    ap.add_argument("--keep", type=int)
    ap.add_argument("--weights", help="e.g. lstm=.3,tr1=.3,ctc1=.4 : write --output with these")
    ap.add_argument("--output")
    a = ap.parse_args()
    names = a.names.split(",")
    r = Scored(a.csv, a.scores, names, a.keep)
    if a.weights:
        w = {k: float(v) for k, v in (x.split("=") for x in a.weights.split(","))}
        pd.DataFrame({"ID": r.df["ID"], "Egyptian": r.docs(w)}).to_csv(a.output, index=False, encoding="utf-8")
        print("wrote", a.output)
        sys.exit()
    refs = [to_test_format(norm_arabic(x)) for x in r.df.Egyptian]
    L = np.array([len(x) for x in refs])
    err = lambda hyps: np.array([Levenshtein.distance(x, norm_arabic(h)) for x, h in zip(refs, hyps)])
    base = err(r.docs({"lstm": .8, "tr0": .2}, extra=False))

    def show(name, e):
        rng = np.random.default_rng(0)
        ds = [((e - base)[b].sum() / L[b].sum()) for b in rng.integers(0, len(L), (2000, len(L)))]
        print(f"{name:44s} CER {e.sum() / L.sum():.5f}  median {np.median(e / L):.4f}  better {(e < base).sum():3d} "
              f"worse {(e > base).sum():3d}  P(gain) {np.mean(np.array(ds) < 0):.3f}", flush=True)

    show("submitted system", base)
    for n in r.own:
        show(n + " greedy alone", err(r.join(r.own[n])))
    for n in names:
        show(n + " alone (reranking)", err(r.docs({n: 1})))
    G, E = [], []
    for l, t, c in itertools.product((0, .1, .2, .3, .4, .6, .8), (0, .1, .2, .3, .4, .5, .6), (0, .1, .2, .3, .4, .5, .6, .7)):
        if abs(l + t + c - 1) > 1e-9:
            continue
        for trs in (["tr0"], ["tr1"], ["tr2"], ["tr1", "tr2"]):
            for cs in (["ctc1"], ["ctc2"], ["ctc1", "ctc2"]):
                w = {"lstm": l, **{n: t / len(trs) for n in trs}, **{n: c / len(cs) for n in cs}}
                if w not in G and all(n in names for n in w):
                    G.append(w)
                    E.append(err(r.docs(w)))
    E = np.array(E)
    for i in E.sum(1).argsort()[:12]:
        show(",".join(f"{k}={v:.2g}" for k, v in G[i].items() if v), E[i])
    idx = list(range(len(L)))
    random.Random(0).shuffle(idx)
    cv = np.zeros(len(L))
    for f in range(5):
        te = idx[f::5]
        tr = [i for i in idx if i not in te]
        cv[te] = E[E[:, tr].sum(1).argmin()][te]
    show("5-fold (weights picked on other folds)", cv)
    for w in ({"lstm": .4, "tr1": .15, "tr2": .15, "ctc1": .15, "ctc2": .15}, {"lstm": .4, "tr1": .3, "ctc1": .3},
              {"lstm": .34, "tr1": .165, "tr2": .165, "ctc1": .165, "ctc2": .165}):
        show("fixed " + ",".join(f"{k}={v:.2g}" for k, v in w.items()), err(r.docs(w)))
