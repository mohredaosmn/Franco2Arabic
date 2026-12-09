"""Create a SMALL zip for Colab/Kaggle: code + a subset of the processed data."""
import shutil
import sys
from pathlib import Path

import pandas as pd

N_TRAIN = int(sys.argv[1]) if len(sys.argv) > 1 else 400000
N_DOCS = 300
root = Path(__file__).resolve().parent
P = root / "data" / "processed"
tmp = root / "_bundle"
out = tmp / "franco2egy_project"
shutil.rmtree(tmp, ignore_errors=True)
(out / "data" / "processed").mkdir(parents=True)
(out / "results").mkdir()
(out / "checkpoints").mkdir()
for d in ["franco2egy", "scripts"]:
    shutil.copytree(root / d, out / d, ignore=shutil.ignore_patterns("__pycache__"))
for f in ["requirements.txt", "run_all.sh", "README.md"]:
    if (root / f).exists():
        shutil.copy(root / f, out / f)

pd.read_csv(P / "train_segments.csv", dtype=str, keep_default_na=False, nrows=N_TRAIN).to_csv(
    out / "data" / "processed" / "train_segments.csv", index=False, encoding="utf-8")
shutil.copy(P / "dev_segments.csv", out / "data" / "processed" / "dev_segments.csv")
shutil.copy(P / "vocab.json", out / "data" / "processed" / "vocab.json")
docs = pd.read_csv(P / "dev_docs.csv", dtype=str, keep_default_na=False)
docs.sample(min(N_DOCS, len(docs)), random_state=42).to_csv(
    out / "data" / "processed" / "dev_docs.csv", index=False, encoding="utf-8")

shutil.make_archive(str(root / "franco_small"), "zip", tmp, "franco2egy_project")
shutil.rmtree(tmp)
size = (root / "franco_small.zip").stat().st_size / 1e6
print(f"created franco_small.zip ({size:.1f} MB) with {N_TRAIN} training segments and {N_DOCS} dev documents")
