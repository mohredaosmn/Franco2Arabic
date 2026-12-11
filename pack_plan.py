import sys

import pandas as pd

import franco2egy.infer as infer
from franco2egy.infer import load_bundle, transliterate
from franco2egy.metrics import evaluate
from franco2egy.segment import L1, _pieces, split_units


def plan_packed(text, max_chars):
    """Like plan(), but joins consecutive sentences that were separated by a plain space."""
    units, seps = split_units(text, L1)
    items, cur = [], units[0]
    for u, s in zip(units[1:], seps):
        fits = "\n" not in s and len(cur) + len(s) + len(u) <= max_chars
        if fits:
            cur = cur + s + u
        else:
            items += _pieces(cur, max_chars)
            items.append(("s", s))
            cur = u
    items += _pieces(cur, max_chars)
    return items


import re
import unicodedata


def norm(s):
    return re.sub(r"\s+", " ", unicodedata.normalize("NFKC", str(s))).strip()


df = pd.read_csv("results/m2_final_lstm_ngram_dev_doc_predictions.csv",
                 dtype=str, keep_default_na=False, encoding="utf-8-sig")
franco = df["Franco"].tolist()
refs = [norm(x) for x in df["Egyptian"]]

bundle = load_bundle("checkpoints/best_model.pt")
infer.plan = plan_packed  # transliterate() looks up plan() by name at call time

for mc in [int(x) for x in sys.argv[1:]] or [160, 240]:
    hyps = [norm(x) for x in transliterate(bundle, franco, batch_size=1, max_chars=mc)]
    r = evaluate(refs, hyps)
    print(f"packed max_chars={mc:<4} CER {r['CER']:.4f}  WER {r['WER']:.4f}  "
          f"accuracy {1 - r['CER']:.4f}")