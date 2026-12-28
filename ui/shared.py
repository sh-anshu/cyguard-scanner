"""Session actions and demo setup for the Streamlit app."""

import streamlit as st

from config.settings import (
    SVM_MODEL_PATH,
    TFIDF_VECTORIZER_PATH,
    URL_RF_MODEL_PATH,
    URL_FEATURE_SCHEMA_PATH,
)
from src.pipeline.engine import CYGUARDEngine
from src.preprocessing.normalizer import extract_urls
from src.logging_config import get_logger


@st.cache_resource(show_spinner=False)
def engine():
    # A clean checkout contains source data, never pickled Python objects.
    from training.train_text import train_text
    from training.train_url import train_url

    for files, trainer in [
        ((SVM_MODEL_PATH, TFIDF_VECTORIZER_PATH), train_text),
        ((URL_RF_MODEL_PATH, URL_FEATURE_SCHEMA_PATH), train_url),
    ]:
        if not any(path.exists() for path in files):
            try:
                trainer()
            except Exception as exc:
                get_logger("setup").warning(
                    "Demo training unavailable: %s", type(exc).__name__
                )
    return CYGUARDEngine()


EXAMPLES = [
    (
        "Message",
        "Account alert",
        "Message",
        "URGENT: Your SBI account is suspended. Verify immediately at https://account.example.org/verify",
    ),
    (
        "Message",
        "Meeting update",
        "Message",
        "Hi team, the meeting has moved to 3 pm tomorrow. See you then.",
    ),
    ("Link", "A sample link", "Link", "https://example.org/meeting/agenda"),
]


def invalidate():
    for key in ("result", "error"):
        st.session_state.pop(key, None)


def clear_check():
    invalidate()
    st.session_state.pop("pending", None)
    st.session_state["msg_text"] = ""
    st.session_state["url_text"] = ""
    st.session_state["lookup"] = False
    st.session_state["upload_epoch"] = st.session_state.get("upload_epoch", 0) + 1


def queue_check(mode: str, value: str):
    clear_check()
    st.session_state["pending"] = {"mode": mode, "value": value}


def looks_like_link(value):
    value = value.strip()
    return bool(value) and (
        extract_urls(value) == [value]
        or value.lower().startswith(("https://", "http://", "ftp://"))
        and not any(c.isspace() for c in value)
    )
