import streamlit as st
from ui import components as ui

ui.page_heading(
    "About CyGuard",
    "A student project exploring how to explain phishing warnings in everyday language.",
)
ui.steps(
    [
        (
            "Text",
            "A TF-IDF vectorizer and calibrated linear support vector machine classify message language.",
        ),
        (
            "Links",
            "A random forest looks at features such as URL length, subdomains and punctuation.",
        ),
        (
            "Limits",
            "Demo data makes this easy to reproduce. Real-world accuracy remains unverified. Always verify important requests independently.",
        ),
    ]
)
ui.row_heading("Explore the project")
st.markdown(
    "[Source code, setup and tests on GitHub](https://github.com/sh-anshu/cyguard-scanner)"
)
