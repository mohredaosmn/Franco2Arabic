# Natural Language Processing Project Document

**Computer Engineering Department**  
Faculty of Engineering, Fall 2026  
Cairo University

## Project Description

With the increasing use of social media and informal online communication, many Egyptian Arabic speakers write Arabic using Latin letters and numerals, commonly known as Arabizi or Franco-Arabic. Unlike standardized writing systems, Arabizi does not follow a single spelling convention: the same Arabic word can be written in several ways, and symbols such as 3, 7, and 2 may represent Arabic sounds. These variations make automatic conversion into Arabic script a challenging natural language processing task.

The goal of this project is to develop an NLP system that takes Egyptian Arabizi text and produces its corresponding Egyptian Arabic text in Arabic script. The system should preserve the original dialect and meaning rather than translate the input into Modern Standard Arabic. Students will investigate character-level, word-level, and contextual information to resolve spelling variations and ambiguous transliterations.

## Dataset Description

The dataset contains paired Egyptian Arabizi (Franco) texts and their corresponding Egyptian Arabic-script texts. Each example is identified by an ID and includes the input and its target output.

The provided dataset contains the following columns:

- **ID:** A unique numeric identifier within the distributed file.
- **Franco:** The input text written in Arabizi (Latin characters and numerals).
- **Egyptian:** The corresponding Egyptian Arabic text written in Arabic script.

The dataset is as follows:

- **Training dataset (`dataset.csv`):** 542,947 paired examples. You are required to create your own development split for model selection.
- **External datasets are not allowed.** Using one will result in a zero grade.

## Input and Output Examples

The examples below illustrate the target transliteration task.

| No. | Input (Arabizi) | Expected Output (Arabic Script) |
|---:|---|---|
| 1 | `ana 3ayza aroo7 el gam3a` | أنا عايزة أروح الجامعة |
| 2 | `enta 3amel eh?` | أنت عامل إيه؟ |
| 3 | `ana mesh fahma el mawdoo3` | أنا مش فاهمة الموضوع |
| 4 | `momken tes3edny?` | ممكن تساعدني؟ |

## Project Pipeline

The system must take only Franco text as input and generate its corresponding Egyptian Arabic-script text. Include these phases in the pipeline:

1. **Data Preprocessing:** Clean and prepare the paired text while preserving information required for transliteration. Examine whitespace, punctuation, inconsistent capitalization, spelling variants, and Arabizi numerals. You may choose tokenization and normalization strategies, but justify them and avoid removing meaningful numerals such as 2, 3, 5, and 7.
2. **Feature Extraction:** Experiment with at least three different feature representations, such as character n-grams, word-level features, one-hot encoding, character/word embeddings, and trainable embeddings. Contextual features and character-to-word combinations are encouraged. Investigate whether character-level features are more suitable than word-level representations for transliteration.
3. **Model Building:** Implement at least two different models (for example, RNN or LSTM). Train using the provided examples and compare performance on your development split. You may propose a different modeling pipeline if properly justified.
4. **Model Testing:** Use the selected best-performing system to produce Egyptian Arabic-script predictions for the hidden Franco test set.

## Grading Criteria

This is a competitive project. Teams will be ranked based on their scores. The test set will be provided only **one day before the final delivery**. The ranking metric is Character Error Rate (CER), for which lower values are better. Word Error Rate (WER) and exact-match accuracy will also be reported as complementary evaluation measures.

The overall grading will depend on:

1. Team rank on the hidden test set (CER).
2. The approach followed, including:
   - Data preprocessing and normalization choices.
   - Feature extraction (at least three representations).
   - The trained models (at least two different models).
   - Experimental comparisons and error analysis (CER, WER, and exact-match accuracy).
   - Each team member’s understanding of the project.
3. Workload division among team members.

## Project Schedule

- **Project document release:** Week 6.
- **Final delivery:** Week 13 (date to be announced).

## Project Instructions

- Work in teams of 4.
- Only the final submission will be considered for the ranking process.
- Late submissions will receive a penalty.
- Cheating, plagiarism, or using an external dataset will not be tolerated and will result in a zero grade.

## Final Deliverables

1. **Final project document** containing:
   - Project pipeline and detailed explanation of its phases.
   - Data preprocessing and feature extraction methods.
   - Model architectures, training procedures, and development-set selection.
   - Evaluation: CER, WER, and exact-match accuracy for the experiments performed.
   - Final model selection and the reasons for choosing it.
2. **Code:** All scripts and notebooks required to preprocess the data, train the models, evaluate them, and generate submissions.
3. **Final models:** The trained weights/checkpoints for the model used in the final submission, saved in the framework’s default format.
4. **Working demo:** A demo that accepts an Egyptian Arabizi sentence and displays the corresponding Egyptian Arabic-script output.
