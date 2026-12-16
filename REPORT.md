# Egyptian Arabizi (Franco) → Egyptian Arabic Script: Project Document

NLP Project, Fall 2026. Kaggle team: **هاتولي المترجم ده**.

The task is to transliterate Egyptian Arabizi (Latin letters and digits, e.g. `ana 3ayez a2ollak 7aga`) into
Egyptian Arabic script (`أنا عايز أقولك حاجة`), keeping the Egyptian dialect, without translating into Modern
Standard Arabic (MSA). The competition scores submissions by corpus-level character error rate (CER).

We used only the competition data (`train.csv`, the same file as `dataset.csv`). We used no external data and no
pretrained models or embeddings: every model and vocabulary was learned from `train.csv` alone, and
`test.csv` was used only as prediction input.

**Final result:** public leaderboard CER **⟨FINAL_LB⟩** with ⟨FINAL_MODEL⟩ (Section 6).

---

## 1. Pipeline overview

```
train.csv ──► 1. audit + EDA ──► 2. normalise + leakage-free train/dev split (2% of documents)
          ──► 3. segment documents into aligned sentence/clause pairs ──► 4. clean segments (TA notes)
          ──► 5. convert targets to the test format ──► 6. build vocabularies / feature inputs
          ──► 7. train seq2seq models (GPU) with dev-CER checkpoint selection
          ──► 8. evaluate on dev documents + dev segments (CER / WER / exact match)
          ──► 9. decode: split document → decode pieces (beam search / ensemble) → re-join → test-format post-processing
          ──► 10. submission.csv (ID, Egyptian)  +  demo (app.py)
```

| Phase | Code | What it does |
|---|---|---|
| Audit / EDA | `scripts/01_audit_data.py`, `scripts/07_eda.py` → `results/data_audit.md`, `results/eda_full.md` | Measures every kind of noise in the 543k documents (Section 2.1) |
| Split + segmentation + cleaning | `scripts/02_prepare_data.py`, `franco2egy/data.py`, `franco2egy/segment.py` | Normalisation, hashed dev split, sentence alignment, TA-note filters |
| Test format | `franco2egy/postprocess.py` | Arabic digits and punctuation, no Latin, no emoji (Section 2.5) |
| Features + models | `franco2egy/models.py`, `franco2egy/vocab.py` | 4 feature representations, 3 architectures (Sections 3–4) |
| Training | `scripts/03_train.py`, `kaggle/*.sh` | AdamW, warm-up + cosine, AMP, loss truncation, time-budgeted |
| Evaluation | `scripts/04_evaluate.py`, `franco2egy/metrics.py` | Corpus CER, WER, exact match on dev documents and segments |
| Inference | `franco2egy/infer.py`, `franco2egy/rescore.py`, `scripts/06_predict.py`, `scripts/09_rescore.py` | Piece splitting, greedy / beam / ensemble decoding |
| Demo | `app.py` | One Arabizi sentence in, Egyptian Arabic out (CLI or web UI) |

---

## 2. Data preprocessing

### 2.1 What the data looks like (full-dataset EDA)

`train.csv` has **542,947** rows (`ID, Franco, Egyptian`). Each row is a whole document: median about 2,000
characters, often several paragraphs. The test set has 5,668 documents of about 1,700 characters each, on a
single line. The EDA (`results/eda_full.md`) measured every issue raised in the TA notes and the course FAQ:

| Issue | Share of documents | How we handled it |
|---|---|---|
| Arabic letters inside the Franco | 16.6% | The test Franco has none, so these segments are removed from training (2.4) |
| Latin words in the Egyptian column (English, URLs) | 33.0% (0.77% of characters) | The test target is Arabic only, so these segments are removed; Latin is stripped from outputs |
| Emoji | 1.1% | Removed from both sides |
| Western digits in the Egyptian column | 66.6% | The test uses Arabic-Indic digits (٢٠٢٦), so targets and outputs are converted |
| Latin punctuation in the Egyptian column (`, ? ; %`) | — | Converted to `، ؟ ؛ ٪` as in the test |
| Numbers written as words in the Arabic but digits in the Franco | 0.9% | Segments removed (the model cannot learn to spell numbers out from so few examples) |
| Diacritics / tatweel | 83% / 14% | **Kept**: the test keeps them (FAQ Q3) |
| Different line layout between the two columns | 31% | Handled by sentence alignment (2.3) |
| Mostly-MSA documents (marker-word count) | about 11% | Kept, and only counted for analysis: the test may contain them too, and loss truncation (4.4) down-weights the worst pairs |
| Uppercase / letter elongation in the Franco | 76% / 19% | Lower-cased; repeats kept (they can carry meaning) |
| Egyptian/Franco length ratio | median 0.83; >1.2 in 1.1% | Very long targets (extra sentences) are rejected by the alignment |

### 2.2 Normalisation and the train/dev split

- **Franco:** NFKC, lower-cased, the different apostrophe characters unified, whitespace collapsed. Digits are
  kept because they are letters in Arabizi (2 = ء, 3 = ع, 5 = خ, 7 = ح, 8 = ق, 9 = ص). Punctuation and repeated letters are kept.
- **Egyptian:** NFKC and whitespace only. No letter normalisation (أ/إ/ا, ى/ي and ة/ه stay as written), because
  the test keeps the annotators' spelling (FAQ Q8).
- **Split:** each document goes to dev when a seeded hash of its normalised Franco falls in the lowest 2%. All
  copies of the same input therefore land on the same side, so there is no leakage. Exact duplicate pairs are
  removed from train only. This gives **≈10.9k dev documents** and **532k training documents**, with zero
  overlap in normalised Franco.

### 2.3 Segmentation (documents → aligned short pairs)

Documents are too long (≈2,000 characters) to train a character seq2seq model on directly. Both columns keep the
same punctuation, so `franco2egy/segment.py`:

1. splits both sides into sentences (`. ! ? ؟ …` and newlines);
2. aligns the sentences with a length-based dynamic program in the style of Gale & Church (1993), using
   1-1, 1-0, 0-1, 2-1, 1-2 and 2-2 beads with priors. When the number of sentences differs, it keeps a
   same-position prefix only if at least 90% of its pairs pass the length-ratio check;
3. re-splits pairs that are still too long at clause punctuation (`, ، ; ؛ :`) and aligns them again;
4. rejects pairs whose Arabic/Franco length ratio is implausible (misaligned or extra sentences).

The result is **12M aligned training segments** of at most 160 Franco characters, built from all 532k training
documents. Earlier runs used a 7.7M-segment sample from 300k documents. We also built 5,000 aligned dev
segments for segment-level metrics.

### 2.4 Cleaning (TA notes), applied to segments

Whole **segments**, not whole documents, are dropped, so most of each noisy document is still used:

| Filter | Segments removed |
|---|---|
| Arabic letters in the Franco segment | 416k |
| Latin letters in the Egyptian segment | 383k |
| Number in digits in the Franco but no digit in the Egyptian (number spelled out) | 37k (≈0.6%, matching the TA's ≈1% estimate) |
| Emoji | removed in place, not dropped |

### 2.5 Test format

`franco2egy/postprocess.py` implements the FAQ rules for the Arabic column:

- digits become Arabic-Indic (`2026 → ٢٠٢٦`, `1,250,000 → ١،٢٥٠،٠٠٠`);
- `, ? ; %` become `، ؟ ؛ ٪`;
- quotes are unchanged;
- Latin tokens, URLs and emoji are removed;
- diacritics and tatweel are kept.

The rules are applied in three places:
- **to training targets**, so the model learns the format directly;
- **to model outputs**, as a deterministic guarantee;
- **to dev references**, giving `CER_test_format`, the dev metric we select on because it matches how the test is scored.

---

## 3. Feature representations

All models work on characters. The encoder input for each Franco character is one of four representations
(`franco2egy/models.py: Featurizer`):

| Name | Representation | Motivation |
|---|---|---|
| `onehot` | Fixed one-hot vector of the character (216-dim), no learned embedding | Baseline: no learned similarity between letters |
| `embed` | Trainable 128-dim character embedding | Learns that e.g. `7` and `h` behave alike |
| `ngram` | Character embedding + hashed character **bigram and trigram** embeddings (fastText style, 65,537 buckets each) | Arabizi uses letter groups for one sound (`sh`, `kh`, `gh`, `ou`) |
| `charword` | Character embedding (128) concatenated with the embedding (64) of the **word the character belongs to** (50k most frequent Franco words, rare words → `<unk>`) | Adds word identity, which decides ambiguous vowels and spellings of frequent words (e.g. `fe` → في) |

Target side: Arabic characters (232 symbols for the LSTM vocabulary) with `<sos>`, `<eos>`, `<pad>` and `<unk>`.

**Feature comparison.** All four were screened with the same model (LSTM), the same 50k training segments,
2 epochs, and the same 300 dev documents (`results/comparison.md`):

| Features (LSTM) | Doc CER | Doc WER | Segment CER |
|---|---|---|---|
| onehot | 0.6805 | 0.9345 | 0.6943 |
| embed | 0.1987 | 0.3924 | 0.1394 |
| ngram | 0.1993 | 0.3895 | 0.1373 |
| **charword** | **0.1956** | **0.3859** | **0.1357** |

One-hot input fails at this budget: with no learned embedding the small model cannot learn useful character
similarities in 2 epochs. The three learned representations are close, and `charword` is best on every metric,
so it was used for the final LSTM.

---

## 4. Models and training

### 4.1 Architectures

| | **BiLSTM + attention** (final) | **Transformer** | **CTC** (non-autoregressive) |
|---|---|---|---|
| Encoder | `charword` features → 2-layer bidirectional LSTM, 256 units per direction | `embed` features → 6-layer pre-norm Transformer encoder (d = 256, 4 heads, FFN 1024) + learned positions | `charword` features → 6-layer Transformer encoder → **upsampling** (each position → 2 or 3 slots) → 4 more encoder layers |
| Decoder | 2-layer LSTM (256), target embedding 128, encoder states (summed over directions) as initial state | 3-layer Transformer decoder, causal mask, cross-attention | None: a CTC output layer predicts one Arabic character or *blank* per slot |
| Attention | Luong "general" attention, `tanh(W[d; ctx])` | Multi-head self- and cross-attention | Self-attention only |
| Parameters | 7.07M | 8.40M | ≈11M |
| Decoding | Greedy or **beam search** (length-normalised) | Greedy | One parallel pass: argmax, collapse repeats, drop blanks |

The CTC model is a third approach we added for comparison. It is monotonic by design: it cannot skip, repeat or
invent text, and it decodes in one pass. Its weakness is that output characters are predicted independently given
the encoder, so it has no output language model for spelling choices.

### 4.2 Bug fix in the Transformer

The first Transformer scored a CER of about 0.76, which is unusable. The cause was that token embeddings were
multiplied by √d_model (≈16) while the learned position embeddings stayed around N(0,1), so position information
was drowned out. Removing the scaling (`emb_scale=False`) brought segment CER to **0.070** in the full run.

### 4.3 Training procedure

| Setting | Value |
|---|---|
| Optimiser | AdamW, weight decay 0.01, gradient clipping 1.0 |
| Schedule | Linear warm-up (1,000–4,000 steps) then cosine decay to 5% of peak. With `--max_hours` the total step count is fitted to the time budget, so the schedule finishes inside the GPU session |
| Batch | 256 segments, length-bucketed |
| Precision | fp16 mixed precision (AMP) on NVIDIA T4 GPUs (Kaggle) |
| Loss | Token cross-entropy with label smoothing (0.05 LSTM, 0.1 Transformer); CTC loss for the CTC model |
| Loss truncation | In each batch, the 10% of segments with the highest loss are ignored. These are mostly noisy pairs: MSA translations, extra sentences, misalignments |
| Peak LR | 5e-4 (LSTM, Transformer), 3e-4 when continuing, 7e-4 (CTC) |

| Run | Data | Time | Notes |
|---|---|---|---|
| Previous LSTM (`best_model_old.pt`) | 1M segments / 80k documents, old preprocessing | 8 epochs on a Mac | Team's first model |
| **`lstm_full`** (final LSTM, `best_model.pt`) | 7.7M segments / 300k documents | 10 h, T4 | Warm start from the previous LSTM; best at step 312k |
| `lstm_more_a/b` + average | 12M segments / all 532k documents | 5.5 h each, 2 seeds | Continued from `lstm_full`; weights of both runs averaged |
| `transformer_full` | 7.7M segments | 10 h, T4 | From scratch; best at step 133k |
| `tr_more_a/b` + average | 12M segments | 8 h, T4 | Continued from `transformer_full`, label smoothing 0.1 |
| `ctc_up2`, `ctc_up3` | 12M segments | ⟨CTC_HOURS⟩ h, T4 | From scratch, 2 or 3 output slots per input character |

### 4.4 Development-set selection

- **During training:** every 8,000 steps the model decodes 2,000 dev segments. The checkpoint with the lowest
  `CER_test_format` is kept as `<run>.pt`; a resumable `<run>_last.pt` is also saved.
- **Between models:** all candidates are compared on the **same 300 dev documents** (whole documents, decoded
  exactly as the test is) and **5,000 dev segments** (`scripts/04_evaluate.py`).
- **Test-like dev set:** the test differs from the raw dev documents: it has no Arabic in the Franco, no Latin in
  the target, and is one line per document. We therefore built a second dev set by applying the same filters:
  5,758 of the ≈10.9k dev documents qualify, and we sample 400 of them, flattened to one line
  (`scripts/09_rescore.py --make_dev`). It is used to tune decoding (beam size, ensemble weight) and for the
  error analysis. Its CER tracks the leaderboard much better: 0.038 vs. a public score of 0.027.

### 4.5 Inference

`franco2egy/infer.py` runs these steps:
1. Split each document into pieces of at most 160 characters at sentence and clause boundaries, keeping the
   original separators.
2. Normalise each piece like the training Franco.
3. Decode the pieces in length-sorted batches.
4. Re-join the pieces with the original separators and apply the test-format post-processing.

- **Beam search** (`LSTMSeq2Seq.beam_decode`) is batched. Finished hypotheses are ranked by
  log P / ((5 + L) / 6)^α, with α = 0.6.
- **Ensemble** (`franco2egy/rescore.py`, `scripts/09_rescore.py`) has three steps:
  1. The LSTM's beam search (beam 8) proposes up to 8 candidates per piece.
  2. The Transformer scores every candidate in one teacher-forced pass, with the same length normalisation.
  3. The winning candidate maximises λ·score_LSTM + (1 − λ)·score_Transformer, where λ is tuned on the
     test-like dev set (λ = 1 is the LSTM alone).

  This combines two architectures without slow autoregressive Transformer decoding.

---

## 5. Evaluation

**Metrics** (`franco2egy/metrics.py`):
- **CER** = total character edit distance ÷ total reference characters, over the whole set (as on Kaggle).
- **WER** = the same over words.
- **Exact match** = share of outputs identical to the reference.

Both sides are NFKC and whitespace normalised. `CER_test_format` scores against references converted to the
test format, and is the number reported below. *Doc* = 300 whole dev documents; *Seg* = 5,000 aligned dev
segments. Exact match is reported at segment level: no 2,000-character document is ever reproduced exactly,
so document exact match is 0.000 for every model.

### 5.1 Model comparison (300 dev documents + 5,000 dev segments)

| Model | Decoding | Doc CER | Doc WER | Seg CER | Seg WER | Seg exact match |
|---|---|---|---|---|---|---|
| Previous LSTM (1M segments) | greedy | 0.1426 | 0.2368 | 0.0859 | 0.1868 | 0.332 |
| **LSTM `lstm_full`** | greedy | **0.1026** | **0.1967** | 0.0666 | 0.149 | **0.417** |
| LSTM `lstm_more` average (all data) | greedy | 0.1028 | 0.1955 | **0.0652** | — | — |
| Transformer `transformer_full` | greedy | 0.1389 | 0.2620 | 0.0704 | 0.162 | 0.373 |
| Transformer `tr_more_a` | greedy | 0.1354 | 0.2513 | 0.0676 | 0.155 | 0.386 |
| Transformer `tr_more_avg` | greedy | 0.1360 | 0.2537 | 0.0675 | 0.154 | 0.389 |
| CTC `ctc_up2` | greedy | ⟨CTC2_DOC⟩ | ⟨CTC2_WER⟩ | ⟨CTC2_SEG⟩ | ⟨CTC2_SWER⟩ | ⟨CTC2_EM⟩ |
| CTC `ctc_up3` | greedy | ⟨CTC3_DOC⟩ | ⟨CTC3_WER⟩ | ⟨CTC3_SEG⟩ | ⟨CTC3_SWER⟩ | ⟨CTC3_EM⟩ |

Findings:
- **Cleaning + 7.7× more data** reduced document CER by 28% (0.143 → 0.103).
- **More data again** (12M segments) and **weight averaging** improved segment CER slightly (0.0666 → 0.0652) but
  not document CER, and on the leaderboard the averaged model was marginally worse (0.02722 vs 0.02714).
  The LSTM had saturated.
- **The Transformer is as good as the LSTM on short segments** (0.0675 vs 0.0666) but worse on documents.
  We traced the gap to dev documents that contain Arabic letters inside the Franco:

  | 100 dev documents | LSTM | Transformer |
  |---|---|---|
  | Arabic in Franco (14 docs) | 0.134 | **0.340** |
  | No Arabic in Franco (86 docs) | 0.109 | 0.114 |

  The Transformer's vocabulary was built after removing such segments, so it cannot copy Arabic through. The
  test set has no Arabic in the Franco, so this gap does not apply there. Decoding the Transformer in shorter
  pieces did not help: 0.154 / 0.157 / 0.157 with 160 / 80 / 50 characters.

### 5.2 Decoding (LSTM `lstm_full`, 300 dev documents)

| Decoding | Doc CER | Doc WER | CPU time / 300 docs |
|---|---|---|---|
| Greedy | 0.1026 | 0.1967 | 79 s |
| Beam 4, α = 0.6 | 0.1009 | 0.1936 | 260 s |
| Beam 4, α = 1.0 | 0.1009 | — | 276 s |
| **Beam 8, α = 0.6** | **0.1004** | **0.1933** | 510 s |

### 5.3 Ensemble (test-like dev set, 400 documents)

λ = 1.0 is the LSTM with beam 8 alone; λ = 0 lets the Transformer choose among the LSTM's candidates.

⟨ENSEMBLE_TABLE⟩

### 5.4 Leaderboard (public, corpus CER on test.csv)

| Submission | Public CER |
|---|---|
| LSTM `lstm_full`, greedy | 0.02714 |
| LSTM `lstm_more` average, greedy | 0.02722 |
| **LSTM `lstm_full`, beam 8** | **0.02589** |
| LSTM beam 8 + Transformer rescoring (ensemble) | ⟨ENS_LB⟩ |
| CTC | ⟨CTC_LB⟩ |

The test scores are much lower than the dev scores because the test is cleaner: one line, no Arabic in the
Franco, and no English in the reference. On the test-like dev set the LSTM scores 0.038 (greedy).

### 5.5 Error analysis (LSTM, test-like dev set, 400 documents)

Overall: CER 0.0380, WER 0.1162. The most frequent edits:

| Type | Reference → prediction | Count |
|---|---|---|
| Hamza on alef | ا → إ | 361 |
| Hamza on alef | ا → أ | 279 |
| Final ya | ى → ي | 159 |
| Word | فيه → في | 105 |
| Word | ان → إن | 59 |
| Word | فى → في | 46 |
| Word | علشان → عشان | 41 |
| Tanween position | جداً vs جدًا | frequent |

Most errors are **spelling conventions on which the annotators themselves disagree**. The same Franco (`en`,
`fe`, `3lshan`) appears with both spellings in the training targets, so no model can be right every time. We
tested deterministic post-rules on these patterns and **all of them made CER worse**:

| Rule | Effect on CER |
|---|---|
| tanween اً → ًا | +0.0020 |
| drop tanween | +0.0008 |
| initial إ → ا | +0.0041 |
| initial أ/إ → ا | +0.0120 |

The model already outputs the majority spelling, so we kept the raw model output. The remaining errors are
vowels the Franco leaves unwritten, rare words (out-of-vocabulary words have about twice the CER of in-vocabulary
ones), and names and foreign words.

---

## 6. Final model selection

**Final submission: ⟨FINAL_MODEL⟩, public CER ⟨FINAL_LB⟩.**

Reasons:
1. **Lowest development CER.** The LSTM `lstm_full` had the lowest document CER of all single models
   (0.1026) and the best segment exact match.
2. **Beam search helps consistently.** Beam 8 improved dev CER (0.1026 → 0.1004) and the public score
   (0.02714 → 0.02589). Beam 8 was preferred over beam 4 because it was better on dev and still fast enough for
   5,668 documents on a GPU.
3. ⟨ENSEMBLE_REASON⟩
4. **Rejected alternatives:**
   - the weight-averaged and longer-trained LSTM: no document-level gain, slightly worse on the leaderboard;
   - the Transformer alone: worse on documents, and only greedy decoding is practical;
   - CTC: ⟨CTC_REASON⟩;
   - letter-normalisation post-rules: made CER worse (5.5).
5. **Checkpoint choice:** within each run, the checkpoint with the lowest dev-subset `CER_test_format` was used.

---

## 7. Limitations and future work

- **Annotator inconsistency** (hamza, ى/ي, tanween) puts a floor under CER that model size cannot remove.
- **Pieces are decoded independently.** Context across sentence boundaries is not used.
- **A character n-gram language model trained on the Egyptian side of `train.csv`** could be fused into beam search
  or CTC decoding. External text is forbidden, and the seq2seq decoders already learn from the same text, so the
  expected gain is small.
- **Monotonic hard-attention transducers** (edit actions over the input) are strong for transliteration and avoid
  attention drift. They are worth trying with more time.

---

## 8. Deliverables and how to run

| Deliverable | Location |
|---|---|
| Solution file | `Solution.csv` (the final Kaggle submission) |
| Code | `franco2egy/`, `scripts/`, `kaggle/`, `app.py`, `requirements.txt`, `README.md` |
| Final models | ⟨MODELS_LINK⟩: `best_model.pt` (LSTM), `tr_more_a.pt` (Transformer), `ctc_up2.pt` / `ctc_up3.pt` (CTC) |
| Demo | `app.py` |

```bash
pip install -r requirements.txt
python app.py --cli "ana 3ayez a2ollak 7aga mohemma"          # demo, LSTM beam 4
python app.py --cli "..." --tr checkpoints/tr_more_a.pt       # demo with the ensemble
python app.py                                                  # web UI (gradio)
python scripts/06_predict.py --input test.csv --output Solution.csv --beam 8          # LSTM beam 8
python scripts/09_rescore.py --tr checkpoints/tr_more_a.pt --lam ⟨LAM⟩ --test test.csv --output Solution.csv   # ensemble
```

Training from scratch (GPU): `python scripts/02_prepare_data.py --max_train_docs 0 --max_train_segments 12000000`,
then `kaggle/train_both.sh` (LSTM + Transformer), `kaggle/train_more.sh` (continued training) and
`kaggle/train_ctc.sh` (CTC). See `README.md`.

---

## 9. Team workload

| Member | Contribution |
|---|---|
| ⟨member 1⟩ | ⟨to be filled by the team⟩ |
| ⟨member 2⟩ | ⟨to be filled by the team⟩ |
| ⟨member 3⟩ | ⟨to be filled by the team⟩ |
| ⟨member 4⟩ | ⟨to be filled by the team⟩ |
