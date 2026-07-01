# Quora Question Pair Similarity Analysis

An NLP project to identify semantically duplicate question pairs from the Quora Question Pairs dataset using classical machine learning , deep learning techniques and feature engineering.

## Dataset

The dataset is **not included** in this repository due to its large size. Download it from Kaggle:

🔗 [Quora Question Pairs](https://www.kaggle.com/datasets/quora/quora-question-pairs)

After downloading, extract and place the files in the `data/` directory:

```
data/
├── train.csv
└── test.csv
```

## Project Structure

```
├── data/                   # Dataset (download separately, not tracked)
├── .gitignore
├── requirements.txt
├── visualisations.ipynb    # EDA and data exploration
├── preprocess.ipynb        # Text preprocessing & feature engineering
└── README.md
```

## Setup

### 1. Clone the repository
```bash
git clone https://github.com/brajeshsingh18/QUORA-QUES-PAIR-SIMILARITY-PROBLEM.git
cd QUORA-QUES-PAIR-SIMILARITY-PROBLEM
```

### 2. Create and activate a virtual environment
```bash
python -m venv myvenv
# Windows
myvenv\Scripts\activate
# macOS/Linux
source myvenv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Download the dataset
Download from the Kaggle link above and place `train.csv` and `test.csv` in the `data/` folder.

## Workflow

1. **Exploratory Data Analysis** — `visualisations.ipynb`
   - Class distribution analysis
   - Question length distributions
   - Common word analysis
   - Feature correlation heatmaps

2. **Preprocessing & Feature Engineering** — `preprocess.ipynb`
   - HTML tag removal & text cleaning
   - Stopword removal & stemming
   - Length-based features
   - Fuzzy string matching features (FuzzyWuzzy)
   - Common word counts

3. **Modeling** (planned)
   - TF-IDF vectorization
   - XGBoost classifier
   - Performance evaluation

## Tech Stack

- **Python 3.x**
- **NLP**: NLTK, BeautifulSoup4, FuzzyWuzzy
- **ML**: scikit-learn, XGBoost
- **Data**: pandas, NumPy
- **Visualization**: matplotlib, seaborn

## Results

(To be updated after model training)

## License

This project is for educational purposes. Dataset belongs to Quora Inc. and is subject to their terms of use.
