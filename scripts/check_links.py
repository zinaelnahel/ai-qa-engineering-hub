#!/usr/bin/env python3
"""Check external links in the learning content (not the auto-generated news pages).

Writes a Markdown report to stdout and exits 1 if any link is definitely broken.
Status codes that usually mean "bot blocked" (401, 403, 429, 999) are reported as
warnings, not failures, so the weekly job doesn't cry wolf.
Standard library only.
"""
from __future__ import annotations

import argparse
import concurrent.futures as cf
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

LINK_RE = re.compile(r"\]\((https?://[^)\s]+)\)|href=\"(https?://[^\"]+)\"")
SKIP_DIRS = {"news"}
SKIP_HOSTS = ("localhost", "127.0.0.1", "ai-qa-engineering-hub.vercel.app")
SOFT_FAIL = {401, 403, 429, 999}
UA = "Mozilla/5.0 (compatible; ai-qa-hub-linkcheck/1.0; +https://github.com/zinaelnahel/ai-qa-engineering-hub)"


def extract_links(text: str) -> list[str]:
    links = []
    for a, b in LINK_RE.findall(text):
        url = (a or b).rstrip(".,;")
        if not any(h in url for h in SKIP_HOSTS):
            links.append(url)
    return links


def collect(docs: Path) -> dict[str, set[str]]:
    """Map each URL to the set of pages that use it."""
    found: dict[str, set[str]] = {}
    for md in sorted(docs.rglob("*.md")):
        if SKIP_DIRS & set(md.relative_to(docs).parts):
            continue
        for url in extract_links(md.read_text(encoding="utf-8")):
            found.setdefault(url, set()).add(str(md.relative_to(docs)))
    return found


def check(url: str, timeout: int = 20) -> tuple[str, int | None, str]:
    for method in ("HEAD", "GET"):
        req = urllib.request.Request(url, method=method, headers={"User-Agent": UA, "Accept": "*/*"})
        try:
            with urllib.request.urlopen(req, timeout=timeout) as r:  # noqa: S310 - links from our own docs
                return url, r.status, "ok"
        except urllib.error.HTTPError as e:
            if method == "HEAD" and e.code in (400, 403, 404, 405, 429, 501):
                continue  # many servers reject HEAD; retry with GET
            return url, e.code, "http"
        except Exception as e:  # DNS, TLS, timeout
            if method == "HEAD":
                continue
            return url, None, type(e).__name__
    return url, None, "unknown"


def classify(status: int | None) -> str:
    if status is not None and status < 400:
        return "ok"
    if status in SOFT_FAIL:
        return "warn"
    return "broken"


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--docs", type=Path, default=Path(__file__).resolve().parents[1] / "docs")
    args = ap.parse_args(argv)
    links = collect(args.docs)
    with cf.ThreadPoolExecutor(max_workers=8) as pool:
        results = list(pool.map(check, sorted(links)))
    broken = [(u, s, why) for u, s, why in results if classify(s) == "broken"]
    warns = [(u, s, why) for u, s, why in results if classify(s) == "warn"]
    print(f"Checked {len(results)} links: {len(broken)} broken, {len(warns)} blocked/rate-limited.\n")
    if broken:
        print("### Broken links\n\n| Link | Status | Used on |\n|---|---|---|")
        for u, s, why in broken:
            print(f"| {u} | {s or why} | {', '.join(sorted(links[u]))} |")
        print()
    if warns:
        print("<details><summary>Possibly blocked (check manually)</summary>\n")
        for u, s, _ in warns:
            print(f"- {u} ({s})")
        print("\n</details>")
    return 1 if broken else 0


if __name__ == "__main__":
    sys.exit(main())
