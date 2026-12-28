import streamlit as st
from ui import components as ui

ui.page_heading(
    "How the check works",
    "The score combines several clues. A weak signal can be wrong on its own.",
)
ui.steps(
    [
        (
            "Read the input",
            "The app extracts text, web addresses and QR contents. It checks up to five distinct links and never visits them.",
        ),
        (
            "Compare signals",
            "Models score language and link structure. Rules check for pressure, hidden characters and mismatched brand names.",
        ),
        (
            "Explain the result",
            "You see the reasons, suggested next steps and an optional technical report. A higher score means more concern.",
        ),
    ]
)
ui.row_heading("Common questions")
with st.expander("What does the number mean?"):
    st.write(
        "A score up to 29 means few warning signs. Above 29 through 59 means check the sender. Above 59 means strong warning signs. The number combines weighted signals. It is not a percentage chance of fraud."
    )
with st.expander("How reliable are these results?"):
    st.write(
        "The two models use small, generated demo datasets. Their test scores only describe those samples. Genuine messages can trigger alerts, and scams can receive low scores."
    )
with st.expander("What leaves my device?"):
    st.write(
        "On a hosted deployment your input goes to the app server for processing. Domain lookup is off by default. Turning it on shares the selected hostname with RDAP services. The scanner does not open links, execute files or inspect email attachments."
    )
with st.expander("Can I keep the result?"):
    st.write(
        "Download a short summary that omits the input. The full technical report can contain the submitted text and links. Keep it private."
    )
st.page_link("views/check.py", label="Start a check")
