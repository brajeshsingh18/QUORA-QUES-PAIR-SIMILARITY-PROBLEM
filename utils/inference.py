"""
inference.py

Inference utilities for the Quora Question Pair Similarity project.
"""

import pickle

from utils.config import MODEL_PATH, DUPLICATE_THRESHOLD
from utils.feature_engineering import create_query_vector

# ---------------------------------------------------------------------
# Load Random Forest Model
# ---------------------------------------------------------------------

with open(MODEL_PATH, "rb") as file:
    model = pickle.load(file)


# ---------------------------------------------------------------------
# Prediction Function
# ---------------------------------------------------------------------

def predict_duplicate(question1: str, question2: str):
    """
    Predict whether two questions are duplicates.

    Parameters
    ----------
    question1 : str
        First input question.

    question2 : str
        Second input question.

    Returns
    -------
    dict
        Dictionary containing prediction and confidence.
    """

    feature_vector = create_query_vector(question1, question2)

    probability = model.predict_proba(feature_vector)[0][1]

    prediction = probability >= DUPLICATE_THRESHOLD

    return {
        "prediction": prediction,
        "probability": float(probability),
        "label": "Duplicate" if prediction else "Not Duplicate",
    }


# ---------------------------------------------------------------------
# Optional Helper
# ---------------------------------------------------------------------

def predict_label(question1: str, question2: str):
    """
    Returns only the prediction label.
    """

    return predict_duplicate(question1, question2)["label"]