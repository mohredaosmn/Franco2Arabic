"""Normalise, split (reproducible, leakage-free) and build vocabularies."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import argparse
import json

from franco2egy import config
from franco2egy.data import load_raw, prepare_splits
from franco2egy.vocab import Vocab, save_vocabs

ap = argparse.ArgumentParser()
ap.add_argument("--path", default=None, help="override dataset path (default config.RAW_DATASET)")
ap.add_argument("--nrows", type=int, default=None, help="debug: read only first N rows")
ap.add_argument("--dev_fraction", type=float, default=config.DEV_FRACTION)
ap.add_argument("--seed", type=int, default=config.SEED)
a = ap.parse_args()

df = load_raw(a.path, a.nrows)                      # <-- dataset is read here
train, dev, report = prepare_splits(df, a.dev_fraction, a.seed)
del df
config.PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
train.to_csv(config.PROCESSED_DIR / "train.csv", index=False, encoding="utf-8")
dev.to_csv(config.PROCESSED_DIR / "dev.csv", index=False, encoding="utf-8")

# vocabularies come from TRAIN only
sv = Vocab.build_chars(train["franco_norm"])
tv = Vocab.build_chars(train["egyptian_norm"])
wv = Vocab.build_words(train["franco_norm"])
save_vocabs(config.PROCESSED_DIR / "vocab.json", sv, tv, wv)
report.update(src_char_vocab=len(sv), tgt_char_vocab=len(tv), word_vocab=len(wv))
(config.PROCESSED_DIR / "split_report.json").write_text(json.dumps(report, indent=2))
print(json.dumps(report, indent=2))
