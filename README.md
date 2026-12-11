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
python scripts/02_prepare_data.py               # -> data/processed/{train_segments,dev_segments,dev_docs}.csv, vocab.json, split_report.json
# quick trial first (recommended):
python scripts/03_train.py --name try --model lstm --features embed --epochs 1 --max_train_rows 50000 --batch_size 16
python scripts/04_evaluate.py --ckpt checkpoints/try.pt --batch_size 16
# everything (7 experiments), then pick the best by DEV CER:
EPOCHS=8 BS=16 MAXROWS=0 bash run_all.sh
python scripts/05_compare_and_select.py         # -> results/comparison.md, checkpoints/best_model.pt
```
When `results/` contains metrics from older runs, pass `--names run1 run2 ...` to compare only the current
experiments.
`run_all.sh` reruns audit and data preparation before training. To train only one configuration using
already prepared data:
```bash
python scripts/02_prepare_data.py --max_train_docs 80000 --max_train_segments 1000000
python scripts/03_train.py --name final_1m_lstm_charword --model lstm --features charword \
  --epochs 8 --batch_size 16 --max_train_rows 0 --dev_eval_rows 3000
python scripts/04_evaluate.py --ckpt checkpoints/final_1m_lstm_charword.pt --batch_size 16
```

### Apple Silicon
`franco2egy.infer.get_device()` selects Apple MPS automatically when available. On this Mac, batch size 128
ran out of MPS memory; batch size 16 completed training. Training AMP is enabled only for CUDA, so `--amp`
does not accelerate MPS.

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
* **Document alignment:** when sentence counts differ, a same-position prefix is used only if at least 90% of its
  pairs pass the existing length-ratio check; remaining units are treated as unmatched. Otherwise, length-based
  dynamic alignment is used, and low-ratio pairs are discarded.
* **Metrics** (`franco2egy/metrics.py`): corpus-level CER = char edit distance / reference chars; WER = word edit
  distance / reference words; exact match = fraction identical. Both sides NFKC + whitespace-collapsed.
  Decoding is greedy (no beam search).

## Tested here vs. not tested here
Verified on the provided dataset: all seven configurations were screened on the same 50,000 prepared segments
for two epochs; the selected LSTM + charword configuration was trained on 1,000,000 prepared segments from
80,000 training documents for eight epochs on Apple MPS. Its development CER/WER were 0.1426/0.2368 at
document level and 0.0859/0.1868 at segment level. `checkpoints/best_model.pt` contains this final model.
Metrics are from a 300-document and 5,000-segment development sample. The CLI demo was run successfully.
These are development results, not hidden-test scores.

Not verified: hidden-test predictions (the test file has not been supplied), the Gradio web UI, and CUDA AMP.
The prepared training set contains 1,000,000 segments produced from 80,000 training documents; it does not
include every document in the raw training split. See `data/processed/split_report.json`.
