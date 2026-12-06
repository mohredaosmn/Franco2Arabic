# Franco -> Egyptian Arabic: Final Project Report (DRAFT TEMPLATE)
Fill every `<<...>>` from files in `results/`. Do not enter numbers that were not measured.

## 1. Project idea and pipeline
Egyptian Arabizi (Latin letters + 2/3/5/7...) -> Egyptian Arabic script, dialect preserved (no MSA).
Pipeline: audit -> normalise -> leakage-free split -> feature representation -> seq2seq model -> dev evaluation ->
model selection -> hidden-test prediction + demo. See README "Design summary".

## 2. Data preprocessing and normalisation
<<paste results/data_audit.md highlights: rows, duplicates, digits, casing, elongation, length percentiles>>
Choices and justification: see README. <<state any change you made after reading the audit>>

## 3. Feature representations
onehot / embed / ngram / charword. Why relevant: character level handles unseen spellings; digits act as letters;
char n-grams capture ambiguous letter groups (e.g. "sh", "kh", "3a"); word identity helps frequent irregular words;
the BiLSTM/Transformer supplies sentence context. Result of char vs word-aware features: <<from comparison.md>>

## 4. Models and training
BiLSTM-attention and Transformer, hyper-parameters in `results/*_train_log.json` (cfg + args).
Epochs/hardware actually used: <<fill>>

## 5. Development-set comparison (own split; NOT the hidden test)
<<paste results/comparison.md>>
Selection rule: lowest dev CER. Selected: <<results/best_model.json>>

## 6. Error analysis and limitations
<<paste from results/<best>_error_analysis.md: top character confusions, digit vs non-digit, OOV words, length buckets,
example errors>>
Known limitations: greedy decoding; chunking of long inputs loses cross-chunk context; no spelling-variant lexicon;
ambiguous Arabizi (e.g. 'a' / 'e' / vowels, hamza forms) can map to several valid spellings.

## 7. Hidden-test result
Official hidden-test CER/WER/exact: <<NOT AVAILABLE until instructor releases labels>>

## 8. How to run
See README.md.

## 9. Team workload (fill in; no names were provided)
| member | name | contribution |
|---|---|---|
| 1 | <<>> | <<>> |
| 2 | <<>> | <<>> |
| 3 | <<>> | <<>> |
| 4 | <<>> | <<>> |
