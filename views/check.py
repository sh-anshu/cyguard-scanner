import base64
import json
import streamlit as st
from pydantic import ValidationError
from config.settings import MAX_QR_IMAGE_SIZE_MB, MAX_TEXT_LENGTH, MAX_URL_LENGTH
from src.schemas import AnalysisInput, SourceType
from src.exceptions import CYGUARDError, InvalidInputError
from src.domain.rdap import domain_age_risk
from src.preprocessing.email_parser import parse_email
from src.logging_config import get_logger
from ui import components as ui
from ui.shared import clear_check, engine, invalidate

log = get_logger("app")
ui.page_heading(
    "Check for phishing",
    "Remove personal details before submitting. The app processes content on its server and never opens the submitted links.",
)
pending = st.session_state.pop("pending", None)
if pending:
    invalidate()
    st.session_state["mode"] = pending["mode"]
    st.session_state["msg_text" if pending["mode"] == "Message" else "url_text"] = (
        pending["value"]
    )
    st.session_state["lookup"] = False
st.session_state.setdefault("mode", "Message")
epoch = st.session_state.get("upload_epoch", 0)
text = url = qr = upload = None
with st.container(key="checkbox"):
    mode = st.radio(
        "Input type",
        ["Message", "Link", "Email", "QR code"],
        horizontal=True,
        key="mode",
        label_visibility="collapsed",
        on_change=invalidate,
    )
    if mode == "Message":
        text = st.text_area(
            "Message or email text",
            height=132,
            key="msg_text",
            max_chars=MAX_TEXT_LENGTH,
            placeholder="Paste the message, including any links",
            on_change=invalidate,
        )
        source = SourceType.TEXT
    elif mode == "Link":
        url = st.text_input(
            "Web address",
            key="url_text",
            placeholder="https://example.org",
            on_change=invalidate,
        )
        source = SourceType.URL
    elif mode == "Email":
        upload = st.file_uploader(
            "Email file (.eml, up to 2 MB)",
            type=["eml"],
            key=f"mail_{epoch}",
            on_change=invalidate,
        )
        source = SourceType.EMAIL
    else:
        upload = st.file_uploader(
            "QR image (up to 5 MB)",
            type=["png", "jpg", "jpeg", "webp"],
            key=f"qr_{epoch}",
            on_change=invalidate,
        )
        source = SourceType.QR

    lookup = st.checkbox(
        "Check domain age with RDAP",
        key="lookup",
        on_change=invalidate,
        help="Optional. Sends the selected hostname, including any subdomain, to rdap.org and the relevant registry. No URL path or message is sent.",
    )
    c1, c2 = st.columns([1, 1])
    go = c1.button("Check now", type="primary", width="stretch")
    c2.button("Clear", on_click=clear_check, width="stretch")
if go or pending:
    invalidate()
    try:
        if mode in {"Email", "QR code"}:
            if not upload:
                raise InvalidInputError("Choose a file before running the check.")
            limit = 2 if mode == "Email" else MAX_QR_IMAGE_SIZE_MB
            if upload.size > limit * 1024 * 1024:
                raise InvalidInputError(f"This file exceeds the {limit} MB limit.")
            if mode == "Email":
                mail = parse_email(upload.getvalue())
                text = (mail["subject"] + "\n" + mail["body"]).strip()
                if not text:
                    raise InvalidInputError(
                        "No readable subject or email body. Paste the message as text."
                    )
            else:
                qr = base64.b64encode(upload.getvalue()).decode("ascii")
        if text and len(text) > MAX_TEXT_LENGTH:
            raise InvalidInputError(
                "Email exceeds 5,000 characters. Paste a shorter excerpt in Message."
            )
        if url and len(url) > MAX_URL_LENGTH:
            raise InvalidInputError(
                "The link exceeds 2,048 characters. Check the address and try again."
            )
        with st.spinner("Checking the evidence…"):
            st.session_state["result"] = engine().analyze(
                AnalysisInput(
                    text=text,
                    url=url,
                    qr_image_base64=qr,
                    source_type=source,
                    metadata={"skip_domain_intelligence": not lookup},
                )
            )
    except CYGUARDError as exc:
        detail = str(exc)
        st.session_state["error"] = detail + (
            " Paste a message or a link first." if "No analyzable" in detail else ""
        )
    except ValidationError:
        st.session_state["error"] = "Check the input type and length, then try again."
    except Exception as exc:
        log.error("Check failed: %s", type(exc).__name__)
        st.session_state["error"] = (
            "The check could not finish. Try a shorter message or another file."
        )
if st.session_state.get("error"):
    st.error(st.session_state["error"])

r = st.session_state.get("result")
if r is not None:
    ui.result(r)
    summary = {
        "score_out_of_100": r.risk_score,
        "assessment": ui.LEVELS[r.threat_level][1],
        "checked_at": r.generated_at.isoformat(),
        "type": r.source_type.value,
        "links_checked": len(r.url_analysis.get("all_urls", [])),
        "next_steps": ui.LEVELS[r.threat_level][3],
        "note": "Educational demo. This score is not a probability.",
    }
    st.download_button(
        "Download summary without input",
        json.dumps(summary, indent=2),
        file_name="cyguard-summary.json",
        mime="application/json",
    )
    with st.expander("See the technical details"):
        age = domain_age_risk(r.domain_intelligence or {})
        ui.gel_profile(r, age)
        t_link, t_sig, t_attr, t_graph, t_raw = st.tabs(
            [
                "Links & domain",
                "Pressure & score",
                "Model attribution",
                "Evidence graph",
                "Raw data",
            ]
        )
        with t_link:
            ui.url_block(r)
            ui.md('<div class="tdna-sect"></div>')
            ui.domain_block(r)
        with t_sig:
            ui.pressure_block(r)
            ui.md('<div class="tdna-sect">How the score is built</div>')
            ui.score_build(r)
        with t_attr:
            ui.attribution_block(r)
        with t_graph:
            ui.graph_block(r)
        with t_raw:
            st.caption(
                "Full reports can include message text, links and QR contents. Keep them private."
            )
            st.download_button(
                "Download full report (JSON)",
                r.model_dump_json(indent=2),
                file_name="CYGUARD-report.json",
                mime="application/json",
            )
            st.json(r.model_dump(mode="json"), expanded=False)
