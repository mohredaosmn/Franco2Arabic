"""Print the beginning of a few rows so you can SEE what the data looks like.
Usage: python scripts/00_peek_rows.py --n 3 --width 400"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import argparse

from franco2egy.data import load_raw

ap = argparse.ArgumentParser()
ap.add_argument("--n", type=int, default=3)
ap.add_argument("--width", type=int, default=400, help="characters shown per field")
ap.add_argument("--nrows", type=int, default=5000, help="read only the first N rows (fast)")
a = ap.parse_args()
df = load_raw(nrows=a.nrows).dropna().sample(a.n, random_state=1)
for _, r in df.iterrows():
    print(f"--- ID {r['ID']} | Franco {len(r['Franco'])} chars | Egyptian {len(r['Egyptian'])} chars")
    print("FRANCO  :", r["Franco"][:a.width])
    print("EGYPTIAN:", r["Egyptian"][:a.width])