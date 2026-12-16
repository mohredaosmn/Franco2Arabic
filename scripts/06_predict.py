"""Generate the submission for the hidden Franco test file.
ASSUMED schema (the brief does not specify it): input has columns ID and Franco;
output has columns ID,Egyptian. Change with --id_col/--text_col/--out_col if the instructor's differs."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import argparse

import pandas as pd

from franco2egy import config
from franco2egy.infer import load_bundle, transliterate

ap = argparse.ArgumentParser()
ap.add_argument("--input", required=True, help="hidden test CSV")
ap.add_argument("--output", default="submission.csv")
ap.add_argument("--ckpt", default=str(config.CKPT_DIR / "lstm_more_avg.pt"))
ap.add_argument("--id_col", default="ID")
ap.add_argument("--text_col", default="Franco")
ap.add_argument("--out_col", default="Egyptian")
ap.add_argument("--batch_size", type=int, default=128)
ap.add_argument("--beam", type=int, default=8, help="beam size (1 = greedy); dev CER 0.1026 greedy -> 0.1004 beam 8")
a = ap.parse_args()

df = pd.read_csv(a.input, dtype={a.text_col: str}, keep_default_na=False, na_values=[""], encoding="utf-8-sig")
if a.text_col not in df.columns:
    raise SystemExit(f"column {a.text_col!r} not in {list(df.columns)}; use --text_col")
if a.id_col not in df.columns:
    print(f"WARNING: no {a.id_col!r} column; using row numbers as IDs")
    df[a.id_col] = range(len(df))
bundle = load_bundle(a.ckpt)
preds = transliterate(bundle, df[a.text_col].fillna("").tolist(), batch_size=a.batch_size, beam=a.beam)
pd.DataFrame({a.id_col: df[a.id_col], a.out_col: preds}).to_csv(a.output, index=False, encoding="utf-8")
print(f"wrote {len(preds)} predictions -> {a.output}  (row order and IDs preserved)")
