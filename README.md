# Franco / Arabizi → Egyptian Arabic (script): NLP Project F26

Character-level sequence-to-sequence transliteration. We trained **only** on the competition's `train.csv`
(= `dataset.csv`): no external data, no pretrained models or embeddings. The full write-up (pipeline,
preprocessing, features, models, results, final model choice) is in **[REPORT.md](REPORT.md)**.

## Setup
```bash
pip install -r requirements.txt
```
Final checkpoints are in `checkpoints/`: `best_model.pt` is the LSTM, the default everywhere. Transformer and
CTC checkpoints are linked in REPORT.md, Section 8.

## Demo
```bash
python app.py --cli "ana 3ayez a2ollak 7aga mohemma"                       # LSTM, beam 4
python app.py --cli "ana 3ayez a2ollak 7aga mohemma" --tr checkpoints/tr_more_a.pt   # LSTM + Transformer ensemble
python app.py                                                               # web UI (gradio)
```

## Predict the test file
```bash
python scripts/06_predict.py --input test.csv --output Solution.csv --beam 8      # LSTM beam 8
python scripts/09_rescore.py --tr checkpoints/tr_more_a.pt --lam <λ> --test test.csv --output Solution.csv  # ensemble
```
Input columns `ID, Franco`; output `ID, Egyptian`, same row order as the input.

## Full pipeline (GPU recommended; we used Kaggle T4 x2)
```bash
export DATASET_PATH=/path/to/train.csv
python scripts/01_audit_data.py                    # -> results/data_audit.md
python scripts/07_eda.py                           # -> results/eda_full.md (TA notes / FAQ statistics)
PROCESSED_DIR=data/processed python scripts/02_prepare_data.py --max_train_docs 0 --max_train_segments 12000000 --workers 4
#   -> train_segments.csv, dev_segments.csv, dev_docs.csv, vocab.json, split_report.json
PROCESSED_DIR=data/processed bash kaggle/train_both.sh 10     # LSTM (GPU 0) + Transformer (GPU 1), 10 h
PROCESSED_DIR=data/processed bash kaggle/train_more.sh 5.5    # continue training, two seeds + weight averaging
PROCESSED_DIR=data/processed bash kaggle/train_ctc.sh 7       # CTC model, two upsampling factors
python scripts/04_evaluate.py --ckpt checkpoints/<run>.pt     # 300 dev documents + 5,000 dev segments
python scripts/09_rescore.py --make_dev data/processed/dev_docs.csv --dev data/testlike_dev.csv   # test-like dev set
python scripts/09_rescore.py --tr <transformer.pt> --dev data/testlike_dev.csv                   # tune ensemble weight
```
Single runs: `python scripts/03_train.py --name <run> --model lstm|transformer|ctc --features onehot|embed|ngram|charword ...`
(`--help` lists all options: `--max_hours`, `--amp`, `--loss_trunc`, `--init_ckpt`, `--resume`).
Average checkpoints: `python scripts/08_average_checkpoints.py --out avg.pt a.pt b.pt`.

## Code map
| File | Role |
|---|---|
| `franco2egy/config.py` | Paths (env `DATASET_PATH`, `PROCESSED_DIR`, `CKPT_DIR`, `RESULTS_DIR`), constants |
| `franco2egy/data.py` | Loading, normalisation, leakage-free hashed dev split |
| `franco2egy/segment.py` | Sentence/clause alignment of documents (training) and piece splitting (inference) |
| `franco2egy/postprocess.py` | Test format: Arabic digits and punctuation, no Latin, no emoji |
| `franco2egy/vocab.py`, `torch_data.py` | Vocabularies, datasets, length-bucketed batches |
| `franco2egy/models.py` | 4 feature representations; BiLSTM+attention, Transformer, CTC; beam search |
| `franco2egy/infer.py` | Checkpoint loading and document transliteration |
| `franco2egy/rescore.py` | LSTM n-best + Transformer rescoring ensemble |
| `franco2egy/metrics.py` | Corpus CER, WER, exact match |
