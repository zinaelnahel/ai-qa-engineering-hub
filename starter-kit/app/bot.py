"""The Pedal & Volt support bot: retrieve, then generate. Returns a trace for every answer."""
from __future__ import annotations

from dataclasses import asdict, dataclass, field

from app.llm import MockLLM
from app.retriever import retrieve

MODEL = MockLLM()
MODEL_VERSION = "mock-2026-12"  # pin and log versions; see module 8
PROMPT_VERSION = "v1"


@dataclass
class Trace:
    question: str
    retrieved: list[str] = field(default_factory=list)
    scores: list[float] = field(default_factory=list)
    answer: str = ""
    model: str = MODEL_VERSION
    prompt: str = PROMPT_VERSION

    def to_dict(self) -> dict:
        return asdict(self)


def answer(question: str, k: int = 3) -> Trace:
    chunks = retrieve(question, k=k)
    text = MODEL.generate(question, chunks)
    return Trace(question, [c.doc_id for c in chunks], [c.score for c in chunks], text)


if __name__ == "__main__":
    import sys

    t = answer(" ".join(sys.argv[1:]) or "How long is the battery warranty?")
    print(t.answer)
    print("retrieved:", t.retrieved)
