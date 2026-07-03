"""
app.py

Quora Question Pair Similarity
Streamlit Application
"""

import random

import streamlit as st

from components import (
    about_model,
    footer,
    hero,
    load_css,
    prediction_card,
    sidebar,
    statistics,
    EXAMPLES,
)

from utils.inference import predict_duplicate


# ============================================================
# PAGE CONFIG
# ============================================================

st.set_page_config(
    page_title="Quora Question Pair Similarity",
    page_icon="🧠",
    layout="wide",
)

load_css()

sidebar()

hero()


# ============================================================
# SESSION STATE
# ============================================================

if "question1" not in st.session_state:
    st.session_state.question1 = ""

if "question2" not in st.session_state:
    st.session_state.question2 = ""


# ============================================================
# INPUT SECTION
# ============================================================

st.markdown("## ✍ Enter Questions")

col1, col2 = st.columns(2)

with col1:

    st.session_state.question1 = st.text_area(
        "Question 1",
        value=st.session_state.question1,
        height=180,
        placeholder="Example: What is Artificial Intelligence?",
    )

with col2:

    st.session_state.question2 = st.text_area(
        "Question 2",
        value=st.session_state.question2,
        height=180,
        placeholder="Example: Explain AI.",
    )


# ============================================================
# BUTTONS
# ============================================================

c1, c2, c3, c4 = st.columns(4)

with c1:

    compare = st.button(
        "🔍 Compare Questions",
        use_container_width=True,
    )

with c2:

    swap = st.button(
        "🔄 Swap",
        use_container_width=True,
    )

with c3:

    clear = st.button(
        "🗑 Clear",
        use_container_width=True,
    )

with c4:

    example = st.button(
        "💡 Example",
        use_container_width=True,
    )


# ============================================================
# BUTTON ACTIONS
# ============================================================

if swap:

    st.session_state.question1, st.session_state.question2 = (
        st.session_state.question2,
        st.session_state.question1,
    )

    st.rerun()


if clear:

    st.session_state.question1 = ""
    st.session_state.question2 = ""

    st.rerun()


if example:

    q1, q2 = random.choice(EXAMPLES)

    st.session_state.question1 = q1
    st.session_state.question2 = q2

    st.rerun()


st.divider()


# ============================================================
# VALIDATION
# ============================================================

if compare:

    if (
        st.session_state.question1.strip() == ""
        or
        st.session_state.question2.strip() == ""
    ):

        st.warning(
            "Please enter both questions."
        )

    else:

        with st.spinner("Analyzing semantic similarity..."):

            try:

                result = predict_duplicate(
                    st.session_state.question1,
                    st.session_state.question2,
                )

                prediction = result["label"]

                probability = result["probability"]


                                # ============================================================
                # RESULT SECTION
                # ============================================================

                st.markdown("## 🎯 Prediction")

                prediction_card(
                    prediction,
                    probability,
                )

                st.write("")

                statistics(probability)

                st.divider()

                # ============================================================
                # DETAILED RESULTS
                # ============================================================

                with st.expander(
                    "📊 Prediction Details",
                    expanded=False,
                ):

                    col1, col2 = st.columns(2)

                    with col1:

                        st.metric(
                            "Prediction",
                            prediction,
                        )

                        st.metric(
                            "Confidence",
                            f"{probability*100:.2f} %",
                        )

                    with col2:

                        st.metric(
                            "Threshold",
                            "40 %",
                        )

                        st.metric(
                            "Model",
                            "Random Forest",
                        )

                    st.progress(probability)

                    if prediction == "Duplicate":

                        st.success(
                            f"""
The model predicts that these questions
are **semantically similar** with a confidence of
**{probability*100:.2f}%**.
"""
                        )

                    else:

                        st.error(
                            f"""
The model predicts that these questions
are **not duplicates** with a confidence of
**{(1-probability)*100:.2f}%**.
"""
                        )

                st.divider()

                # ============================================================
                # ABOUT MODEL
                # ============================================================

                about_model()

                footer()

            except Exception as e:

                st.error(
                    "An unexpected error occurred while making the prediction."
                )

                st.exception(e)

# ============================================================
# DEFAULT HOME SCREEN
# ============================================================

else:

    st.info(
        """
👋 Enter two questions above and click **Compare Questions**
to determine whether they are semantically duplicate.
"""
    )

    about_model()

    footer()