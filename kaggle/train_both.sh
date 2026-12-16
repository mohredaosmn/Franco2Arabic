#!/usr/bin/env bash
# Kaggle (GPU T4 x2): train two models in parallel, one per GPU, then evaluate both on the dev split.
#   GPU 0: LSTM char+word, warm-started from checkpoints/best_model_old.pt (the previous final model)
#   GPU 1: character Transformer encoder-decoder from scratch (fixed embedding scaling). Sized for a T4:
#          d=384/6+4 layers ran 0.56 s/step and ~30 s per decoded batch (test decoding would take hours);
#          d=256 with a deep encoder and shallow decoder is ~3x cheaper to train and to decode.
#   Both: loss truncation 10% (noisy pairs: MSA references, extra sentences; see results/eda_full.md)
# Usage (from the repo root):
#   PROCESSED_DIR=/kaggle/input/<prep-notebook>/processed bash kaggle/train_both.sh 10      # full run, 10 h
#   PROCESSED_DIR=... EVAL_EVERY=500 DEV_ROWS=300 bash kaggle/train_both.sh 0.25          # 15-min trial
set -euo pipefail
HOURS=${1:-10}
EVAL_EVERY=${EVAL_EVERY:-8000}
DEV_ROWS=${DEV_ROWS:-2000}
export CKPT_DIR=${CKPT_DIR:-/kaggle/working/checkpoints}
export RESULTS_DIR=${RESULTS_DIR:-/kaggle/working/results}
mkdir -p "$CKPT_DIR" "$RESULTS_DIR"
: "${PROCESSED_DIR:?set PROCESSED_DIR to the folder with train_segments.csv / dev_segments.csv / dev_docs.csv}"

CUDA_VISIBLE_DEVICES=0 python scripts/03_train.py --name lstm_full --init_ckpt checkpoints/best_model_old.pt \
  --batch_size 256 --lr 5e-4 --warmup 1000 --epochs 20 --loss_trunc 0.1 \
  --eval_every "$EVAL_EVERY" --dev_eval_rows "$DEV_ROWS" --max_hours "$HOURS" --amp \
  > "$RESULTS_DIR/lstm_full.log" 2>&1 &
P0=$!

CUDA_VISIBLE_DEVICES=1 python scripts/03_train.py --name transformer_full --model transformer --features embed \
  --d_model 256 --heads 4 --enc_layers 6 --dec_layers 3 --ff 1024 --dropout 0.1 \
  --batch_size 256 --lr 5e-4 --warmup 4000 --label_smoothing 0.1 --epochs 20 --loss_trunc 0.1 --loss_trunc_after 4000 \
  --eval_every "$EVAL_EVERY" --dev_eval_rows "$DEV_ROWS" --max_hours "$HOURS" --amp \
  > "$RESULTS_DIR/transformer_full.log" 2>&1 &
P1=$!

# progress while waiting (Kaggle shows this in the log)
while kill -0 $P0 2>/dev/null || kill -0 $P1 2>/dev/null; do
  sleep 600
  echo "=== $(date) ==="; tail -n 2 "$RESULTS_DIR/lstm_full.log"; tail -n 2 "$RESULTS_DIR/transformer_full.log"
done
wait $P0 || echo "LSTM run FAILED (see lstm_full.log)"
wait $P1 || echo "Transformer run FAILED (see transformer_full.log)"

# same 300 dev documents + dev segments as the earlier results -> directly comparable
CUDA_VISIBLE_DEVICES=0 python scripts/04_evaluate.py --ckpt "$CKPT_DIR/lstm_full.pt" --batch_size 256 \
  > "$RESULTS_DIR/lstm_full_eval.log" 2>&1 &
CUDA_VISIBLE_DEVICES=1 python scripts/04_evaluate.py --ckpt "$CKPT_DIR/transformer_full.pt" --batch_size 256 \
  > "$RESULTS_DIR/transformer_full_eval.log" 2>&1 &
wait
tail -n 12 "$RESULTS_DIR/lstm_full_eval.log" "$RESULTS_DIR/transformer_full_eval.log"
