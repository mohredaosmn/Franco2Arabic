# Franco -> Egyptian Arabic: Final Project Report

## 1. Project idea and pipeline
The system converts Egyptian Arabizi (Latin letters and numerals) into Egyptian Arabic script while preserving
the dialect, rather than translating into Modern Standard Arabic. The pipeline is data audit, normalization,
leakage-free development split, document segmentation, feature extraction, sequence-to-sequence training,
development evaluation, model selection, and prediction/demo.

## 2. Data preprocessing and normalization
The supplied `dataset.csv` contains 542,947 rows with `ID`, `Franco`, and `Egyptian`. The audit found 11 empty
Franco cells and one empty Egyptian cell; 542,935 rows remained after empty-row removal. There were 14 duplicate
normalized pairs, 25 duplicate normalized Franco strings, and two normalized Franco strings with multiple targets.
The deterministic 2% split produced 10,918 development documents and 532,003 deduplicated training documents,
with zero normalized Franco overlap between train and development.

Franco text is NFKC-normalized, lower-cased, and whitespace-collapsed. Numerals, punctuation, and repeated
letters are retained because they can encode pronunciation or emphasis. Egyptian targets receive NFKC and
whitespace normalization only; diacritics and tatweel are retained. The audit found digits in 99.1% of Franco
rows, uppercase letters in 76.1%, and three-or-more repeated letters in 33.7%. The target contains diacritics
in 83.3% of rows and tatweel in 13.7%.

The prepared training data is capped: 25,000 of the 532,003 training documents were segmented, producing
736,016 candidate segments and 500,000 retained training segments. The development artifacts contain 10,918
documents and up to 5,000 aligned segments. Thus, the final model uses all prepared segments, not all raw
training documents.

## 3. Feature representations
Four representations were compared: one-hot characters, learned character embeddings, character embeddings
plus hashed bi-/tri-grams, and character plus containing-word embeddings. Character and n-gram features suit
unseen spellings and Arabizi letter groups; the word feature adds information for frequent words. All models
remain character-level sequence-to-sequence systems.

## 4. Models and training
The two architectures were a BiLSTM encoder-decoder with attention and a pre-norm Transformer encoder-decoder.
All seven documented model/feature combinations were screened on the same random 50,000-segment training sample
for two epochs. The selected LSTM + n-gram model was then trained for eight epochs on all 500,000 prepared
segments. Training used Apple MPS, batch size 16, AdamW, label smoothing 0.05, gradient clipping, and a
warm-up/cosine learning-rate schedule. The best development-subset checkpoint was epoch 7.

## 5. Development-set comparison
The screening and final results below use the same 300-document development sample and 5,000 aligned
development segments. This is development data, not the hidden test. Lower CER/WER is better.

| experiment | training data | document CER | document WER | document exact match | segment CER |
|---|---:|---:|---:|---:|---:|
| LSTM one-hot (screen) | 50k segments, 2 epochs | 0.2507 | 0.4817 | 0.0000 | 0.2304 |
| LSTM embedding (screen) | 50k segments, 2 epochs | 0.2029 | 0.3889 | 0.0000 | 0.1930 |
| LSTM n-gram (screen) | 50k segments, 2 epochs | 0.2003 | 0.3887 | 0.0000 | 0.1889 |
| LSTM char+word (screen) | 50k segments, 2 epochs | 0.2072 | 0.3923 | 0.0000 | 0.1908 |
| LSTM embedding (earlier baseline) | 50k segments, 1 epoch | 0.2415 | 0.4693 | 0.0000 | 0.2199 |
| Transformer embedding (screen) | 50k segments, 2 epochs | 0.8240 | 1.2769 | 0.0000 | 0.8488 |
| Transformer n-gram (screen) | 50k segments, 2 epochs | 0.9855 | 1.3589 | 0.0000 | 1.0576 |
| Transformer char+word (screen) | 50k segments, 2 epochs | 0.9530 | 1.3833 | 0.0000 | 0.9984 |
| **LSTM n-gram (full training)** | **500k segments, 8 epochs** | **0.1467** | **0.2493** | **0.0000** | **0.1414** |

Selection used the lowest document-level development CER. The final model is `m2_final_lstm_ngram`.
Its segment exact-match rate was 0.2860; the document exact-match rate was 0.0000 on the sampled long documents.
The earlier embedding baseline is not part of the comparable seven-configuration screen; a five-document
smoke-test score was excluded from the comparison.
The Transformer screening used only two epochs, so its screening scores should not be interpreted as a
fully-trained architecture comparison.

## 6. Error analysis and limitations
On the 5,000 development segments, CER was 0.1395 for inputs containing digits and 0.1687 for inputs without
digits. CER was 0.0788 for words present in the word vocabulary and 0.1438 when an input contained an
out-of-vocabulary word. The most frequent character confusions included `ا` -> `أ`, `ا` -> `ي`, `ا` -> `إ`,
and `ا` -> `ة`.

The error analysis found a concrete source/target segment misalignment: one source sentence was paired with a
bibliography citation even though its corresponding translation appeared elsewhere in the same document.
This is an unresolved defect in the current sentence-alignment output; the affected prepared development
reference and model scores have not been regenerated with a corrected aligner. Some long outputs also repeat
phrases. Other limitations include greedy decoding, chunking long inputs without cross-chunk context, no
spelling-variant lexicon, and ambiguity in Arabizi vowels and hamza forms.

## 7. Hidden-test result
Not available. The instructor has not supplied the hidden test file or its labels. No official hidden-test
CER, WER, or exact-match score is claimed.

## 8. How to run
Install dependencies using `requirements.txt`. Run `python app.py --cli "ana 3ayza aroo7 el gam3a"` for the CLI
demo, or `python app.py` for the Gradio interface. When the hidden test is supplied, run:
`python scripts/06_predict.py --input path/to/test.csv --output submission.csv`.

## 9. Team workload
The assignment requires four team members. Names and contributions were not supplied, so they must be completed
by the team; they are not inferred here.

| member | name | contribution |
|---|---|---|
| 1 | Not provided | Pending team input |
| 2 | Not provided | Pending team input |
| 3 | Not provided | Pending team input |
| 4 | Not provided | Pending team input |
