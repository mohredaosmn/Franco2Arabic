"""Evaluate a checkpoint on the development split.
 * document level: whole dev documents (what the hidden test will look like) -> headline CER/WER/exact
 * segment level: aligned dev segments (readable error analysis)
Dev = our own split of dataset.csv, NOT the hidden test."""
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
from franco2egy.vocab import load_vocabs

ap = argparse.ArgumentParser()
ap.add_argument("--ckpt", required=True)
ap.add_argument("--name", default=None)
ap.add_argument("--max_docs", type=int, default=300, help="dev documents to evaluate (0 = all ~11k, slow)")
ap.add_argument("--batch_size", type=int, default=128)
a = ap.parse_args()
name = a.name or Path(a.ckpt).stem
P = config.PROCESSED_DIR
bundle = load_bundle(a.ckpt)

docs = pd.read_csv(P / "dev_docs.csv", dtype=str, keep_default_na=False)
if a.max_docs:
    docs = docs.sample(min(a.max_docs, len(docs)), random_state=config.SEED).reset_index(drop=True)
print(f"decoding {len(docs)} dev documents ...")
doc_pred = transliterate(bundle, docs["Franco"].tolist(), batch_size=a.batch_size)
m_doc = evaluate(docs["Egyptian"], doc_pred)

seg = pd.read_csv(P / "dev_segments.csv", dtype=str, keep_default_na=False)
print(f"decoding {len(seg)} dev segments ...")
seg["pred"] = transliterate(bundle, seg["src"].tolist(), batch_size=a.batch_size)
seg["row_cer"] = [row_cer(r, p) for r, p in zip(seg["tgt"], seg["pred"])]
m_seg = evaluate(seg["tgt"], seg["pred"])

m = dict(m_doc)
m.update(name=name, cfg=bundle["cfg"], segment_level=m_seg, n_docs=len(docs), n_segments=len(seg),
         split="development (own split of dataset.csv, NOT the hidden test); headline = document level",
         ckpt=str(a.ckpt), selection_extra=bundle["extra"])
config.RESULTS_DIR.mkdir(exist_ok=True)
(config.RESULTS_DIR / f"{name}_dev_metrics.json").write_text(json.dumps(m, indent=2, ensure_ascii=False))
docs.assign(pred=doc_pred)[["ID", "Franco", "Egyptian", "pred"]].to_csv(
    config.RESULTS_DIR / f"{name}_dev_doc_predictions.csv", index=False, encoding="utf-8")
seg.to_csv(config.RESULTS_DIR / f"{name}_dev_segment_predictions.csv", index=False, encoding="utf-8")

# ---------------- error analysis on segments ----------------
sub, dele, ins = Counter(), Counter(), Counter()
for r, p in zip(seg["tgt"], seg["pred"]):
    r, p = norm_arabic(r), norm_arabic(p)
    for op in Levenshtein.editops(r, p):
        if op.tag == "replace":
            sub[(r[op.src_pos], p[op.dest_pos])] += 1
        elif op.tag == "delete":
            dele[r[op.src_pos]] += 1
        else:
            ins[p[op.dest_pos]] += 1

def grp(mask, label):
    s = seg[mask]
    if len(s) == 0:
        return f"| {label} | 0 | - | - |"
    mm = evaluate(s["tgt"], s["pred"])
    return f"| {label} | {len(s)} | {mm['CER']:.4f} | {mm['exact_match']:.4f} |"

_, _, wv = load_vocabs(P / "vocab.json")
has_oov = seg["src"].map(lambda t: any(w not in wv.stoi for w in t.split()))
has_num = seg["src"].str.contains(r"(?:^| )[0-9]+(?: |$)")
has_dig = seg["src"].str.contains("[0-9]")
L = seg["src"].str.len()
md = [f"# Error analysis: {name}", "",
      "Development split (own split), greedy decoding. Details below are on aligned dev SEGMENTS.", "",
      f"Document level ({len(docs)} docs): CER={m_doc['CER']:.4f} (no diacritics {m_doc['CER_no_diacritics']:.4f}) "
      f"WER={m_doc['WER']:.4f} exact={m_doc['exact_match']:.4f}",
      f"Segment level ({len(seg)} segs): CER={m_seg['CER']:.4f} (no diacritics {m_seg['CER_no_diacritics']:.4f}) "
      f"WER={m_seg['WER']:.4f} exact={m_seg['exact_match']:.4f}", "",
      "## Breakdown (segments)", "", "| subset | n | CER | exact |", "|---|---|---|---|",
      grp(has_dig, "contains digits (as letters or numbers)"),
      grp(has_num, "contains a standalone number token"),
      grp(~has_dig, "no digits"),
      grp(has_oov, f"has word not in word-vocab (count<{config.WORD_MIN_COUNT})"),
      grp(~has_oov, "all words in vocab"),
      grp(L <= 30, "len <= 30 chars"), grp((L > 30) & (L <= 80), "31-80"), grp(L > 80, ">80"),
      "", "## Most frequent character errors (reference -> predicted)", ""]
md += [f"- `{r}` -> `{p}`: {n}" for (r, p), n in sub.most_common(25)]
md += ["", "Most often missed (deleted): " + ", ".join(f"`{c}`:{n}" for c, n in dele.most_common(12)),
       "Most often spurious (inserted): " + ", ".join(f"`{c}`:{n}" for c, n in ins.most_common(12)), ""]
wrong = seg[seg["tgt"].map(norm_arabic) != seg["pred"].map(norm_arabic)]
rng = random.Random(0)
worst = seg[seg["tgt"].str.len() > 0].nlargest(15, "row_cer")
rand = wrong.iloc[rng.sample(range(len(wrong)), min(15, len(wrong)))] if len(wrong) else wrong
for title, d in [("Worst segments (highest per-segment CER; may include misalignments)", worst),
                 ("Random incorrect segments", rand)]:
    md += [f"## {title}", ""]
    for _, r in d.iterrows():
        md += [f"- Franco: `{r['src']}`", f"  - ref : {r['tgt']}", f"  - pred: {r['pred']}"]
    md.append("")
(config.RESULTS_DIR / f"{name}_error_analysis.md").write_text("\n".join(md), encoding="utf-8")
print(json.dumps({k: m[k] for k in ["name", "CER", "CER_test_format", "CER_no_diacritics", "WER", "exact_match", "n_docs"]}, indent=2))
print("segment level:", {k: round(m_seg[k], 4) for k in ["CER", "WER", "exact_match"]})