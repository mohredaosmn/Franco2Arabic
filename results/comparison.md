# Development-set comparison (own split of dataset.csv; NOT the hidden test)

Headline columns are DOCUMENT level (whole dev documents, as the hidden test will be). Selection = lowest document-level CER.

| experiment | model | features | CER | CER (no diacritics) | WER | exact match | segment CER | dev docs |
|---|---|---|---|---|---|---|---|---|
| m2_screen_lstm_charword | lstm | charword | 0.1956 | 0.1944 | 0.3859 | 0.0000 | 0.1357 | 300 |
| m2_screen_lstm_embed | lstm | embed | 0.1987 | 0.1974 | 0.3924 | 0.0000 | 0.1394 | 300 |
| m2_screen_lstm_ngram | lstm | ngram | 0.1993 | 0.1980 | 0.3895 | 0.0000 | 0.1373 | 300 |
| m2_screen_lstm_onehot | lstm | onehot | 0.6805 | 0.6805 | 0.9345 | 0.0000 | 0.6943 | 300 |
| m2_screen_transformer_embed | transformer | embed | 0.7584 | 0.7590 | 1.1887 | 0.0000 | 0.7868 | 300 |
| m2_screen_transformer_charword | transformer | charword | 0.8694 | 0.8706 | 1.2719 | 0.0000 | 0.9123 | 300 |
| m2_screen_transformer_ngram | transformer | ngram | 0.9473 | 0.9487 | 1.3073 | 0.0000 | 1.0185 | 300 |
| final_1m_lstm_charword | lstm | charword | 0.1426 | 0.1413 | 0.2368 | 0.0000 | 0.0859 | 300 |

Best in this comparison before longer training: **m2_screen_lstm_charword**. The same setup trained on one million
segments is `final_1m_lstm_charword`. Neither is the final system; see below.

## Final systems

Scored on 150 test-like development documents, with references in the test format. Do not compare these numbers with
the table above, which uses other documents.

| system | CER | WER | exact match | Kaggle CER |
|---|---:|---:|---:|---:|
| BiLSTM-CTC alone | 0.0416 | 0.1233 | 0.0000 | - |
| LSTM candidates, chosen by the continued Transformer | 0.0401 | 0.1083 | 0.0000 | - |
| LSTM candidates, chosen by the LSTM | 0.0388 | 0.1031 | 0.0000 | - |
| LSTM + Transformer (0.8 / 0.2) | 0.0383 | 0.1023 | 0.0000 | 0.0253 |
| **LSTM + Transformer + BiLSTM-CTC (0.8 / 0.1 / 0.1)** | 0.0377 | 0.1017 | 0.0000 | 0.02471 |

Selected (lowest development CER): **final_ensemble = LSTM + Transformer + BiLSTM-CTC**. See `best_model.json`.
