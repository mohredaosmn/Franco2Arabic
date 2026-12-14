#!/usr/bin/env bash
# Kaggle (GPU T4 x2): continue training the final LSTM (checkpoints/lstm_full.pt) on data prepared from
# ALL training documents, two runs in parallel that differ only in seed (batch order), then evaluate
# run A, run B and their weight average on the same 300 dev documents as before.
# Usage (from the repo root):
#   PROCESSED_DIR=/kaggle/tmp/processed bash kaggle/train_more.sh 5.5
set -euo pipefail
HOURS=${1:-5.5}
EVAL_EVERY=${EVAL_EVERY:-8000}
DEV_ROWS=${DEV_ROWS:-2000}
INIT=${INIT:-checkpoints/lstm_full.pt}
export CKPT_DIR=${CKPT_DIR:-/kaggle/working/checkpoints}
export RESULTS_DIR=${RESULTS_DIR:-/kaggle/working/results}
mkdir -p "$CKPT_DIR" "$RESULTS_DIR"
: "${PROCESSED_DIR:?set PROCESSED_DIR to the folder with train_segments.csv / dev_segments.csv / dev_docs.csv}"

NGPU=$(nvidia-smi -L 2>/dev/null | grep -c GPU || true)
RUNS="0 1"; [ "$NGPU" -lt 2 ] && RUNS="0" && echo "only $NGPU GPU: running run A only"
P1=""
for i in $RUNS; do
  NAME=$([ $i = 0 ] && echo lstm_more_a || echo lstm_more_b)
  SEED=$([ $i = 0 ] && echo 42 || echo 7)
  CUDA_VISIBLE_DEVICES=$i python scripts/03_train.py --name $NAME --init_ckpt "$INIT" --seed $SEED \
    --batch_size 256 --lr 3e-4 --warmup 1000 --epochs 20 --loss_trunc 0.1 \
    --eval_every "$EVAL_EVERY" --dev_eval_rows "$DEV_ROWS" --max_hours "$HOURS" --amp \
    > "$RESULTS_DIR/$NAME.log" 2>&1 &
  eval "P$i=\$!"
done

( while true; do
    sleep 600
    echo "=== $(date) ==="; tail -n 2 "$RESULTS_DIR/lstm_more_a.log"; tail -n 2 "$RESULTS_DIR/lstm_more_b.log"
  done ) &
MON=$!
wait $P0 || echo "run A FAILED (see lstm_more_a.log)"
[ -n "$P1" ] && { wait $P1 || echo "run B FAILED (see lstm_more_b.log)"; }
kill $MON 2>/dev/null || true

[ -f "$CKPT_DIR/lstm_more_b.pt" ] && python scripts/08_average_checkpoints.py --out "$CKPT_DIR/lstm_more_avg.pt" \
  "$CKPT_DIR/lstm_more_a.pt" "$CKPT_DIR/lstm_more_b.pt" || echo "averaging FAILED"
CUDA_VISIBLE_DEVICES=0 python scripts/04_evaluate.py --ckpt "$CKPT_DIR/lstm_more_a.pt" --batch_size 256 \
  > "$RESULTS_DIR/lstm_more_a_eval.log" 2>&1 &
[ -f "$CKPT_DIR/lstm_more_b.pt" ] && CUDA_VISIBLE_DEVICES=$((NGPU > 1 ? 1 : 0)) python scripts/04_evaluate.py --ckpt "$CKPT_DIR/lstm_more_b.pt" --batch_size 256 \
  > "$RESULTS_DIR/lstm_more_b_eval.log" 2>&1 &
wait
[ -f "$CKPT_DIR/lstm_more_avg.pt" ] && CUDA_VISIBLE_DEVICES=0 python scripts/04_evaluate.py --ckpt "$CKPT_DIR/lstm_more_avg.pt" --batch_size 256 \
  > "$RESULTS_DIR/lstm_more_avg_eval.log" 2>&1 || true
rm -f "$CKPT_DIR"/*_last.pt     # optimizer copies; not needed, keeps the output small
tail -n 12 "$RESULTS_DIR"/lstm_more_*_eval.log
