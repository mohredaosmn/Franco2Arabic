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

The corrected preparation segmented 80,000 of the 532,003 training documents. It produced 2,374,828
candidate segments, from which 1,000,000 were retained for training. The development artifacts contain
10,918 documents and 5,000 aligned segments. The final model therefore uses the prepared one-million-segment
sample, not every raw training document.

## 3. Feature representations
Four representations were compared: one-hot characters, learned character embeddings, character embeddings
plus hashed bi-/tri-grams, and character plus containing-word embeddings. Character and n-gram features suit
unseen spellings and Arabizi letter groups; the word feature adds information for frequent words. All models
remain character-level sequence-to-sequence systems.

## 4. Models and training
The two architectures were a BiLSTM encoder-decoder with attention and a pre-norm Transformer encoder-decoder.
All seven model/feature combinations were screened on the same 50,000-segment training sample for two epochs.
The LSTM with character-plus-word features had the lowest document-level CER in that screen. That configuration
was then trained for eight epochs on 1,000,000 prepared segments drawn from 80,000 training documents.
Training used Apple MPS, batch size 16, AdamW, label smoothing 0.05, gradient clipping, and a warm-up/cosine
learning-rate schedule. The best development-subset checkpoint was epoch 8.

## 5. Development-set comparison
The screening and final results below use the same 300-document development sample and 5,000 aligned
development segments. This is development data, not the hidden test. Lower CER/WER is better.

| experiment | training data | document CER | document WER | document exact match | segment CER |
|---|---:|---:|---:|---:|---:|
| LSTM one-hot (screen) | 50k segments, 2 epochs | 0.6805 | 0.9345 | 0.0000 | 0.6943 |
| LSTM embedding (screen) | 50k segments, 2 epochs | 0.1987 | 0.3924 | 0.0000 | 0.1394 |
| LSTM n-gram (screen) | 50k segments, 2 epochs | 0.1993 | 0.3895 | 0.0000 | 0.1373 |
| LSTM char+word (screen) | 50k segments, 2 epochs | 0.1956 | 0.3859 | 0.0000 | 0.1357 |
| Transformer embedding (screen) | 50k segments, 2 epochs | 0.7584 | 1.1887 | 0.0000 | 0.7868 |
| Transformer char+word (screen) | 50k segments, 2 epochs | 0.8694 | 1.2719 | 0.0000 | 0.9123 |
| Transformer n-gram (screen) | 50k segments, 2 epochs | 0.9473 | 1.3073 | 0.0000 | 1.0185 |
| **LSTM char+word (final)** | **1m segments, 8 epochs** | **0.1426** | **0.2368** | **0.0000** | **0.0859** |

The screening winner was `m2_screen_lstm_charword`, selected by lowest document-level development CER;
the final checkpoint `final_1m_lstm_charword` was trained using that configuration. The final segment-level
WER was 0.1868 and exact match was 0.3316. Document exact match was 0.0000 on the sampled long documents.
The Transformer screening used only two epochs, so those results are an early screening comparison, not a
fully-trained architecture comparison.

## 6. Error analysis and limitations
On the 5,000 development segments, CER was 0.0833 for inputs containing digits and 0.1229 for inputs without
digits. CER was 0.0388 for segments whose words were all in the word vocabulary and 0.0880 when an input
contained an out-of-vocabulary word. Frequent character confusions included `ا` -> `أ`, `ا` -> `إ`,
`ا` -> `ة`, and `ا` -> `ي`.

The alignment heuristic was updated and the known sentence-to-citation regression case now aligns to its
corresponding translation. Error analysis still contains examples of likely source/target misalignment and
long-output repetition, so alignment noise remains a limitation and may affect measured scores. Other
limitations include greedy decoding, chunking long inputs without cross-chunk context, no spelling-variant
lexicon, and ambiguity in Arabizi vowels and hamza forms.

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
