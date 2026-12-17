"""LLM interface. The default MockLLM runs offline so the whole kit works without API keys.

To test a real model, implement `generate` in a class like `YourLLM` below and set it in
app/bot.py. Keep the interface identical so every eval keeps working.
"""
from __future__ import annotations

import re

from app.retriever import Chunk, tokenize


class MockLLM:
    """Answers by copying the context sentence that best overlaps the question.

    It behaves like a real RAG model in one important way: it trusts whatever it is
    given. If retrieval returns the wrong document, it answers confidently from it.
    """

    def generate(self, question: str, context: list[Chunk]) -> str:
        if not context:
            return "I'm not sure about that. Let me connect you with our support team."
        q = set(tokenize(question))
        best, best_key = None, (0, 0, 0)
        for rank, chunk in enumerate(context):
            lines = chunk.text.strip().splitlines()
            title = set(tokenize(lines[0].lstrip("# "))) if lines and lines[0].startswith("#") else set()
            body = " ".join(l for l in lines if not l.startswith("#"))
            for sentence in re.split(r"(?<=[.!?])\s+", body):
                s = sentence.strip()
                if not s:
                    continue
                own = len(q & set(tokenize(s)))
                key = (len(q & (set(tokenize(s)) | title)), own, -rank)
                if key > best_key:
                    best, best_key = s, key
        if best is None or best_key[0] < 2 or best_key[1] < 1:
            return "I'm not sure about that. Let me connect you with our support team."
        return best


class YourLLM:  # pragma: no cover - example only
    """Plug in a real model here (OpenAI, Anthropic, a local model...)."""

    def generate(self, question: str, context: list[Chunk]) -> str:
        raise NotImplementedError("Call your model with a prompt built from `context` and `question`.")
