"""Evaluate a checkpoint on the FULL development split: CER/WER/exact-match + error analysis."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import argparse
import json
import random
from collections import Counter

import pandas as pd
from rapidfuzz.distance import Levenshtein

from franco2egy import config
from franco2egy.data import norm_arabic
from franco2egy.infer import load_bundle, transliterate
from franco2egy.metrics import evaluate, row_cer

ap = argparse.ArgumentParser()
ap.add_argument("--ckpt", required=True)
ap.add_argument("--name", default=None)
ap.add_argument("--max_rows", type=int, default=0)
ap.add_argument("--batch_size", type=int, default=128)
a = ap.parse_args()
name = a.name or Path(a.ckpt).stem

bundle = load_bundle(a.ckpt)
dev = pd.read_csv(config.PROCESSED_DIR / "dev.csv", dtype=str, keep_default_na=False)
if a.max_rows:
    dev = dev.sample(min(a.max_rows, len(dev)), random_state=config.SEED).reset_index(drop=True)
dev["pred"] = transliterate(bundle, dev["Franco"].tolist(), batch_size=a.batch_size)
dev["ref"] = dev["egyptian_norm"]
dev["row_cer"] = [row_cer(r, p) for r, p in zip(dev["ref"], dev["pred"])]
m = evaluate(dev["ref"], dev["pred"])
m.update(name=name, cfg=bundle["cfg"], split="development (own split of dataset.csv, NOT the hidden test)",
         ckpt=str(a.ckpt), selection_extra=bundle["extra"])
config.RESULTS_DIR.mkdir(exist_ok=True)
(config.RESULTS_DIR / f"{name}_dev_metrics.json").write_text(json.dumps(m, indent=2, ensure_ascii=False))
dev[["ID", "Franco", "ref", "pred", "row_cer"]].to_csv(
    config.RESULTS_DIR / f"{name}_dev_predictions.csv", index=False, encoding="utf-8")

# ---- error analysis ----
sub, dele, ins = Counter(), Counter(), Counter()
for r, p in zip(dev["ref"], dev["pred"]):
    for op in Levenshtein.editops(norm_arabic(r), norm_arabic(p)):
        if op.tag == "replace":
            sub[(norm_arabic(r)[op.src_pos], norm_arabic(p)[op.dest_pos])] += 1
        elif op.tag == "delete":
            dele[norm_arabic(r)[op.src_pos]] += 1
        else:
            ins[norm_arabic(p)[op.dest_pos]] += 1

def grp(mask, label):
    s = dev[mask]
    if len(s) == 0:
        return f"| {label} | 0 | - | - |"
    mm = evaluate(s["ref"], s["pred"])
    return f"| {label} | {len(s)} | {mm['CER']:.4f} | {mm['exact_match']:.4f} |"

from franco2egy.vocab import load_vocabs
_, _, wv = load_vocabs(config.PROCESSED_DIR / "vocab.json")
has_oov = dev["franco_norm"].map(lambda t: any(w not in wv.stoi for w in t.split()))
L = dev["franco_norm"].str.len()
md = [f"# Error analysis: {name}", "", "Split: development (own split). Greedy decoding.", "",
      f"CER={m['CER']:.4f}  WER={m['WER']:.4f}  exact={m['exact_match']:.4f}  (n={m['n_examples']})", "",
      "## Breakdown", "", "| subset | n | CER | exact |", "|---|---|---|---|",
      grp(dev["franco_norm"].str.contains("[0-9]"), "Franco contains digits"),
      grp(~dev["franco_norm"].str.contains("[0-9]"), "no digits"),
      grp(has_oov, f"has word not in word-vocab (count<{config.WORD_MIN_COUNT})"),
      grp(~has_oov, "all words in vocab"),
      grp(L <= 20, "len <= 20 chars"), grp((L > 20) & (L <= 50), "21-50"),
      grp((L > 50) & (L <= 100), "51-100"), grp(L > 100, ">100 (chunked)"),
      "", "## Most frequent character errors (reference -> predicted)", ""]
md += [f"- `{r}` -> `{p}`: {n}" for (r, p), n in sub.most_common(20)]
md += ["", "Most often missed (deleted) chars: " + ", ".join(f"`{c}`:{n}" for c, n in dele.most_common(10)),
       "Most often spurious (inserted) chars: " + ", ".join(f"`{c}`:{n}" for c, n in ins.most_common(10)), ""]
wrong = dev[dev["ref"] != dev["pred"]]
rng = random.Random(0)
worst = dev[dev["ref"].str.len() > 0].nlargest(15, "row_cer")
rand = wrong.iloc[rng.sample(range(len(wrong)), min(15, len(wrong)))] if len(wrong) else wrong
for title, d in [("Worst rows (highest per-row CER)", worst), ("Random incorrect rows", rand)]:
    md += [f"## {title}", ""]
    for _, r in d.iterrows():
        md += [f"- ID {r['ID']} | Franco: `{r['Franco']}`", f"  - ref : {r['ref']}", f"  - pred: {r['pred']}"]
    md.append("")
(config.RESULTS_DIR / f"{name}_error_analysis.md").write_text("\n".join(md), encoding="utf-8")
print(json.dumps({k: m[k] for k in ["name", "CER", "WER", "exact_match", "n_examples"]}, indent=2))
