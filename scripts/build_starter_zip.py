#!/usr/bin/env python3
"""Package starter-kit/ into docs/assets/ai-qa-eval-starter.zip (run before `mkdocs build`)."""
from __future__ import annotations

import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "starter-kit"
OUT = ROOT / "docs" / "assets" / "ai-qa-eval-starter.zip"
SKIP = {"__pycache__", ".pytest_cache", ".venv"}


def build() -> Path:
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(OUT, "w", zipfile.ZIP_DEFLATED) as z:
        for p in sorted(SRC.rglob("*")):
            if p.is_file() and not SKIP & set(p.relative_to(SRC).parts) and p.name != "report.md":
                info = zipfile.ZipInfo(str(Path("ai-qa-eval-starter") / p.relative_to(SRC)), date_time=(2026, 1, 1, 0, 0, 0))
                info.compress_type = zipfile.ZIP_DEFLATED
                z.writestr(info, p.read_bytes())
    return OUT


if __name__ == "__main__":
    print(build())
