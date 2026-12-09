"""Audit the raw dataset (shape, missing, duplicates, characters, lengths, alignment).
Writes results/data_audit.md. Prints NO row contents unless --show_samples N is given."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import argparse
import warnings
warnings.filterwarnings("ignore", message="This pattern is interpreted")
import re
from collections import Counter

import pandas as pd

from franco2egy import config
from franco2egy.data import load_raw, norm_franco, norm_arabic

ap = argparse.ArgumentParser()
ap.add_argument("--path", default=None)
ap.add_argument("--nrows", type=int, default=None)
ap.add_argument("--show_samples", type=int, default=0)
a = ap.parse_args()

df = load_raw(a.path, a.nrows)
L = []
def out(s=""):
    print(s); L.append(s)

out(f"# Data audit\n\nfile: {a.path or config.RAW_DATASET}\n")
out(f"- shape: {df.shape}; columns: {list(df.columns)}")
out(f"- dtypes: {dict(df.dtypes.astype(str))}")
out(f"- missing per column: {df[['ID','Franco','Egyptian']].isna().sum().to_dict()}")
out(f"- ID unique: {df['ID'].is_unique}")
f = df["Franco"].fillna(""); e = df["Egyptian"].fillna("")
out(f"- whitespace-only/empty Franco: {(f.str.strip()=='').sum()}, Egyptian: {(e.str.strip()=='').sum()}")
fn, en = f.map(norm_franco), e.map(norm_arabic)
out(f"- duplicate full rows (Franco,Egyptian raw): {df.duplicated(['Franco','Egyptian']).sum()}")
out(f"- duplicate normalised pairs: {pd.DataFrame({'f':fn,'e':en}).duplicated().sum()}")
out(f"- duplicate normalised Franco strings: {fn.duplicated().sum()}")
g = pd.DataFrame({'f': fn, 'e': en}).groupby('f')['e'].nunique()
out(f"- Franco strings with >1 distinct Egyptian target: {(g>1).sum()}")
out("\n## Lengths (characters / words)")
for name, s in [("Franco", f), ("Egyptian", e)]:
    out(f"- {name} chars  percentiles 50/90/99/99.9/max: {s.str.len().quantile([.5,.9,.99,.999,1]).round(1).tolist()}")
    out(f"- {name} words  percentiles 50/90/99/99.9/max: {s.str.split().str.len().quantile([.5,.9,.99,.999,1]).round(1).tolist()}")
wf, we = f.str.split().str.len(), e.str.split().str.len()
out(f"- rows with equal Franco/Egyptian word counts: {(wf==we).mean():.3f}  (1:1 word alignment is NOT guaranteed)")
out(f"- rows longer than training limits (src>{config.MAX_TRAIN_SRC_CHARS} or tgt>{config.MAX_TRAIN_TGT_CHARS} chars): "
    f"{((fn.str.len()>config.MAX_TRAIN_SRC_CHARS)|(en.str.len()>config.MAX_TRAIN_TGT_CHARS)).mean():.3f}")
out("\n## Franco side")
out(f"- rows with uppercase letters: {f.str.contains(r'[A-Z]').mean():.3f}")
out(f"- rows with digits: {f.str.contains(r'[0-9]').mean():.3f}")
dig = Counter()
for t in f.head(200000): dig.update(ch for ch in t if ch.isdigit())
out(f"- digit frequency (first 200k rows): {dict(sorted(dig.items()))}")
out(f"- rows with leading/trailing/multiple spaces: {(f!=f.str.strip()).mean():.3f} / {f.str.contains('  ').mean():.3f}")
REP = f.str.contains(r'(.)\1{2,}').mean()
out(f"- rows with 3+ repeated letters (elongation, e.g. 'hellooo'): {REP:.3f}")
out(f"- rows with non-ASCII chars: {f.map(lambda t: not t.isascii()).mean():.3f}")
cs = Counter()
for t in f.head(200000): cs.update(t)
out(f"- most frequent Franco chars (first 200k): {''.join(c for c,_ in cs.most_common(80))}")
out(f"- non-alphanumeric Franco chars (first 200k): {''.join(sorted(c for c in cs if not c.isalnum() and c!=' '))}")
out("\n## Egyptian side")
ce = Counter()
for t in e.head(200000): ce.update(t)
arab = lambda c: '\u0600' <= c <= '\u06FF'
out(f"- Arabic-block chars: {sum(v for c,v in ce.items() if arab(c))}, Latin letters: {sum(v for c,v in ce.items() if c.isascii() and c.isalpha())}, digits: {sum(v for c,v in ce.items() if c.isdigit())}")
DIAC = e.str.contains('[\u064B-\u0652]').mean(); TAT = e.str.contains('\u0640').mean()
out(f"- rows with Arabic diacritics (U+064B-0652): {DIAC:.3f}; tatweel: {TAT:.3f}")
out(f"- distinct Egyptian chars (first 200k): {len(ce)}; non-Arabic non-space chars: {''.join(sorted(c for c in ce if not arab(c) and c!=' '))[:200]}")
out(f"- rows containing Latin letters in the Egyptian target: {e.str.contains('[A-Za-z]').mean():.3f}")
if a.show_samples:
    out("\n## Samples (requested)")
    for _, r in df.sample(a.show_samples, random_state=0).iterrows():
        out(f"- {r['ID']} | {r['Franco']} | {r['Egyptian']}")
config.RESULTS_DIR.mkdir(exist_ok=True)
(config.RESULTS_DIR / "data_audit.md").write_text("\n".join(L), encoding="utf-8")
print("\nwritten:", config.RESULTS_DIR / "data_audit.md")
