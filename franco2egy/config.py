"""Central configuration. The raw dataset path is defined HERE (RAW_DATASET)."""
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

# >>> Raw training file. Default: <project>/data/dataset.csv
# >>> Override without editing code:  export DATASET_PATH=/path/to/dataset.csv
RAW_DATASET = Path(os.environ.get("DATASET_PATH", ROOT / "data" / "dataset.csv"))

PROCESSED_DIR = ROOT / "data" / "processed"
CKPT_DIR = ROOT / "checkpoints"
RESULTS_DIR = ROOT / "results"

SEED = 42
DEV_FRACTION = 0.02          # share of unique Franco strings held out as dev

# Rows longer than this (in characters) are not used for TRAINING (batching cost).
# Long inputs are handled at inference by chunking, see infer.py.
MAX_TRAIN_SRC_CHARS = 160
MAX_TRAIN_TGT_CHARS = 200
CHUNK_CHARS = 100            # inference chunk size (characters of normalised Franco)

WORD_MIN_COUNT = 5           # word vocab (for the char+word features)
MAX_WORD_VOCAB = 50000

PAD, SOS, EOS, UNK = 0, 1, 2, 3
SPECIALS = ["<pad>", "<sos>", "<eos>", "<unk>"]
