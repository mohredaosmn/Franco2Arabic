# Franco -> Egyptian Arabic

Converts Egyptian Arabizi text into Egyptian Arabic script. Trained only on the provided `dataset.csv`.
The full explanation is in [REPORT.md](REPORT.md).

**Final system:** LSTM + Transformer + BiLSTM-CTC. Kaggle CER **0.02471**; details in `results/best_model.json`.

## Run the demo
The demo uses the LSTM, the main model of the ensemble, so it answers quickly.
```bash
pip install -r requirements.txt
python app.py                                   # web page; open the link it prints
python app.py --cli "ana 3ayza aroo7 el gam3a"  # one sentence in the terminal
```

## Recreate the final submission
1. Check that the three final models are in `checkpoints/`: `lstm_more_avg.pt`, `v1/tr_more.pt` and
   `v1/bilstm_ctc.pt`. The last one is 125 MB, over GitHub's file limit, so it is not in this repository; it is in
   the project's delivery zip.
2. Put the competition's `test.csv` in `data/`.
   CSV files are not in this repository either. `data/testlike_dev.csv` is in the delivery zip, or create a similar
   one with `python scripts/09_rescore.py --make_dev data/processed/dev_docs.csv --dev data/testlike_dev.csv`.
3. Run these three commands:
```bash
python scripts/10_ensemble3.py --ctc checkpoints/v1/bilstm_ctc.pt --tr checkpoints/v1/tr_more.pt \
  --dev data/testlike_dev.csv --test data/test.csv --output submission_check.csv --cache data/processed/nbest
python scripts/11_ensemble_multi.py --input data/test.csv \
  --nbest data/processed/nbest/ens3_lstm_more_avg_test_b8.pkl --out data/processed/nbest/test \
  --model ctc1=checkpoints/v1/bilstm_ctc.pt --model tr1=checkpoints/v1/tr_more.pt \
  --model lstm=checkpoints/lstm_more_avg.pt
python scripts/12_pick_weights.py --csv data/test.csv --scores data/processed/nbest/test \
  --names lstm,tr1,ctc1 --weights lstm=.8,tr1=.1,ctc1=.1 --output Solution.csv
```

## Train
Put `dataset.csv` in `data/`. It is read only by `load_raw()` in `franco2egy/data.py`; the path is `RAW_DATASET` in
`franco2egy/config.py`.
```bash
python scripts/01_audit_data.py     # data report
python scripts/02_prepare_data.py   # training and development files
bash run_all.sh                     # audit, preparation and the seven feature/model experiments
```
The larger runs used Kaggle GPUs: see `kaggle/`.

## Folders
| folder | contents |
|---|---|
| `franco2egy/` | Normalization, segmentation, features, models, metrics and inference |
| `scripts/` | Numbered steps, from looking at the data (00) to the final submission (12) |
| `kaggle/` | GPU training scripts and notebook |
| `results/` | Data reports, development scores and error analysis |
| `tests/` | Tests for the sentence alignment |
