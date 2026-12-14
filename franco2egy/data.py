"""Data loading, normalisation and the reproducible train/dev split. (No torch needed.)"""
import hashlib
import re
import unicodedata
from pathlib import Path

import pandas as pd

from . import config

REQUIRED_COLS = ["ID", "Franco", "Egyptian"]
_WS = re.compile(r"\s+")
# In Arabizi the apostrophe is part of a letter (3' = غ, 7' = خ, 2' = ق, 6' = ظ). The data writes it both as
# ' (7.2M) and as the typographic ’ (122k, mostly right after a digit, e.g. tet7’allas) -> one symbol.
_APOS = str.maketrans({"\u2019": "'", "`": "'", "\u00b4": "'"})


def norm_franco(s) -> str:
    """NFKC, lower-case, unify apostrophes, collapse whitespace. Digits (2,3,5,7,...) and punctuation are KEPT."""
    return _WS.sub(" ", unicodedata.normalize("NFKC", str(s).translate(_APOS)).lower()).strip()


def norm_arabic(s) -> str:
    """NFKC + whitespace collapse only. Letters/diacritics/punctuation are not altered, so
    the target stays as close as possible to what the hidden-test labels will look like."""
    return _WS.sub(" ", unicodedata.normalize("NFKC", str(s))).strip()


def load_raw(path=None, nrows=None) -> pd.DataFrame:
    """=== THE ONLY PLACE WHERE THE RAW dataset.csv IS READ ===
    Called by scripts/01_audit_data.py and scripts/02_prepare_data.py.
    keep_default_na=False so a literal text such as 'NA' is not turned into NaN;
    only truly empty cells become missing."""
    path = Path(path or config.RAW_DATASET)
    if not path.exists():
        raise FileNotFoundError(
            f"Dataset not found at {path}. Put dataset.csv in data/ or set DATASET_PATH.")
    df = pd.read_csv(path, dtype={"Franco": str, "Egyptian": str}, keep_default_na=False,
                     na_values=[""], encoding="utf-8-sig", nrows=nrows)
    missing = [c for c in REQUIRED_COLS if c not in df.columns]
    if missing:
        raise ValueError(f"Expected columns {REQUIRED_COLS}, found {list(df.columns)}")
    return df


def _bucket(s: str, seed: int) -> float:
    h = hashlib.md5(f"{seed}|{s}".encode("utf-8")).hexdigest()[:8]
    return int(h, 16) / 0xFFFFFFFF


def prepare_splits(df: pd.DataFrame, dev_fraction=config.DEV_FRACTION, seed=config.SEED):
    """Normalise, drop empty rows, split by hashing the NORMALISED Franco string.
    All rows with the same Franco text land on the same side -> no train/dev leakage of inputs.
    Exact duplicate (Franco, Egyptian) pairs are removed from train only."""
    n_raw = len(df)
    df = df.copy()
    df["Franco"] = df["Franco"].fillna("")
    df["Egyptian"] = df["Egyptian"].fillna("")
    df["franco_norm"] = df["Franco"].map(norm_franco)
    df["egyptian_norm"] = df["Egyptian"].map(norm_arabic)
    df = df[(df["franco_norm"] != "") & (df["egyptian_norm"] != "")]
    n_nonempty = len(df)

    uniq = pd.Series(df["franco_norm"].unique())
    is_dev_map = dict(zip(uniq, uniq.map(lambda s: _bucket(s, seed) < dev_fraction)))
    is_dev = df["franco_norm"].map(is_dev_map).astype(bool)

    dev = df[is_dev].reset_index(drop=True)
    train = df[~is_dev]
    n_train_before = len(train)
    train = train.drop_duplicates(subset=["franco_norm", "egyptian_norm"]).reset_index(drop=True)

    overlap = set(train["franco_norm"]) & set(dev["franco_norm"])
    assert not overlap, "train/dev leakage detected"
    report = dict(raw_rows=n_raw, rows_after_dropping_empty=n_nonempty,
                  dev_rows=len(dev), train_rows_before_dedup=n_train_before,
                  train_rows_after_dedup=len(train), dev_fraction=dev_fraction, seed=seed,
                  franco_overlap_train_dev=len(overlap))
    train = train[["ID", "Franco", "Egyptian"]]
    dev = dev[["ID", "Franco", "Egyptian"]]
    return train, dev, report
