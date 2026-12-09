# Development-set comparison (own split of dataset.csv; NOT the hidden test)

Headline columns are DOCUMENT level (whole dev documents, as the hidden test will be). Selection = lowest document-level CER.

| experiment | model | features | CER | CER (no diacritics) | WER | exact match | segment CER | dev docs |
|---|---|---|---|---|---|---|---|---|
| m2_final_lstm_ngram | lstm | ngram | 0.1467 | 0.1454 | 0.2493 | 0.0000 | 0.1414 | 300 |
| m2_screen_lstm_ngram | lstm | ngram | 0.2003 | 0.1991 | 0.3887 | 0.0000 | 0.1889 | 300 |
| m2_screen_lstm_embed | lstm | embed | 0.2029 | 0.2018 | 0.3889 | 0.0000 | 0.1930 | 300 |
| m2_screen_lstm_charword | lstm | charword | 0.2072 | 0.2060 | 0.3923 | 0.0000 | 0.1908 | 300 |
| m2_lstm_embed (1-epoch baseline) | lstm | embed | 0.2415 | 0.2403 | 0.4693 | 0.0000 | 0.2199 | 300 |
| m2_screen_lstm_onehot | lstm | onehot | 0.2507 | 0.2496 | 0.4817 | 0.0000 | 0.2304 | 300 |
| m2_screen_transformer_embed | transformer | embed | 0.8240 | 0.8249 | 1.2769 | 0.0000 | 0.8488 | 300 |
| m2_screen_transformer_charword | transformer | charword | 0.9530 | 0.9544 | 1.3833 | 0.0000 | 0.9984 | 300 |
| m2_screen_transformer_ngram | transformer | ngram | 0.9855 | 0.9870 | 1.3589 | 0.0000 | 1.0576 | 300 |

Selected (lowest dev CER): **m2_final_lstm_ngram**

The `m2_lstm_embed` row is an earlier one-epoch run, not part of the comparable seven-configuration,
two-epoch screening. The removed `try` result used only five documents and is not included in model selection.
