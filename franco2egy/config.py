"""Central configuration. The raw dataset path is defined HERE (RAW_DATASET)."""
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

# >>> Raw training file. Default: <project>/data/dataset.csv
# >>> Override without editing code:  export DATASET_PATH=/path/to/dataset.csv
RAW_DATASET = Path(os.environ.get("DATASET_PATH", ROOT / "data" / "dataset.csv"))

# Override with env vars on Kaggle, e.g. PROCESSED_DIR=/kaggle/input/<prep-notebook>/processed
PROCESSED_DIR = Path(os.environ.get("PROCESSED_DIR", ROOT / "data" / "processed"))
CKPT_DIR = Path(os.environ.get("CKPT_DIR", ROOT / "checkpoints"))
RESULTS_DIR = Path(os.environ.get("RESULTS_DIR", ROOT / "results"))

SEED = 42
DEV_FRACTION = 0.02          # share of unique Franco strings held out as dev

# Rows longer than this (in characters) are not used for TRAINING (batching cost).
# Long inputs are handled at inference by chunking, see infer.py.
MAX_TRAIN_SRC_CHARS = 160
MAX_TRAIN_TGT_CHARS = 200
CHUNK_CHARS = 100            # inference chunk size (characters of normalised Franco)

MAX_TRAIN_DOCS = 80000       # documents segmented for training (0 = all). ~30 segments per document
MAX_TRAIN_SEGMENTS = 2000000 # cap on training segments kept
DEV_SEG_DOCS = 2000          # dev documents used to build the aligned dev-segment set
DEV_SEG_MAX = 5000
CHAR_MIN_COUNT = 20          # characters rarer than this in train become <unk>

WORD_MIN_COUNT = 5           # word vocab (for the char+word features)
MAX_WORD_VOCAB = 50000

PAD, SOS, EOS, UNK = 0, 1, 2, 3
SPECIALS = ["<pad>", "<sos>", "<eos>", "<unk>"]
