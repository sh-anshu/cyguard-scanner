import streamlit as st
from ui import components as ui

st.set_page_config(page_title="CyGuard | Phishing check", page_icon="🛡️", layout="wide")
ui.inject_theme()
pages = [
    st.Page("views/home.py", title="Home", default=True),
    st.Page("views/check.py", title="Check", url_path="check"),
    st.Page("views/how_it_works.py", title="How it works", url_path="how-it-works"),
    st.Page("views/safety_tips.py", title="Safety tips", url_path="safety-tips"),
    st.Page("views/about.py", title="About", url_path="about"),
]
page = st.navigation(pages, position="hidden")
with st.container(key="nav"):
    cols = st.columns([4, 1, 1, 1.5, 1.2, 1], vertical_alignment="center")
    with cols[0]:
        ui.md(ui.brand_html())
    for col, item in zip(cols[1:], pages):
        col.page_link(item, label=item.title)
page.run()
ui.footer()
