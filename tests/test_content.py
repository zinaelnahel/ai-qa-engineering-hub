"""Content quality gates for the learning modules."""
import json
import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
MODULES = sorted((ROOT / "docs" / "learn").glob("[0-9][0-9]-*.md"))
NOT_TESTABLE = {"Quiz", "References & further reading", "Play with it", "Spot it yourself", "Try it",
                "Four reasons it is different", "Step by step"}  # widgets, link lists, parent headings


def quiz_of(text):
    m = re.search(r'data-widget="quiz" data-quiz="([^"]+)">\s*<script type="application/json">(.*?)</script>', text, re.S)
    return (m.group(1), json.loads(m.group(2))) if m else (None, None)


def headings(text):
    return [re.sub(r"^#+\s*", "", l).strip() for l in text.splitlines() if re.match(r"^##+\s", l)]


@pytest.mark.parametrize("path", MODULES, ids=lambda p: p.stem)
def test_module_has_a_real_quiz(path):
    text = path.read_text(encoding="utf-8")
    qid, quiz = quiz_of(text)
    assert quiz, "module has no quiz"
    assert len(quiz) >= 8, f"only {len(quiz)} questions"
    front = re.search(r"^module:\s*(\S+)", text, re.M)
    assert front and qid == front.group(1), "quiz id must match the module id (unlocks completion)"
    for q in quiz:
        assert 3 <= len(q["options"]) <= 5 and 0 <= q["answer"] < len(q["options"]), q["q"]
        assert len(set(q["options"])) == len(q["options"]), f"duplicate options: {q['q']}"
        assert q["why"].strip(), f"missing explanation: {q['q']}"
        assert q["topic"] in headings(text), f"topic {q['topic']!r} is not a heading"


@pytest.mark.parametrize("path", MODULES, ids=lambda p: p.stem)
def test_every_section_is_tested(path):
    text = path.read_text(encoding="utf-8")
    _, quiz = quiz_of(text)
    covered = {q["topic"] for q in quiz}
    missing = [h for h in headings(text) if h not in NOT_TESTABLE and h not in covered]
    assert not missing, f"sections without a quiz question: {missing}"


@pytest.mark.parametrize("path", MODULES, ids=lambda p: p.stem)
def test_module_has_references_and_review_date(path):
    text = path.read_text(encoding="utf-8")
    assert "## References & further reading" in text
    assert re.search(r"^reviewed:\s*\d{4}-\d{2}-\d{2}", text, re.M)
    refs = text.split("## References & further reading", 1)[1]
    assert len(re.findall(r"\]\(https://", refs)) >= 2, "needs at least 2 external references"


def test_answers_are_not_always_in_the_same_position():
    positions = [q["answer"] for p in MODULES for q in quiz_of(p.read_text(encoding="utf-8"))[1]]
    assert max(positions.count(k) for k in set(positions)) / len(positions) < 0.9


def test_mermaid_labels_with_at_sign_are_quoted():
    """Mermaid 11 reads '@' as shape syntax; labels containing it must be quoted."""
    bad = []
    for p in (ROOT / "docs").rglob("*.md"):
        for block in re.findall(r"```mermaid\n(.*?)```", p.read_text(encoding="utf-8"), re.S):
            for line in block.splitlines():
                for label in re.findall(r"\[([^\]]*)\]", line):
                    if "@" in label and not label.startswith('"'):
                        bad.append(f"{p.relative_to(ROOT)}: {label}")
    assert not bad, bad
