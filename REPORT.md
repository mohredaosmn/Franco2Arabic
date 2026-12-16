# Franco -> Egyptian Arabic: Final Project Report

**Team:** Mohamed Reda, Hana Ahmed, Youssef Kamel, Sohayla Maysara

## 1. Summary
The system converts Egyptian Arabizi (Latin letters and numerals) into Egyptian Arabic script. It keeps the dialect
and does not translate into Modern Standard Arabic (MSA). Only the provided `dataset.csv` was used: no external data
and no pretrained models or embeddings.

The final system combines three character-level models trained by the team:

1. a BiLSTM encoder-decoder with attention, which proposes up to eight candidates per text piece;
2. a Transformer encoder-decoder, which scores the candidates;
3. a BiLSTM-CTC model, which adds its own candidate and also scores all of them.

| system | development CER (150 documents) | hidden-test CER (Kaggle) |
|---|---:|---:|
| LSTM + Transformer | 0.0383 | 0.0253 |
| **LSTM + Transformer + BiLSTM-CTC (final)** | **0.0377** | **0.02471** |

**Pipeline:** audit -> normalization -> train/development split -> alignment into short segments -> features ->
training -> comparison on development data -> ensemble -> output formatting -> submission or demo.

## 2. Data preprocessing and normalization
**Audit.** The file has 542,947 rows. Eleven Franco cells and one Egyptian cell are empty, which leaves 542,935 rows.
Digits appear in 99.1% of Franco rows, uppercase letters in 76.1%, and letters repeated three or more times in 19.1%.
Diacritics appear in 83.3% of Egyptian rows and tatweel in 13.7%.

**Normalization.**

| step | reason |
|---|---|
| Unicode NFKC, lower-case and single spaces (Franco) | `Ana` and `ana` are the same word |
| Keep digits 2, 3, 5, 7 | They are letters in Arabizi: 3 stands for ع and 7 stands for ح |
| Unify apostrophe shapes (`7’` -> `7'`) | The apostrophe is part of a letter: 7' = خ |
| Keep repeated letters and punctuation | They can carry emphasis or pronunciation |
| Keep alef/ya/ta marbuta forms, diacritics and tatweel (Arabic) | The hidden labels keep them, so changing them would add errors |

**Test format.** Arabic targets and model output use Arabic-Indic digits (٢٠٢٦) and Arabic punctuation (، ؟ ؛ ٪).
Latin words, URLs and emoji are removed. This follows the course FAQ and TA notes.

**Development split.** A hash of the normalized Franco text sends 2% of the data to development. Identical inputs
always fall on the same side. In the first preparation this gave 10,918 development and 532,003 training documents,
with no shared inputs.

**Segmentation.** Documents are long, so each pair is split into sentences and clauses, and the two sides are aligned
by order and length. Pairs with unlikely length ratios are dropped. At prediction time, text is split into pieces of
at most 160 characters, converted, and joined again.

| round | training documents used | training segments |
|---|---:|---:|
| First (feature and model comparison) | 80,000 | 1,000,000 |
| Last (Transformer continuation and BiLSTM-CTC) | 270,000 | 6,917,467 |

## 3. Feature representations

| feature | idea |
|---|---|
| One-hot characters | Each character is a separate symbol with no learned similarity |
| Character embedding | Each character gets a trainable vector |
| Character n-grams | Adds vectors for groups of two and three letters, such as `sh` and `kh` |
| Character + word | Adds a vector for the word that contains the character |

Characters suit this task better than whole words alone, because Arabizi has no fixed spelling and new spellings appear
all the time. Adding the containing word gave the lowest CER in our comparison, since it helps with frequent words.

## 4. Models and training

| model | structure | parameters | role in the final system |
|---|---|---:|---|
| BiLSTM encoder-decoder + attention | 2 layers, hidden size 256, character + word features | 7.1M | Proposes and scores candidates |
| Transformer encoder-decoder | 6 encoder and 3 decoder layers, size 256, character embedding | 8.4M | Scores candidates |
| BiLSTM-CTC | 4 layers, hidden size 512, character + word features | 31.1M | Adds one candidate and scores all |

- **Why CTC?** The first two models write one character at a time and depend on what they already wrote. CTC predicts
  all positions together, so it makes different mistakes, which is useful in an ensemble.
- **Training:** AdamW, learning-rate warm-up with cosine decay, gradient clipping and dropout. The first round ran on
  Apple MPS; later rounds ran on Kaggle T4 GPUs. Label smoothing was used for the two encoder-decoder models.
- **Noisy pairs:** the 10% of examples with the highest loss in a batch are ignored, because some references are MSA or
  are misaligned.
- **LSTM:** trained for eight epochs on one million segments, continued on Kaggle, then continued again as two runs
  with different seeds. The weights of those two runs were averaged.
- **Checkpoint choice:** training checkpoints were chosen by CER on development segments.

## 5. Experiments on development data
Each table uses different data, so compare numbers **within a table only**. Lower CER and WER are better.

### 5.1 Features and models: quick comparison
Trained on the same 50,000 segments for two epochs; scored on 300 development documents.

| model and feature | document CER | document WER | exact match | segment CER |
|---|---:|---:|---:|---:|
| LSTM, one-hot | 0.6805 | 0.9345 | 0.0000 | 0.6943 |
| LSTM, character embedding | 0.1987 | 0.3924 | 0.0000 | 0.1394 |
| LSTM, n-grams | 0.1993 | 0.3895 | 0.0000 | 0.1373 |
| **LSTM, character + word** | **0.1956** | **0.3859** | 0.0000 | **0.1357** |
| Transformer, character embedding | 0.7584 | 1.1887 | 0.0000 | 0.7868 |
| Transformer, character + word | 0.8694 | 1.2719 | 0.0000 | 0.9123 |
| Transformer, n-grams | 0.9473 | 1.3073 | 0.0000 | 1.0185 |

These Transformer numbers are not a fair final comparison: training was short, and a scaling problem in its
embeddings was fixed later.

### 5.2 Longer training
Scored on 300 development documents. The first row used the original scoring; later rows use the test format.

| model | document CER | segment CER |
|---|---:|---:|
| LSTM, 1M segments, 8 epochs | 0.1426 | 0.0859 |
| Transformer, full Kaggle run | 0.139 | 0.070 |
| LSTM, full Kaggle run, greedy | 0.1026 | - |
| LSTM, full Kaggle run, beam 8 | 0.1004 | - |
| LSTM, average of two continued runs | 0.1028 | 0.0652 |

The first LSTM had a segment WER of 0.1868 and a segment exact match of 0.3316.

### 5.3 Final systems
Scored on 150 development documents that resemble the hidden test: no Arabic in the input, no Latin letters in the
reference, and the same number of lines on both sides.

| system | CER | WER | exact match |
|---|---:|---:|---:|
| BiLSTM-CTC alone | 0.0416 | 0.1233 | 0.0000 |
| LSTM candidates, chosen by the continued Transformer | 0.0401 | 0.1083 | 0.0000 |
| LSTM candidates, chosen by the LSTM | 0.0388 | 0.1031 | 0.0000 |
| LSTM + Transformer (0.8 / 0.2) | 0.0383 | 0.1023 | 0.0000 |
| **LSTM + Transformer + BiLSTM-CTC (0.8 / 0.1 / 0.1)** | **0.0377** | **0.1017** | 0.0000 |

Exact match is zero because these documents average about 1,700 characters, and one wrong character is enough to fail.

## 6. Final model selection
For each piece, every candidate receives a weighted sum of the three models' log-probabilities, adjusted for length.
The highest score wins. The weights are 0.8 for the LSTM, 0.1 for the Transformer and 0.1 for the BiLSTM-CTC.

This system was selected because it had the lowest development CER. Compared with the two-model system it was better on
57 documents, worse on 37 and equal on 56. The gain is small, about 1.4% relative. Choosing the weights by five-fold
cross-validation gave a CER of 0.0378, still below the two-model system, and nearby weights gave similar results.

## 7. Error analysis and limitations
In the final system's output on the 150 documents, the most common single-character errors were:

| error | count |
|---|---:|
| Missing `ا` | 731 |
| Extra `ا` | 440 |
| Missing space | 403 |
| Missing `ي` | 299 |
| Missing `ل` | 269 |

There were 9,557 character edits in total. Vowels are the main difficulty, because Arabizi does not show whether a vowel
is long (written in Arabic) or short (usually not written).

In the first-round LSTM, CER was 0.0388 when all words were in the word vocabulary and 0.0880 when a word was unknown.

Limitations:

- Some references are written in MSA or do not match the input, so part of the error cannot be removed.
- Pieces are converted separately, so a piece does not see the text around it.
- The final development set has only 150 documents, and it was also used to choose the ensemble weights.
- Apostrophe unification was added after the first split and moved a few documents between the sides. In a check of 158
  test-like development documents, one may have been seen in earlier training.

## 8. Hidden-test result
The final three-model submission (`Solution.csv`) scored **CER 0.02471** on Kaggle. The earlier
LSTM + Transformer submission scored 0.0253, so the third model reduced the error by about 2.3%. The development set
predicted the same direction (about 1.4%).

We read the seven test documents that changed most between the two submissions. In five of them, the two-model output
repeated the same words many times, and the three-model output removed that repetition.

Hidden-test WER and exact match are not available to us.

## 9. How to run
```bash
pip install -r requirements.txt

# Demo: web page, or one sentence in the terminal
python app.py
python app.py --cli "ana 3ayza aroo7 el gam3a"
```
The demo uses the LSTM alone with beam search, so it answers quickly. The example above prints `أنا عايزة أروح الجامعة`.

To create the final submission:
```bash
# 1. LSTM candidates (saved in the cache folder), and a three-model run with automatic weights
python scripts/10_ensemble3.py --ctc checkpoints/v1/bilstm_ctc.pt --tr checkpoints/v1/tr_more.pt \
  --dev data/testlike_dev.csv --test data/test.csv --output submission_check.csv --cache data/processed/nbest
# 2. Score the candidates with the three final models
python scripts/11_ensemble_multi.py --input data/test.csv \
  --nbest data/processed/nbest/ens3_lstm_more_avg_test_b8.pkl --out data/processed/nbest/test \
  --model ctc1=checkpoints/v1/bilstm_ctc.pt --model tr1=checkpoints/v1/tr_more.pt \
  --model lstm=checkpoints/lstm_more_avg.pt
# 3. Choose the best candidates with the final weights
python scripts/12_pick_weights.py --csv data/test.csv --scores data/processed/nbest/test \
  --names lstm,tr1,ctc1 --weights lstm=.8,tr1=.1,ctc1=.1 --output Solution.csv
```
Final model files: `checkpoints/lstm_more_avg.pt`, `checkpoints/v1/tr_more.pt` and `checkpoints/v1/bilstm_ctc.pt`.

## 10. Team workload

| member | area | report sections |
|---|---|---|
| Mohamed Reda | Data audit, preprocessing, normalization, segmentation and development split | 2 |
| Hana Ahmed | Feature representations, training script and the first comparison | 3, 5.1 |
| Youssef Kamel | Model architectures, Kaggle training and ensemble | 4, 5.2, 6 |
| Sohayla Maysara | Evaluation, error analysis, output format, prediction and demo | 5.3, 7, 8, 9 |

Every code file belongs to one member:

| member | file | purpose |
|---|---|---|
| Mohamed Reda | `franco2egy/config.py` | Paths and fixed settings |
| | `franco2egy/data.py` | Reading, normalization and development split |
| | `franco2egy/segment.py` | Splitting documents and aligning sentences |
| | `scripts/00_peek_rows.py`, `scripts/01_audit_data.py`, `scripts/07_eda.py` | Looking at the data and counting its problems |
| | `scripts/02_prepare_data.py` | Builds the training and development files |
| | `tests/test_segment.py` | Tests for the alignment |
| Hana Ahmed | `franco2egy/vocab.py` | Turns characters and words into numbers |
| | `franco2egy/torch_data.py` | Builds training batches |
| | `scripts/03_train.py` | Trains one model with one feature type |
| | `scripts/05_compare_and_select.py`, `run_all.sh` | Runs the seven experiments and compares them |
| Youssef Kamel | `franco2egy/models.py` | The three model architectures |
| | `kaggle/` | Training runs on Kaggle GPUs |
| | `scripts/08_average_checkpoints.py` | Averages the weights of two runs |
| | `franco2egy/rescore.py` | Candidate generation and scoring |
| | `scripts/09_rescore.py` | Two-model ensemble (the 0.0253 submission) |
| | `scripts/10_ensemble3.py` | Creates and saves the LSTM candidates; first three-model version |
| | `scripts/11_ensemble_multi.py` | Scores every candidate with every model |
| | `scripts/12_pick_weights.py` | Compares weights on development data and writes the final submission |
| Sohayla Maysara | `franco2egy/metrics.py`, `scripts/04_evaluate.py` | CER, WER, exact match and error analysis |
| | `franco2egy/postprocess.py` | Converts output to the test format |
| | `franco2egy/infer.py`, `scripts/06_predict.py` | Prediction with a single model |
| | `app.py` | Demo |
