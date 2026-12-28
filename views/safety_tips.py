import streamlit as st
from ui import components as ui

ui.page_heading("Safety tips", "Ways to check a request before you act.")
ui.row_heading("Warning signs")
ui.tiles(
    [
        (
            "It’s urgent",
            "“Act within 24 hours or lose access.” Verify deadlines independently.",
        ),
        ("It asks for secrets", "Keep your PIN, passwords and one-time codes private."),
        (
            "The link looks odd",
            "Extra words, dashes or strange endings such as .xyz or .top in a bank’s web address.",
        ),
        (
            "Too good to be true",
            "Surprise prizes, gift cards and refunds you didn’t ask for.",
        ),
        (
            "It says keep it secret",
            "Scammers want you to stay away from family, friends and your bank.",
        ),
    ]
)
ui.row_heading("Do this instead")
ui.steps(
    [
        (
            "Stop and breathe",
            "Scams work by rushing you. Take a minute before you click or reply.",
        ),
        (
            "Go the long way",
            "Open the official app or type the website yourself. Call the number on your card.",
        ),
        (
            "Tell someone",
            "Ask a friend or family member, and report the message as spam.",
        ),
    ]
)
ui.row_heading("If you already clicked or replied")
ui.md(
    '<div class="tdna-panel"><ul class="tdna-list todo"><li>If you shared financial details or sent money, contact your bank immediately using the number on your card.</li>'
    "<li>If you shared a password, change it wherever you used it.</li>"
    "<li>Keep the message. Report it to your local cybercrime reporting service.</li></ul></div>"
)
st.markdown(
    "[More guidance on avoiding scams from the FTC](https://consumer.ftc.gov/articles/how-avoid-scam)"
)
