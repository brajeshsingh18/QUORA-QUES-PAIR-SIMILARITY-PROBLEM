# Feature: Preprocessing

- **Branch:** feature/preprocessing
- **Created:** 2026-07-01
- **Status:** Not started

## Overview

Build out the preprocessing stage of the Quora Question Pair Similarity Analysis project in `preprocess.ipynb`. The stage takes the raw Quora duplicate-question dataset and produces clean, normalized inputs (and engineered similarity features, if included) ready for downstream modeling.

## Goals

- Load the raw Quora question-pair dataset reliably from `data/`.
- Clean each question: lowercasing, contraction expansion, removing punctuation/special characters, stripping extra whitespace.
- Normalize text with standard NLP steps (tokenization, optional stopword removal, optional stemming/lemmatization).
- Produce a deterministic, reproducible cleaned output (DataFrame and/or serialized file) that downstream feature-engineering and modeling stages can consume.
- Record key EDA statistics about question text (lengths, vocabulary) so preprocessing choices are defensible.

## Non-goals

- Training any model or computing similarity predictions (handled in a separate feature branch).
- Building the engineered similarity features (`cwc_min`, `cwc_max`, `common_word_ratio`, etc.) unless explicitly grouped under this branch — confirm with user.
- Hyperparameter search or evaluation of model performance.
- Deploying a service or API around the pipeline.

## Requirements

- Functional:
  - Read the dataset CSV from `data/` (path TBD — likely `data/train.csv`).
  - Drop or handle rows with missing `question1` / `question2` values.
  - Apply the cleaning pipeline consistently to both questions in every pair.
  - Persist the cleaned dataset (e.g. `data/preprocessed.csv` or pickle) with a deterministic file name.
- Non-functional:
  - Pipeline is idempotent: re-running on the same input produces byte-identical output.
  - Code cells are well-commented and grouped (load → clean → save).
  - No external API calls; everything runs locally with packages in `requirements.txt`.
- Dataset-specific:
  - The Quora dataset contains ~400k pairs; preprocessing must handle memory efficiently and be reasonable to re-run.

## Technical Approach

- Notebook: extend `preprocess.ipynb` with clearly labeled sections:
  1. Imports & configuration
  2. Load raw data
  3. Exploratory checks (shape, nulls, duplicate `qid1`/`qid2` distribution)
  4. Text-cleaning function (regex-based: lowercase → expand contractions → remove non-alpha → collapse whitespace)
  5. Apply to `question1` and `question2`; store as new columns (e.g. `clean_q1`, `clean_q2`)
  6. Save preprocessed output
- Libraries: `pandas`, `numpy`, `re`, `nltk` (stopwords, WordNetLemmatizer), plus whatever is already in `requirements.txt`.
- A small sample (e.g. 1000 rows) may be used during development to keep iteration fast; full-dataset run documented in a final cell.
- Output: a `cleaned_df` variable in memory and a serialized file under `data/` (exact name TBD).

## Acceptance Criteria

- [ ] `preprocess.ipynb` runs end-to-end on a fresh kernel without errors.
- [ ] Null `question1`/`question2` rows are handled (dropped or filled) and the count is logged.
- [ ] Cleaning function is unit-testable: given a sample question, output matches expected cleaned string.
- [ ] Preprocessed output file exists in `data/` and contains both raw and cleaned columns.
- [ ] No leakage of HTML tags, URLs, or non-ASCII noise in cleaned columns (spot-check a handful of rows).
- [ ] README or a markdown cell in the notebook documents how to run the preprocessing stage.

## Open Questions

- Should engineered similarity features (`cwc_min`, `cwc_max`, `csc_min`, `csc_max`, `ctc_min`, `ctc_max`, `last_word_eq`, `first_word_eq`, `abs_len_diff`, `mean_len`, `token_set_ratio`, `fuzz_ratio`, `fuzz_partial_ratio`, `longest_substr_ratio`) be part of this branch, or split into a separate `feature-engineering` branch?
- Should we use a sample of the data for development, or work on the full ~400k rows from the start?
- Stemming vs. lemmatization — pick one as the default, or expose both as a parameter?
- Which file format for the persisted preprocessed data: `csv`, `pickle`, `parquet`?
- Is `data/train.csv` the correct input path, or is the dataset sourced from Kaggle into a different location?
