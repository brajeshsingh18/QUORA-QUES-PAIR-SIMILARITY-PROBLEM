# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project overview

NLP project: detect semantically duplicate question pairs from the Quora Question Pairs dataset. The pipeline progresses through EDA (`visualisations.ipynb`) → preprocessing + feature engineering (`preprocess.ipynb`) → modeling (planned, not yet present). All work happens inside Jupyter notebooks; there is no Python package or web service in the repo.

## Common commands

- **Activate the venv** (the repo ships a `myvenv/` directory; `requirements.txt` lists all dependencies):
  - Windows: `myvenv\Scripts\activate`
  - macOS/Linux: `source myvenv/bin/activate`
- **Install dependencies**: `pip install -r requirements.txt`
- **Run a notebook**: `jupyter notebook <file>.ipynb` (e.g. `preprocess.ipynb`, `visualisations.ipynb`) — execute cells top-to-bottom. There is no `pytest`, `make`, lint, or build target. "Tests" against the pipeline are visual: run all cells and verify outputs look right.
- **Run a single cell**: use the Jupyter UI or `jupyter nbconvert --to notebook --execute --ExecutePreprocessor.cell_index=N <file>.ipynb` from the CLI.

## Data layout

- `data/train.csv` — 404,290 labeled question pairs (≈60 MB). Columns: `id`, `qid1`, `qid2`, `question1`, `question2`, `is_duplicate`. Three nulls in `question1`/`question2` are dropped with `df.dropna(inplace=True)` in both notebooks.
- `data/test.csv` — 3.5 M rows (≈456 MB), unlabeled. Not loaded by either current notebook.
- `data/*.csv` is gitignored — the dataset is downloaded separately from Kaggle and is not tracked. Never commit CSVs from `data/`.
- Class balance on train: `is_duplicate=0` → 63 %, `=1` → 37 % (after dropna). Duplicate `(question1, question2)` pairs: 0; across the corpus, ~111 k qids appear more than once.

## Codebase structure

Two notebooks, no `.py` files, no modules:

- `visualisations.ipynb` — EDA. Class distribution, nulls, duplicate-pair check, qid repetition histogram (`plt.hist(questions.value_counts().values, bins=200, yscale='log')`), `q1_len` / `q2_len` features and a correlation heatmap vs `is_duplicate`. Imports are minimal: `pandas`, `numpy`, `matplotlib`, `seaborn`.
- `preprocess.ipynb` — preprocessing + feature engineering (in progress on branch `feature/preprocessing`). Currently imports `numpy`, `pandas`, `re`, `bs4.BeautifulSoup`, `matplotlib`, `seaborn`, `warnings`. The cell with `df.dropna(inplace=True)` runs; ~10 empty cells below it are the slots where the cleaning function, length features, fuzzy features, etc. will be filled in. Spec for this branch is at `.claude/specs/preprocessing.md`.

Spec/plan files:

- `.claude/specs/<feature>.md` — one spec per `feature/*` branch, created by the `start-building` skill at branch kickoff.
- `.claude/skills/start_building.md` — workflow for creating a feature branch + spec.

## Branching convention

Feature work is done on `feature/<slug>` branches off `main`, using the `/start-building <name>` slash command (see `.claude/skills/start_building.md`). Specs live at `.claude/specs/<slug>.md` and are written *before* code. Current in-progress branch: `feature/preprocessing`.

## Stack notes

- Required pip packages (`requirements.txt`): `numpy`, `pandas`, `scikit-learn`, `nltk`, `fuzzywuzzy`, `python-Levenshtein`, `beautifulsoup4`, `xgboost`, `matplotlib`, `seaborn`. `nltk` corpora (`stopwords`, `punkt`, `wordnet`) are not pre-downloaded — any new cell that uses them must call `nltk.download(...)` or the cell will fail on a fresh kernel.
- `fuzzywuzzy` is the package name on PyPI; if you import it, use `from fuzzywuzzy import fuzz`.
- The dataset is large; `pd.read_csv('data/train.csv')` is fine, but anything iterrow-based on the full frame will be slow. Prefer vectorized pandas / `df.apply`.
