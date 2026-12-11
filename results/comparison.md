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

Screening winner (lowest dev CER): **m2_screen_lstm_charword**
Final model retrained on one million segments: **final_1m_lstm_charword**
