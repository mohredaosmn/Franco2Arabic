#!/usr/bin/env bash
# Full pipeline. Run from the project root:  bash run_all.sh
# Env: EPOCHS (default 8), BS (default 16; safe for Apple MPS), MAXROWS (0 = all training rows)
set -euo pipefail
EPOCHS=${EPOCHS:-8}; BS=${BS:-16}; MAXROWS=${MAXROWS:-0}
python scripts/01_audit_data.py
python scripts/02_prepare_data.py
for cfg in "lstm onehot" "lstm embed" "lstm ngram" "lstm charword" "transformer embed" "transformer ngram" "transformer charword"; do
  set -- $cfg
  python scripts/03_train.py --name "$1_$2" --model "$1" --features "$2" --epochs "$EPOCHS" \
         --batch_size "$BS" --max_train_rows "$MAXROWS" --amp
  python scripts/04_evaluate.py --ckpt "checkpoints/$1_$2.pt"
done
python scripts/05_compare_and_select.py
echo "Done. See results/comparison.md ; best model -> checkpoints/best_model.pt"
