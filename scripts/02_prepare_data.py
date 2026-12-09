"""Split documents (reproducible, leakage-free), cut them into aligned short segments, build vocabularies.
Outputs in data/processed/: train_segments.csv, dev_segments.csv, dev_docs.csv, vocab.json, split_report.json"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import argparse
import json
import random
from collections import Counter

import pandas as pd

from franco2egy import config
from franco2egy.data import load_raw, norm_arabic, norm_franco, prepare_splits
from franco2egy.segment import segment_pair
from franco2egy.vocab import Vocab, save_vocabs

ap = argparse.ArgumentParser()
ap.add_argument("--path", default=None, help="override dataset path (default config.RAW_DATASET)")
ap.add_argument("--nrows", type=int, default=None, help="debug: read only first N rows")
ap.add_argument("--dev_fraction", type=float, default=config.DEV_FRACTION)
ap.add_argument("--seed", type=int, default=config.SEED)
ap.add_argument("--max_train_docs", type=int, default=config.MAX_TRAIN_DOCS, help="0 = all train documents")
ap.add_argument("--max_train_segments", type=int, default=config.MAX_TRAIN_SEGMENTS)
ap.add_argument("--char_min_count", type=int, default=config.CHAR_MIN_COUNT)
a = ap.parse_args()


def segments_of(docs, stats):
    rows = []
    for f, e in zip(docs["Franco"], docs["Egyptian"]):
        for sf, se in segment_pair(f, e, stats=stats):
            rows.append((norm_franco(sf), norm_arabic(se)))
    return pd.DataFrame(rows, columns=["src", "tgt"])


df = load_raw(a.path, a.nrows)                      # <-- dataset is read here
train_docs, dev_docs, report = prepare_splits(df, a.dev_fraction, a.seed)
del df
P = config.PROCESSED_DIR
P.mkdir(parents=True, exist_ok=True)
dev_docs.to_csv(P / "dev_docs.csv", index=False, encoding="utf-8")      # full documents, raw text

if a.max_train_docs and len(train_docs) > a.max_train_docs:
    train_docs = train_docs.sample(a.max_train_docs, random_state=a.seed)
print(f"segmenting {len(train_docs)} train documents ...")
tstats = Counter()
train = segments_of(train_docs, tstats)
n_before = len(train)
train = train.drop_duplicates().reset_index(drop=True)
if len(train) > a.max_train_segments:
    train = train.sample(a.max_train_segments, random_state=a.seed).reset_index(drop=True)
train.to_csv(P / "train_segments.csv", index=False, encoding="utf-8")

dstats = Counter()
dev_seg = segments_of(dev_docs.head(config.DEV_SEG_DOCS), dstats).drop_duplicates()
train_src = set(train["src"])
leak = dev_seg["src"].isin(train_src)
dev_seg = dev_seg[~leak]
dev_seg = dev_seg.sample(min(config.DEV_SEG_MAX, len(dev_seg)), random_state=a.seed).reset_index(drop=True)
dev_seg.to_csv(P / "dev_segments.csv", index=False, encoding="utf-8")

sv = Vocab.build_chars(train["src"], a.char_min_count)
tv = Vocab.build_chars(train["tgt"], a.char_min_count)
wv = Vocab.build_words(train["src"])
save_vocabs(P / "vocab.json", sv, tv, wv)
report.update(train_docs_segmented=int(tstats["documents"]), train_segments_before_dedup=n_before,
              train_segments=len(train), dev_docs=len(dev_docs), dev_segments=len(dev_seg),
              dev_segments_removed_as_seen_in_train=int(leak.sum()),
              alignment_stats_train=dict(tstats), src_char_vocab=len(sv), tgt_char_vocab=len(tv),
              word_vocab=len(wv), char_min_count=a.char_min_count)
(P / "split_report.json").write_text(json.dumps(report, indent=2))
print(json.dumps(report, indent=2))
print("\nSample of aligned segments (first 3):")
for s_, t_ in train.head(3).itertuples(index=False):
    print("  FRANCO  :", s_[:120]); print("  EGYPTIAN:", t_[:120])