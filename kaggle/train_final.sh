#!/usr/bin/env bash
# Kaggle (GPU T4 x2), last round: two models for the 3-model ensemble (scripts/10_ensemble3.py).
#   GPU 0: BiLSTM-CTC from scratch       -> checkpoints/bilstm_ctc.pt
#   GPU 1: Transformer, continued        -> checkpoints/tr_more.pt
# (<name>_last.pt files hold the optimizer state for --resume; they are not needed for prediction.)
# Usage (from the repo root): PROCESSED_DIR=/path/to/processed bash kaggle/train_final.sh 4.5
# short trial first:          PROCESSED_DIR=... EVAL_EVERY=500 DEV_ROWS=300 bash kaggle/train_final.sh 0.2
set -euo pipefail
HOURS=${1:-4.5}
EVAL_EVERY=${EVAL_EVERY:-8000}
DEV_ROWS=${DEV_ROWS:-2000}
export CKPT_DIR=${CKPT_DIR:-/kaggle/working/checkpoints}
export RESULTS_DIR=${RESULTS_DIR:-/kaggle/working/results}
mkdir -p "$CKPT_DIR" "$RESULTS_DIR"
: "${PROCESSED_DIR:?set PROCESSED_DIR to the folder with train_segments.csv / dev_segments.csv / vocab.json}"
NGPU=$(nvidia-smi -L 2>/dev/null | grep -c GPU || true)
COMMON="--batch_size 256 --epochs 20 --loss_trunc 0.1 --eval_every $EVAL_EVERY --dev_eval_rows $DEV_ROWS --max_hours $HOURS --amp"

CUDA_VISIBLE_DEVICES=0 python scripts/03_train.py --name bilstm_ctc --model bilstm_ctc --features charword \
  --hid 512 --layers 4 --up 2 --dropout 0.2 --lr 1e-3 --warmup 2000 --loss_trunc_after 4000 $COMMON \
  > "$RESULTS_DIR/bilstm_ctc.log" 2>&1 &
P0=$!
P1=""
if [ "$NGPU" -ge 2 ]; then
  CUDA_VISIBLE_DEVICES=1 python scripts/03_train.py --name tr_more --init_ckpt checkpoints/transformer_full.pt \
    --lr 3e-4 --warmup 1000 --label_smoothing 0.1 $COMMON > "$RESULTS_DIR/tr_more.log" 2>&1 &
  P1=$!
else
  echo "only $NGPU GPU: training bilstm_ctc only"
fi
( while true; do sleep 300; echo "=== $(date) ==="; tail -n 2 "$RESULTS_DIR/bilstm_ctc.log"
    [ -z "$P1" ] || tail -n 2 "$RESULTS_DIR/tr_more.log"; done ) &
MON=$!
wait $P0 || echo "bilstm_ctc FAILED (see bilstm_ctc.log)"
[ -z "$P1" ] || wait $P1 || echo "tr_more FAILED (see tr_more.log)"
kill $MON 2>/dev/null || true
tail -n 4 "$RESULTS_DIR/bilstm_ctc.log"
[ -z "$P1" ] || tail -n 4 "$RESULTS_DIR/tr_more.log"
