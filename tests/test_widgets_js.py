"""Regression checks for docs/javascripts/widgets.js."""
import re
from pathlib import Path

JS = (Path(__file__).resolve().parents[1] / "docs" / "javascripts" / "widgets.js").read_text(encoding="utf-8")


def test_containers_use_null_safe_put():
    # Element.append(null) renders the text "null" (seen on the final quiz and
    # the interview simulator). Widget containers must go through put().
    assert "const put = " in JS
    assert not re.search(r"\b(box|root|out|res|foot|row|board|chat)\.append\(", JS)


def test_number_inputs_write_back_clamped_value():
    # Negative or decimal counts must not stay visible while the maths uses 0.
    assert 'input.addEventListener("change"' in JS


def test_external_links_open_in_new_tab():
    assert "function externalLinksNewTab" in JS and 'a.rel = "noopener"' in JS


def test_answered_quiz_options_are_marked_disabled():
    assert 'b.setAttribute("aria-disabled", "true")' in JS


def test_custom_404_page_exists():
    page = Path(__file__).resolve().parents[1] / "overrides" / "404.html"
    assert page.exists() and "Start here" in page.read_text(encoding="utf-8")
