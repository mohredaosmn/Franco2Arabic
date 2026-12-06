# Franco / Arabizi -> Egyptian Arabic (script) — NLP Project F26

Character-level sequence-to-sequence transliteration. Trained ONLY on the provided `dataset.csv`
(no external data, no pretrained models/embeddings).

## Where the dataset is imported (the answer to "which file?")
* **Reading code:** `franco2egy/data.py` -> function `load_raw()` (the only place `dataset.csv` is read).
* **Path setting:** `franco2egy/config.py` -> `RAW_DATASET` (default `data/dataset.csv`, or set env `DATASET_PATH`).
* **Called from:** `scripts/01_audit_data.py` and `scripts/02_prepare_data.py`. Every later step reads the
  processed files in `data/processed/` instead.

## Setup (run all commands from the project root)
```bash
pip install -r requirements.txt            # a GPU (Colab/Kaggle/lab) is strongly recommended for training
mkdir -p data && cp /path/to/dataset.csv data/dataset.csv     # or: export DATASET_PATH=/path/to/dataset.csv
```
Memory note: a 3 GB CSV loaded with pandas can need >10 GB RAM. If you run out, use
`python scripts/02_prepare_data.py --nrows 200000` for a first pass, or a machine with more RAM.

## Pipeline
```bash
python scripts/01_audit_data.py                 # -> results/data_audit.md  (no rows printed; add --show_samples N to see some)
python scripts/02_prepare_data.py               # -> data/processed/{train,dev}.csv, vocab.json, split_report.json
# quick trial first (recommended):
python scripts/03_train.py --name try --model lstm --features embed --epochs 1 --max_train_rows 50000 --amp
python scripts/04_evaluate.py --ckpt checkpoints/try.pt
# everything (7 experiments), then pick the best by DEV CER:
bash run_all.sh                                 # env: EPOCHS=8 BS=128 MAXROWS=0
python scripts/05_compare_and_select.py         # -> results/comparison.md, checkpoints/best_model.pt
```
Single experiment: `python scripts/03_train.py --name lstm_ngram --model lstm --features ngram --epochs 8 --amp`
then `python scripts/04_evaluate.py --ckpt checkpoints/lstm_ngram.pt`.

## Demo
```bash
python app.py                                   # web UI (gradio)
python app.py --cli "ana 3ayza aroo7 el gam3a"  # command line
```
## Hidden test predictions (when the instructor supplies the file)
```bash
python scripts/06_predict.py --input path/to/test.csv --output submission.csv
```
Assumed schema (brief does not specify it): input columns `ID,Franco`; output `ID,Egyptian`, same row order.
Change with `--id_col --text_col --out_col`.

## Design summary
* **Normalisation** (`franco2egy/data.py`): Franco -> NFKC, lower-case, whitespace collapse. Digits/punctuation kept
  (2,3,5,7... are letters in Arabizi). Target -> NFKC + whitespace collapse only (so it stays comparable with the
  hidden labels). Elongation squeezing / diacritic stripping are deliberately NOT applied; check `results/data_audit.md`
  and change only if the audit justifies it.
* **Split:** hash of the normalised Franco string (seeded) -> all copies of one input fall on the same side (no leakage);
  exact duplicate pairs removed from train only. IDs preserved.
* **Features:** `onehot`, `embed` (trainable char embedding), `ngram` (char + hashed bi/tri-gram embeddings),
  `charword` (char embedding + embedding of the containing word). Compared against each other on dev.
* **Models:** BiLSTM encoder-decoder with attention; Transformer encoder-decoder (pre-norm). Both character level,
  label smoothing 0.05, AdamW, warm-up + cosine LR, gradient clipping.
* **Long inputs:** training rows longer than 160/200 chars are skipped; at inference text is split into <=100-char
  word-boundary chunks, decoded separately, and re-joined.
* **Metrics** (`franco2egy/metrics.py`): corpus-level CER = char edit distance / reference chars; WER = word edit
  distance / reference words; exact match = fraction identical. Both sides NFKC + whitespace-collapsed.
  Decoding is greedy (no beam search).

## Tested here vs. NOT tested here
Verified in the build sandbox on a 17-row toy file (plumbing only, NOT real data; no real scores): audit, prepare, all 7
model/feature combinations train, evaluate, compare/select, predict, CLI demo. NOT verified: anything on the real
`dataset.csv`, GPU/AMP path, the gradio web UI, training time/accuracy, memory use on 3 GB.
