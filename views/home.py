import streamlit as st
from ui import components as ui
from ui.shared import EXAMPLES, queue_check, looks_like_link

with st.container(key="hero"):
    ui.md(
        ui.hero_art() + '<div class="eyebrow">PHISHING CHECK</div>'
        '<h1 class="tdna-hero-h">Pause before you click.</h1>'
        '<p class="tdna-hero-p">Check a message or link for warning signs. See what raised concern and how to verify the sender.</p>'
    )
    value = st.text_area(
        "Message or web address",
        height=116,
        key="home_box",
        max_chars=5000,
        label_visibility="collapsed",
        placeholder="Paste a message or URL, or try an example below",
    )
    ui.md(
        '<p class="privacy">Remove passwords, one-time codes and personal details. The app processes your input on its server.</p>'
    )
    with st.container(key="heroactions"):
        left, right = st.columns([1, 2], vertical_alignment="center")
        if left.button("Check now", type="primary", key="home_go"):
            if value.strip():
                queue_check(
                    "Link" if looks_like_link(value) else "Message", value.strip()
                )
                st.switch_page("views/check.py")
            else:
                st.error("Add a message or link first, or choose an example below.")
        right.page_link("views/check.py", label="Upload an email or QR code")

ui.row_heading(
    "Try an example", "Compare the clues in three sample checks. No links are opened."
)
cols = st.columns(len(EXAMPLES), gap="medium")
for i, (col, (tag, title, mode, text)) in enumerate(zip(cols, EXAMPLES)):
    with col.container(key=f"ex{i}"):
        ui.poster(tag, title, text)
        if st.button("Run example", key=f"go_{i}"):
            queue_check(mode, text)
            st.switch_page("views/check.py")
ui.row_heading("What the scanner checks")
ui.steps(
    [
        (
            "Language",
            "Phrases that rush you, ask you to keep a secret or threaten account closure.",
        ),
        (
            "Links",
            "The structure of a URL and whether its host matches the brand mentioned in the message.",
        ),
        (
            "Hidden details",
            "Invisible characters, look-alike letters and web addresses embedded in QR codes.",
        ),
    ]
)
