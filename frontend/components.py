"""
Reusable Streamlit UI Components
"""

import streamlit as st


# ============================================================
# Load CSS
# ============================================================

def load_css():
    with open("styles.css") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)


# ============================================================
# Hero Section
# ============================================================

def hero():

    st.markdown(
        """
        <div class="hero-card">

        <div class="hero-title">
        🧠 Quora Question Pair Similarity
        </div>

        <div class="hero-subtitle">
        Determine whether two questions are semantically identical using
        Natural Language Processing, Feature Engineering and Machine Learning.
        </div>

        </div>
        """,
        unsafe_allow_html=True,
    )


# ============================================================
# Sidebar
# ============================================================

def sidebar():

    st.sidebar.title("📌 Project")

    st.sidebar.markdown("---")

    st.sidebar.markdown("### 🤖 Model")

    st.sidebar.info(
        """
Random Forest Classifier
"""
    )

    st.sidebar.markdown("### 📝 Vectorizer")

    st.sidebar.success(
        """
CountVectorizer
"""
    )

    st.sidebar.markdown("### 📊 Features")

    st.sidebar.metric("Engineered Features", "22")

    st.sidebar.metric("Vocabulary Size", "6000+")

    st.sidebar.metric("Threshold", "0.40")

    st.sidebar.markdown("---")

    st.sidebar.markdown(
        """
### 🚀 Pipeline

Question

⬇

Preprocessing

⬇

Feature Engineering

⬇

Count Vectorization

⬇

Random Forest

⬇

Prediction
"""
    )


# ============================================================
# Prediction Card
# ============================================================

def prediction_card(label, probability):

    if label == "Duplicate":

        st.markdown(
            f"""
<div class="success-card">

<div class="result-title">

✅ Duplicate Questions

</div>

<div class="result-text">

These questions are likely asking the same thing.

</div>

</div>
""",
            unsafe_allow_html=True,
        )

    else:

        st.markdown(
            f"""
<div class="error-card">

<div class="result-title">

❌ Different Questions

</div>

<div class="result-text">

These questions discuss different topics.

</div>

</div>
""",
            unsafe_allow_html=True,
        )

    st.write("")

    st.progress(float(probability))

    st.metric(
        "Similarity Probability",
        f"{probability*100:.2f}%"
    )


# ============================================================
# Statistics Cards
# ============================================================

def statistics(probability):

    c1, c2, c3 = st.columns(3)

    with c1:

        st.markdown(
            f"""
<div class="metric">

<div class="metric-title">

Confidence

</div>

<div class="metric-value">

{probability*100:.1f}%

</div>

</div>
""",
            unsafe_allow_html=True,
        )

    with c2:

        st.markdown(
            """
<div class="metric">

<div class="metric-title">

Model

</div>

<div class="metric-value">

RF

</div>

</div>
""",
            unsafe_allow_html=True,
        )

    with c3:

        st.markdown(
            """
<div class="metric">

<div class="metric-title">

Features

</div>

<div class="metric-value">

6022

</div>

</div>
""",
            unsafe_allow_html=True,
        )


# ============================================================
# About Model
# ============================================================

def about_model():

    st.markdown("## 🤖 About the Model")

    st.markdown(
        """
<div class="glass">

This application predicts whether two Quora questions are
semantically duplicate.

<b>Pipeline</b>

<ul>

<li>✔ Text Cleaning</li>

<li>✔ Feature Engineering</li>

<li>✔ Count Vectorization</li>

<li>✔ Random Forest Prediction</li>

</ul>

</div>
""",
        unsafe_allow_html=True,
    )


# ============================================================
# Footer
# ============================================================

def footer():

    st.markdown(
        """
<div class="footer">

Developed by <b>Brajesh Singh</b>

<br>

Artificial Intelligence & Data Science

<br>

National Institute of Technology Kurukshetra

</div>
""",
        unsafe_allow_html=True,
    )


# ============================================================
# Example Questions
# ============================================================

EXAMPLES = [
    (
        "What is Artificial Intelligence?",
        "What is AI?"
    ),
    (
        "Who is Narendra Modi?",
        "Give me introduction of Narendra Modi."
    ),
    (
        "What is Python?",
        "How to cook biryani?"
    ),
    (
        "Capital of India",
        "Which city is capital of India?"
    ),
]