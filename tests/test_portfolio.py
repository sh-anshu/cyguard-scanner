"""Public demo behaviour, privacy defaults and regression tests."""

from pathlib import Path
from fastapi.testclient import TestClient
from streamlit.testing.v1 import AppTest
from api.main import app
from src.schemas import AnalysisInput
from src.pipeline.engine import CYGUARDEngine
from ui.shared import looks_like_link

ROOT = Path(__file__).resolve().parents[1]
OFF = {"skip_domain_intelligence": True}


def test_api_lookup_explicit_opt_in(monkeypatch):
    calls = []

    def fake(url):
        calls.append(url)
        return {"available": False}

    monkeypatch.setattr("src.pipeline.engine.lookup_domain", fake)
    c = TestClient(app)
    for meta in ({}, OFF, {"skip_domain_intelligence": "false"}):
        assert (
            c.post(
                "/analyze", json={"url": "https://example.org", "metadata": meta}
            ).status_code
            == 200
        )
    assert not calls
    c.post(
        "/analyze",
        json={
            "url": "https://example.org",
            "metadata": {"skip_domain_intelligence": False},
        },
    )
    assert len(calls) == 1


def test_no_stale_results():
    t = AppTest.from_file(str(ROOT / "views/check.py"), default_timeout=90).run()
    t.text_area[0].set_value("Team meeting tomorrow").run()
    t.button[0].click().run()
    assert not t.exception and t.session_state["result"]
    t.text_area[0].set_value("A different message").run()
    assert "result" not in t.session_state and not t.exception
    t.button[1].click().run()
    assert not t.text_area[0].value and not t.exception


def test_limit_warning_and_links():
    text = " ".join(f"https://example.org/{i}" for i in range(7))
    result = CYGUARDEngine().analyze(AnalysisInput(text=text, metadata=OFF))
    assert len(result.url_analysis["all_urls"]) == 5
    assert any("first 5 of 7" in w for w in result.warnings)


def test_attribution_can_show_nonzero_text_effects():
    result = CYGUARDEngine().analyze(
        AnalysisInput(text="Meeting tomorrow at noon", metadata=OFF)
    )
    assert any(
        abs(f["contribution"]) > 1e-7
        for f in result.model_attribution["text"]["features"]
    )


def test_message_and_link_routing():
    assert not looks_like_link("Hello.")
    assert not looks_like_link("report.pdf")
    assert not looks_like_link("person@example.com")
    assert looks_like_link("https://example.org/test")


def test_about_and_safety_pages():
    for page in ("about.py", "safety_tips.py"):
        t = AppTest.from_file(str(ROOT / "views" / page), default_timeout=40).run()
        assert not t.exception
