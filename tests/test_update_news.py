import json
import shutil
import sys
from datetime import datetime, timezone
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import update_news as un  # noqa: E402

FIX = Path(__file__).parent / "fixtures"
NOW = datetime(2026, 12, 17, 6, 17, tzinfo=timezone.utc)
BLOG = {"id": "blog", "name": "Example", "kind": "feed", "category": "blogs", "url": "https://blog.example.com/feed", "always_include": False}
TOOL = {"id": "tool", "name": "Tool", "kind": "feed", "category": "tools", "url": "https://github.com/example/tool/releases.atom", "always_include": True}


def test_parse_rss():
    entries = un.parse_feed((FIX / "rss.xml").read_bytes())
    assert len(entries) == 3
    assert entries[0]["title"].startswith("How we built")
    assert entries[0]["summary"] == "We measured TPR and TNR against human labels."
    assert entries[0]["date"].date().isoformat() == "2026-12-14"


def test_parse_atom_prefers_alternate_link():
    entries = un.parse_feed((FIX / "atom.xml").read_bytes())
    assert entries[0]["url"] == "https://github.com/example/tool/releases/tag/v3.2.0"
    assert entries[1]["url"] == "http://arxiv.org/abs/2612.01234v2"
    assert entries[1]["date"].date().isoformat() == "2026-12-16"


@pytest.mark.parametrize("text,relevant", [
    ("How we built an LLM-as-a-judge for support evals", True),
    ("Prompt injection attacks on agents", True),
    ("My favourite sourdough recipe", False),
    ("The latest gadget review", False),  # 'latest' must not count as 'test'
])
def test_relevance(text, relevant):
    assert (un.relevance(text) >= un.RELEVANCE_THRESHOLD) is relevant


def test_to_items_filters_irrelevant_and_old():
    items = un.to_items(BLOG, un.parse_feed((FIX / "rss.xml").read_bytes()), NOW)
    assert [i.title for i in items] == ["How we built an LLM-as-a-judge for support evals"]


def test_always_include_prefixes_tool_name():
    items = un.to_items(TOOL, un.parse_feed((FIX / "atom.xml").read_bytes()), NOW)
    assert items[0].title == "Tool v3.2.0"
    assert all(i.category == "tools" for i in items)


def test_normalize_url_strips_tracking_and_arxiv_versions():
    assert un.normalize_url("https://www.Blog.example.com/a/?utm_source=x&id=2") == "https://blog.example.com/a?id=2"
    assert un.normalize_url("http://arxiv.org/abs/2612.01234v2") == un.normalize_url("https://arxiv.org/abs/2612.01234v1")


def test_merge_dedupes_by_url_and_title():
    a = un.Item("Judge evals", "https://x.com/a", "2026-12-10", "X", "blogs")
    dup_url = un.Item("Different title", "https://x.com/a/?utm_medium=rss", "2026-12-11", "X", "blogs")
    dup_title = un.Item("Judge Evals!", "https://y.com/b", "2026-12-11", "Y", "blogs")
    new = un.Item("Red teaming agents", "https://z.com/c", "2026-12-12", "Z", "security")
    merged, added = un.merge([a], [dup_url, dup_title, new], NOW)
    assert added == 1
    assert [i.title for i in merged] == ["Red teaming agents", "Judge evals"]


def test_merge_drops_items_older_than_a_year():
    old = un.Item("Old eval", "https://x.com/old", "2025-01-01", "X", "blogs")
    merged, _ = un.merge([old], [], NOW)
    assert merged == []


def test_md_escape_neutralises_markdown_and_html():
    assert un.md_escape("[x](y) | *z* <b>") == r"\[x\](y) \| \*z\* &lt;b&gt;"


def _project(tmp_path: Path) -> Path:
    (tmp_path / "data").mkdir()
    sources = {"sources": [BLOG, TOOL, {**BLOG, "id": "broken", "url": "https://broken.example.com/feed"}]}
    (tmp_path / "data" / "sources.json").write_text(json.dumps(sources))
    return tmp_path


def _fake_fetch(url: str) -> bytes:
    if "broken" in url:
        raise OSError("connection refused")
    return (FIX / ("atom.xml" if "github.com" in url else "rss.xml")).read_bytes()


def test_run_end_to_end_and_survives_failing_feed(tmp_path):
    root = _project(tmp_path)
    summary = un.run(root, fetch=_fake_fetch, now=NOW, log=lambda *_: None)
    assert summary["failures"] == ["broken"]
    assert summary["added"] == 3  # blog item + 2 tool entries
    latest = json.loads((root / "docs" / "news" / "latest.json").read_text())
    assert latest["total"] == 3 and latest["items"][0]["category_label"]
    index = (root / "docs" / "news" / "index.md").read_text()
    assert "LLM-as-a-judge" in index and "sourdough" not in index
    assert (root / "docs" / "news" / "archive.md").exists()


def test_second_run_is_idempotent(tmp_path):
    root = _project(tmp_path)
    un.run(root, fetch=_fake_fetch, now=NOW, log=lambda *_: None)
    later = NOW.replace(hour=7)
    summary = un.run(root, fetch=_fake_fetch, now=later, log=lambda *_: None)
    assert summary["added"] == 0
    assert summary["changed"] == []  # no new items -> no file changes -> no empty commits


def test_real_sources_file_is_valid():
    data = json.loads((ROOT / "data" / "sources.json").read_text())
    ids = [s["id"] for s in data["sources"]]
    assert len(ids) == len(set(ids))
    for s in data["sources"]:
        assert s["category"] in un.CATEGORY_LABELS
        assert s["kind"] in ("feed", "arxiv")
        if s["kind"] == "feed":
            assert s["url"].startswith("https://")


def test_cap_releases_limits_noisy_tools_only():
    rel = [un.Item(f"Tool v1.{n}", f"https://g.com/{n}", "2026-12-1" + str(n), "Tool", "tools") for n in range(5)]
    paper = un.Item("A paper on evals", "https://arxiv.org/abs/1", "2026-12-10", "arXiv", "research")
    capped = un.cap_releases(rel + [paper], per_source=2)
    assert [i.title for i in capped] == ["Tool v1.0", "Tool v1.1", "A paper on evals"]


# ---- link checker ----
import check_links as cl  # noqa: E402


def test_extract_links_markdown_and_html_skips_own_site():
    text = ('See [a](https://example.com/a). <a href="https://b.org/x">b</a> '
            '[self](https://ai-qa-engineering-hub.vercel.app/x) [rel](../learn/)')
    assert cl.extract_links(text) == ["https://example.com/a", "https://b.org/x"]


@pytest.mark.parametrize("status,kind", [(200, "ok"), (301, "ok"), (403, "warn"), (429, "warn"), (404, "broken"), (None, "broken")])
def test_classify(status, kind):
    assert cl.classify(status) == kind


def test_collect_skips_news_pages(tmp_path):
    (tmp_path / "news").mkdir()
    (tmp_path / "news" / "index.md").write_text("[x](https://news.example.com/)")
    (tmp_path / "page.md").write_text("[y](https://docs.example.com/)")
    assert list(cl.collect(tmp_path)) == ["https://docs.example.com/"]


@pytest.mark.parametrize("title,keep", [
    ("RoboQuiz 1.0: Towards General Physical Agents", False),
    ("From Judge Scores to Assurance Evidence", True),
    ("Defending Agents against Indirect Prompt Injection", True),
    ("C-Bench: Rubric Compliance for Agent Trajectory Auditing", True),
])
def test_research_needs_quality_topic_in_title(title, keep):
    src = {"id": "arxiv", "name": "arXiv", "kind": "arxiv", "category": "research", "always_include": False}
    entry = {"title": title, "url": "https://arxiv.org/abs/1", "date": NOW, "summary": "We evaluate LLM agents on a new benchmark with an LLM judge."}
    assert bool(un.to_items(src, [entry], NOW)) is keep


# ---- interview question bank ----
import json as _json  # noqa: E402

BANK = _json.loads((ROOT / "docs" / "assets" / "interview-bank.json").read_text())


def test_interview_bank_is_well_formed():
    ids = [q["id"] for q in BANK["questions"]]
    assert len(ids) == len(set(ids)) and len(ids) >= 30
    for q in BANK["questions"]:
        assert q["cat"] in BANK["categories"], q["id"]
        assert q["level"] in ("core", "senior") and q["type"] in ("concept", "scenario", "design", "behavioral")
        assert 3 <= len(q["points"]) <= 6, q["id"]
        assert all(p["t"] and p["kw"] for p in q["points"]), q["id"]
        assert q["outline"] and 30 <= q["time"] <= 600
        for r in q["refs"]:
            assert r["url"].startswith("https://")


def test_interview_bank_module_links_exist():
    docs = ROOT / "docs"
    for q in BANK["questions"]:
        path = q["module"].rstrip("/")
        assert (docs / (path + ".md")).exists() or (docs / path / "index.md").exists(), q["module"]


def test_every_category_has_questions():
    used = {q["cat"] for q in BANK["questions"]}
    assert used == set(BANK["categories"])
