#!/usr/bin/env bash
# Kaggle (GPU T4 x2): train the non-autoregressive CTC model from scratch, two variants in parallel:
#   ctc_up2 (GPU 0): 2 output slots per Franco character
#   ctc_up3 (GPU 1): 3 output slots per Franco character
# then evaluate both on the 300 dev docs + dev segments and, with TEST set, predict the test file.
# Usage (from the repo root):
#   PROCESSED_DIR=/kaggle/input/<prep>/processed TEST=/kaggle/input/<data>/test.csv bash kaggle/train_ctc.sh 5.5
set -euo pipefail
HOURS=${1:-5.5}
EVAL_EVERY=${EVAL_EVERY:-8000}
DEV_ROWS=${DEV_ROWS:-2000}
TEST=${TEST:-}
export CKPT_DIR=${CKPT_DIR:-/kaggle/working/checkpoints}
export RESULTS_DIR=${RESULTS_DIR:-/kaggle/working/results}
mkdir -p "$CKPT_DIR" "$RESULTS_DIR"
: "${PROCESSED_DIR:?set PROCESSED_DIR to the folder with train_segments.csv / dev_segments.csv / dev_docs.csv}"

NGPU=$(nvidia-smi -L 2>/dev/null | grep -c GPU || true)
RUNS="0 1"; [ "$NGPU" -lt 2 ] && RUNS="0" && echo "only $NGPU GPU: running ctc_up2 only"
NAMES=""
for i in $RUNS; do
  UP=$((i + 2)); NAME=ctc_up$UP; NAMES="$NAMES $NAME"
  CUDA_VISIBLE_DEVICES=$i python scripts/03_train.py --name $NAME --model ctc --features charword \
    --d_model 256 --heads 4 --enc_layers 6 --up_layers 4 --up $UP --ff 1024 --dropout 0.1 \
    --batch_size 256 --lr 7e-4 --warmup 4000 --epochs 20 --loss_trunc 0.1 --loss_trunc_after 4000 \
    --eval_every "$EVAL_EVERY" --dev_eval_rows "$DEV_ROWS" --max_hours "$HOURS" --amp \
    > "$RESULTS_DIR/$NAME.log" 2>&1 &
done

( while true; do
    sleep 600
    echo "=== $(date) ==="; for n in $NAMES; do tail -n 2 "$RESULTS_DIR/$n.log"; done
  done ) &
MON=$!
wait || true
kill $MON 2>/dev/null || true

i=0
for n in $NAMES; do
  ( CUDA_VISIBLE_DEVICES=$i python scripts/04_evaluate.py --ckpt "$CKPT_DIR/$n.pt" --batch_size 256 \
      > "$RESULTS_DIR/${n}_eval.log" 2>&1
    [ -n "$TEST" ] && CUDA_VISIBLE_DEVICES=$i python scripts/06_predict.py --input "$TEST" --ckpt "$CKPT_DIR/$n.pt" \
      --beam 1 --batch_size 256 --output "/kaggle/working/sub_$n.csv" ) &
  i=$((i + 1))
done
wait || true
rm -f "$CKPT_DIR"/*_last.pt     # optimizer copies; not needed, keeps the output small
for n in $NAMES; do tail -n 3 "$RESULTS_DIR/$n.log"; tail -n 12 "$RESULTS_DIR/${n}_eval.log"; done
