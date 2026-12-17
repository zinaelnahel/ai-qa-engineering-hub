"""A tiny keyword retriever over app/docs (stands in for a vector database)."""
from __future__ import annotations

import math
import re
from dataclasses import dataclass
from pathlib import Path

DOCS_DIR = Path(__file__).parent / "docs"
STOPWORDS = set("a an the is are of for to on in my and or what how long can i do does it you your with be at by from this that much".split())


def tokenize(text: str) -> list[str]:
    return [t for t in re.findall(r"[a-z0-9+]+", text.lower()) if t not in STOPWORDS]


@dataclass
class Chunk:
    doc_id: str
    text: str
    score: float = 0.0


def load_docs() -> list[Chunk]:
    return [Chunk(p.stem, p.read_text(encoding="utf-8")) for p in sorted(DOCS_DIR.glob("*.md"))]


def retrieve(question: str, k: int = 3) -> list[Chunk]:
    """Return the top-k chunks by TF-IDF-style keyword overlap.

    Known limitation (Guided project 1): there is no product filter, so questions about
    one bike can retrieve the other bike's spec sheet when the wording overlaps.
    """
    docs = load_docs()
    q = tokenize(question)
    n = len(docs)
    df = {t: sum(1 for d in docs if t in tokenize(d.text)) for t in set(q)}
    scored = []
    for d in docs:
        toks = tokenize(d.text)
        score = sum(toks.count(t) * math.log(1 + n / (1 + df[t])) for t in q)
        scored.append(Chunk(d.doc_id, d.text, round(score, 4)))
    scored.sort(key=lambda c: (-c.score, c.doc_id))
    return [c for c in scored[:k] if c.score > 0]
