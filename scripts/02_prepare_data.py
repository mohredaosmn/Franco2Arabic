"""Split documents (reproducible, leakage-free), cut them into aligned short segments, build vocabularies.
Outputs in data/processed/: train_segments.csv, dev_segments.csv, dev_docs.csv, vocab.json, split_report.json"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import argparse
import json
import random
from collections import Counter
from multiprocessing import Pool

import pandas as pd

from franco2egy import config
from franco2egy.data import load_raw, norm_arabic, norm_franco, prepare_splits
import re

from franco2egy.postprocess import has_arabic, has_latin, remove_emoji, to_test_format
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
ap.add_argument("--workers", type=int, default=1, help="processes for segmentation (Linux/Kaggle: os.cpu_count())")
ap.add_argument("--keep_noisy", action="store_true", help="disable the TA-note segment filters (ablation only)")
ap.add_argument("--filter_low_confidence_alignments", action="store_true",
                help="drop suspect equal-count alignments (experimental; disabled by default)")

# standalone number token in Franco: whitespace/bracket before, whitespace/punctuation after.
# (NOT followed by an apostrophe: 3' 2' 6' are letters in Arabizi, e.g. 3'wamel)
_NUMBER = re.compile(r"(?:^|(?<=[\s(\[\"]))\d+(?:[.,]\d+)*(?=$|[\s.,!?;:)\]\"%-])")
_ANY_DIGIT = re.compile(r"[0-9\u0660-\u0669]")


def clean_pair(sf, se, keep_noisy=False):
    """TA notes + FAQ, per aligned segment. Returns (src, tgt, None) or (None, None, reason).
    Whole SEGMENTS are dropped (not whole documents), which keeps most of the data."""
    if not keep_noisy:
        if has_arabic(sf):
            return None, None, "drop_arabic_in_franco"        # TA note 2 / FAQ Q2: test Franco has none
        if has_latin(se):
            return None, None, "drop_latin_in_target"         # TA note 3 / FAQ Q1: model must transliterate
        if _NUMBER.search(sf) and not _ANY_DIGIT.search(se):
            return None, None, "drop_number_written_as_words"  # TA note 6 example (~rare): digits -> words
    src = norm_franco(remove_emoji(sf))                       # TA note 4
    tgt = norm_arabic(to_test_format(se))                     # FAQ Q5/Q6: Arabic digits + punctuation
    if not src or not tgt:
        return None, None, "drop_empty_after_cleaning"
    return src, tgt, None


def _segment_chunk(args):
    pairs, keep_noisy, filter_low_confidence = args
    stats, rows = Counter(), []
    for f, e in pairs:
        for sf, se in segment_pair(f, e, stats=stats, filter_low_confidence=filter_low_confidence):
            src, tgt, reason = clean_pair(sf, se, keep_noisy)
            if reason:
                stats[reason] += 1
            else:
                rows.append((src, tgt))
    return rows, stats


def segments_of(docs, stats, workers=1, keep_noisy=False, filter_low_confidence=False):
    pairs = list(zip(docs["Franco"], docs["Egyptian"]))
    chunks = [(pairs[i:i + 2000], keep_noisy, filter_low_confidence)
              for i in range(0, len(pairs), 2000)]
    rows = []
    if workers > 1 and len(chunks) > 1:
        with Pool(workers) as pool:
            results = pool.imap(_segment_chunk, chunks)
            for k, (r, st) in enumerate(results, 1):
                rows += r
                stats.update(st)
                if k % 20 == 0:
                    print(f"  segmented {min(k * 2000, len(pairs))}/{len(pairs)} documents", flush=True)
    else:
        for c in chunks:
            r, st = _segment_chunk(c)
            rows += r
            stats.update(st)
    return pd.DataFrame(rows, columns=["src", "tgt"])


def main():
    a = ap.parse_args()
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
    filter_low_confidence = a.filter_low_confidence_alignments
    train = segments_of(train_docs, tstats, a.workers, a.keep_noisy, filter_low_confidence)
    n_before = len(train)
    train = train.drop_duplicates().reset_index(drop=True)
    if len(train) > a.max_train_segments:
        train = train.sample(a.max_train_segments, random_state=a.seed).reset_index(drop=True)
    train.to_csv(P / "train_segments.csv", index=False, encoding="utf-8")

    dstats = Counter()
    dev_seg = segments_of(dev_docs.head(config.DEV_SEG_DOCS), dstats, a.workers, a.keep_noisy,
                          filter_low_confidence).drop_duplicates()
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

if __name__ == "__main__":     # guard needed: worker processes re-import this file
    main()
