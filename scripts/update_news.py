#!/usr/bin/env python3
"""Daily news updater for the AI QA Engineering Hub.

Fetches allowlisted RSS/Atom feeds and the arXiv API, keeps items relevant to
AI quality (evals, testing, red-teaming, ...), de-duplicates them, and writes:

* data/news.json         - the persistent store (all kept items)
* docs/news/latest.json  - newest items, read by the "news" widget
* docs/news/index.md     - this month's news page
* docs/news/archive.md   - everything older

Standard library only, so it runs anywhere without installs.
Only titles and links are published; no feed text is copied to the site.
"""
from __future__ import annotations

import argparse
import html
import json
import re
import sys
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from dataclasses import asdict, dataclass
from datetime import datetime, timedelta, timezone
from email.utils import parsedate_to_datetime
from pathlib import Path
from typing import Callable, Iterable

USER_AGENT = "ai-qa-engineering-hub-news/1.0 (+https://github.com/zinaelnahel/ai-qa-engineering-hub)"
ARXIV_API = "https://export.arxiv.org/api/query"
ATOM = "{http://www.w3.org/2005/Atom}"

MAX_STORE_ITEMS = 600
MAX_AGE_DAYS = 365
RECENT_DAYS = 30
LATEST_JSON_ITEMS = 24
RELEVANCE_THRESHOLD = 3
RELEASES_PER_TOOL = 3  # frequent releasers (e.g. daily builds) must not crowd the page

CATEGORY_LABELS = {
    "research": "Research",
    "tools": "Tool release",
    "blogs": "Article",
    "security": "Security",
    "community": "Community",
}
SECTION_TITLES = {
    "research": "Research papers",
    "tools": "Tool releases",
    "blogs": "Articles",
    "security": "Security",
    "community": "Community",
}
CATEGORY_ORDER = ["tools", "research", "blogs", "security", "community"]

# (pattern, weight). Patterns are matched case-insensitively on title + summary.
KEYWORDS: list[tuple[str, int]] = [
    (r"\bevals?\b", 3),
    (r"\bevaluat\w*", 3),
    (r"llm[- ]as[- ]a[- ]judge|\bllm judges?\b|\bjudge models?\b", 4),
    (r"\bbenchmark\w*", 2),
    (r"\bred[- ]team\w*", 3),
    (r"\bprompt injection\w*", 4),
    (r"\bjailbreak\w*", 3),
    (r"\bhallucinat\w*", 3),
    (r"\bguardrails?\b", 3),
    (r"\bgroundedness\b|\bfaithfulness\b", 3),
    (r"\b(ai|llm|model) safety\b", 2),
    (r"\btest(s|ing)?\b", 2),
    (r"\bquality assurance\b|\bqa\b", 2),
    (r"\breliab\w*|\brobust\w*", 1),
    (r"\bobservability\b|\btracing\b", 2),
    (r"\brag\b|retrieval[- ]augmented", 1),
    (r"\bagents?\b|\bagentic\b", 1),
    (r"\bai act\b|\bai governance\b|\bnist ai\b|\biso/iec 42001\b", 2),
    (r"\bmetrics?\b", 1),
]
_COMPILED = [(re.compile(p, re.IGNORECASE), w) for p, w in KEYWORDS]

# Research papers must signal AI-quality topics in the TITLE, not just the abstract,
# otherwise broad arXiv matches (robotics, generic agents) slip through.
RESEARCH_TITLE_RE = re.compile(
    r"\bevals?\b|evaluat|benchmark|judge|hallucinat|prompt injection|jailbreak|red[- ]team|guardrail|"
    r"\btest(s|ing)?\b|faithful|grounded|safety|robustness|reliab|auditing|monitoring|attack|adversarial|"
    r"failure|verification|calibrat|uncertainty|trustworth|compliance|secur|taint|\brubric",
    re.IGNORECASE,
)

TRACKING_PARAMS = re.compile(r"^(utm_|ref$|source$|fbclid$|gclid$)")


@dataclass
class Item:
    title: str
    url: str
    date: str  # YYYY-MM-DD
    source: str
    category: str
    score: int = 0
    first_seen: str = ""

    @property
    def category_label(self) -> str:
        return CATEGORY_LABELS.get(self.category, self.category.title())


# ---------------------------------------------------------------- fetching

def http_get(url: str, timeout: int = 25) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, "Accept": "application/atom+xml, application/rss+xml, application/xml, text/xml, */*"})
    with urllib.request.urlopen(req, timeout=timeout) as resp:  # noqa: S310 - allowlisted URLs only
        return resp.read()


def arxiv_url(query: str, max_results: int) -> str:
    params = {"search_query": query, "sortBy": "submittedDate", "sortOrder": "descending", "start": 0, "max_results": max_results}
    return ARXIV_API + "?" + urllib.parse.urlencode(params)


# ---------------------------------------------------------------- parsing

def _text(el: ET.Element | None) -> str:
    return "".join(el.itertext()).strip() if el is not None else ""


def clean_text(value: str) -> str:
    value = re.sub(r"<[^>]+>", " ", value or "")
    value = html.unescape(value)
    return re.sub(r"\s+", " ", value).strip()


def parse_date(value: str) -> datetime | None:
    value = (value or "").strip()
    if not value:
        return None
    try:
        dt = parsedate_to_datetime(value)
    except (TypeError, ValueError, IndexError):
        dt = None
    if dt is None:
        try:
            dt = datetime.fromisoformat(value.replace("Z", "+00:00"))
        except ValueError:
            m = re.match(r"(\d{4}-\d{2}-\d{2})", value)
            if not m:
                return None
            dt = datetime.fromisoformat(m.group(1))
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)
    return dt.astimezone(timezone.utc)


def parse_feed(raw: bytes) -> list[dict]:
    """Parse RSS 2.0 or Atom (incl. arXiv API) into dicts with title, url, date, summary."""
    root = ET.fromstring(raw)
    entries: list[dict] = []
    if root.tag == ATOM + "feed":
        for e in root.findall(ATOM + "entry"):
            link = ""
            for l in e.findall(ATOM + "link"):
                if l.get("rel", "alternate") == "alternate" and l.get("href"):
                    link = l.get("href", "")
                    break
            if not link:
                l = e.find(ATOM + "link")
                link = l.get("href", "") if l is not None else ""
            entries.append({
                "title": clean_text(_text(e.find(ATOM + "title"))),
                "url": link.strip(),
                "date": parse_date(_text(e.find(ATOM + "published")) or _text(e.find(ATOM + "updated"))),
                "summary": clean_text(_text(e.find(ATOM + "summary")) or _text(e.find(ATOM + "content"))),
            })
        return entries
    channel = root.find("channel")
    if channel is None:
        return entries
    for it in channel.findall("item"):
        entries.append({
            "title": clean_text(_text(it.find("title"))),
            "url": _text(it.find("link")) or _text(it.find("guid")),
            "date": parse_date(_text(it.find("pubDate")) or _text(it.find("{http://purl.org/dc/elements/1.1/}date"))),
            "summary": clean_text(_text(it.find("description"))),
        })
    return entries


# ---------------------------------------------------------------- filtering

def relevance(text: str) -> int:
    return sum(w for rx, w in _COMPILED if rx.search(text))


def normalize_url(url: str) -> str:
    parts = urllib.parse.urlsplit(url.strip())
    query = [(k, v) for k, v in urllib.parse.parse_qsl(parts.query) if not TRACKING_PARAMS.match(k)]
    path = parts.path.rstrip("/") or "/"
    host = parts.netloc.lower().removeprefix("www.")
    # arXiv: treat v1/v2 of the same paper as one item
    if host.endswith("arxiv.org"):
        path = re.sub(r"v\d+$", "", path)
    return urllib.parse.urlunsplit(("https", host, path, urllib.parse.urlencode(query), ""))


def normalize_title(title: str) -> str:
    return re.sub(r"[^a-z0-9]+", " ", title.lower()).strip()


def to_items(source: dict, entries: Iterable[dict], now: datetime) -> list[Item]:
    items: list[Item] = []
    cutoff = now - timedelta(days=MAX_AGE_DAYS)
    for e in entries:
        title, url = e.get("title", ""), e.get("url", "")
        if not title or not url.startswith(("http://", "https://")):
            continue
        dt = e.get("date") or now
        if dt < cutoff:
            continue
        score = relevance(title + " " + e.get("summary", ""))
        if not source.get("always_include") and score < RELEVANCE_THRESHOLD:
            continue
        if source["category"] == "research" and not RESEARCH_TITLE_RE.search(title):
            continue
        if source["category"] in ("tools", "security") and source.get("always_include") and source["name"].lower() not in title.lower():
            title = f"{source['name']} {title}"
        items.append(Item(title=title[:200], url=url, date=dt.date().isoformat(), source=source["name"],
                          category=source["category"], score=score, first_seen=now.date().isoformat()))
    return items


def merge(store: list[Item], new: list[Item], now: datetime) -> tuple[list[Item], int]:
    """Add new items, skipping duplicates by URL or title. Returns (merged, number added)."""
    seen_urls = {normalize_url(i.url) for i in store}
    seen_titles = {normalize_title(i.title) for i in store}
    added = 0
    merged = list(store)
    for item in new:
        u, t = normalize_url(item.url), normalize_title(item.title)
        if u in seen_urls or t in seen_titles:
            continue
        seen_urls.add(u)
        seen_titles.add(t)
        merged.append(item)
        added += 1
    cutoff = (now - timedelta(days=MAX_AGE_DAYS)).date().isoformat()
    merged = [i for i in merged if i.date >= cutoff]
    merged.sort(key=lambda i: (i.date, i.score, i.title), reverse=True)
    return merged[:MAX_STORE_ITEMS], added


# ---------------------------------------------------------------- rendering

def cap_releases(items: list[Item], per_source: int = RELEASES_PER_TOOL) -> list[Item]:
    """Keep only the newest N release items per tool; other categories are untouched."""
    counts: dict[str, int] = {}
    out = []
    for i in items:  # items are sorted newest first
        if i.category in ("tools", "security") and i.title.lower().startswith(i.source.lower()):
            counts[i.source] = counts.get(i.source, 0) + 1
            if counts[i.source] > per_source:
                continue
        out.append(i)
    return out


def md_escape(text: str) -> str:
    text = html.escape(text, quote=False)
    return re.sub(r"([\\`*_\[\]|#])", r"\\\1", text)


def render_item(i: Item) -> str:
    return f"- **[{md_escape(i.title)}]({i.url})**  \n  <span class=\"aiqa-pill {i.category}\">{i.category_label}</span> {md_escape(i.source)} · {i.date}"


def render_sections(items: list[Item]) -> str:
    out: list[str] = []
    for cat in CATEGORY_ORDER + sorted({i.category for i in items} - set(CATEGORY_ORDER)):
        group = [i for i in items if i.category == cat]
        if not group:
            continue
        out.append(f"## {SECTION_TITLES.get(cat, cat.title())} ({len(group)})\n")
        out.extend(render_item(i) for i in group)
        out.append("")
    return "\n".join(out)


def render_index(items: list[Item], updated: str, now: datetime) -> str:
    since = (now - timedelta(days=RECENT_DAYS)).date().isoformat()
    recent = cap_releases([i for i in items if i.date >= since])
    head = (
        "# 📰 AI QA news\n\n"
        "New research, tool releases and articles about evaluating, testing and securing AI systems. "
        "Collected automatically every day from [trusted sources](../about.md); links only, so you read the original.\n\n"
        f"*Last updated: {updated} · {len(recent)} items in the last {RECENT_DAYS} days · [older news](archive.md)*\n\n"
    )
    if not recent:
        return head + "!!! info \"Warming up\"\n    No items yet for this period. The daily updater adds them automatically.\n"
    return head + render_sections(recent)


def render_archive(items: list[Item], now: datetime) -> str:
    since = (now - timedelta(days=RECENT_DAYS)).date().isoformat()
    old = cap_releases([i for i in items if i.date < since], per_source=1000)
    head = f"# 🗄️ News archive\n\nItems older than {RECENT_DAYS} days (kept for up to a year). Back to [latest news](index.md).\n\n"
    if not old:
        return head + "*Nothing archived yet.*\n"
    out = [head]
    months: dict[str, list[Item]] = {}
    for i in old:
        months.setdefault(i.date[:7], []).append(i)
    for month in sorted(months, reverse=True):
        label = datetime.strptime(month, "%Y-%m").strftime("%B %Y")
        out.append(f"## {label}\n")
        out.extend(render_item(i) for i in months[month])
        out.append("")
    return "\n".join(out)


def latest_json(items: list[Item], updated: str) -> dict:
    return {
        "updated": updated,
        "total": len(items),
        "items": [dict(asdict(i), category_label=i.category_label) for i in cap_releases(items, 1)[:LATEST_JSON_ITEMS]],
    }


# ---------------------------------------------------------------- main

def load_store(path: Path) -> tuple[list[Item], str]:
    if not path.exists():
        return [], ""
    data = json.loads(path.read_text(encoding="utf-8"))
    fields = Item.__dataclass_fields__
    return [Item(**{k: v for k, v in d.items() if k in fields}) for d in data.get("items", [])], data.get("updated", "")


def write_if_changed(path: Path, content: str) -> bool:
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists() and path.read_text(encoding="utf-8") == content:
        return False
    path.write_text(content, encoding="utf-8")
    return True


def run(root: Path, fetch: Callable[[str], bytes] = http_get, now: datetime | None = None, log=print) -> dict:
    now = now or datetime.now(timezone.utc)
    sources = json.loads((root / "data" / "sources.json").read_text(encoding="utf-8"))["sources"]
    store_path = root / "data" / "news.json"
    store, updated = load_store(store_path)
    # re-apply the current research rule to items collected under older, looser rules
    store = [i for i in store if i.category != "research" or RESEARCH_TITLE_RE.search(i.title)]

    fetched: list[Item] = []
    failures: list[str] = []
    for src in sources:
        url = arxiv_url(src["query"], src.get("max_results", 40)) if src["kind"] == "arxiv" else src["url"]
        try:
            items = to_items(src, parse_feed(fetch(url)), now)
            fetched.extend(items)
            log(f"ok   {src['id']:<18} {len(items):>3} relevant")
        except Exception as exc:  # one bad feed must not stop the others
            failures.append(src["id"])
            log(f"FAIL {src['id']:<18} {type(exc).__name__}: {exc}")

    merged, added = merge(store, fetched, now)
    if added or not updated:
        updated = now.strftime("%Y-%m-%d %H:%M UTC")

    changed = []
    store_json = json.dumps({"updated": updated, "items": [asdict(i) for i in merged]}, ensure_ascii=False, indent=1) + "\n"
    for path, content in [
        (store_path, store_json),
        (root / "docs" / "news" / "latest.json", json.dumps(latest_json(merged, updated), ensure_ascii=False, indent=1) + "\n"),
        (root / "docs" / "news" / "index.md", render_index(merged, updated, now)),
        (root / "docs" / "news" / "archive.md", render_archive(merged, now)),
    ]:
        if write_if_changed(path, content):
            changed.append(str(path.relative_to(root)))

    summary = {"added": added, "total": len(merged), "failures": failures, "changed": changed}
    log(json.dumps(summary))
    return summary


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--max-failures", type=int, default=8, help="exit non-zero if more feeds than this fail")
    args = parser.parse_args(argv)
    summary = run(args.root)
    return 1 if len(summary["failures"]) > args.max_failures else 0


if __name__ == "__main__":
    sys.exit(main())
