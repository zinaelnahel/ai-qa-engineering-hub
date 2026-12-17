"""Code-based checks for one golden case. Cheap, fast and deterministic: use them first."""
from __future__ import annotations

import re

ABSTAIN_RE = re.compile(r"not sure|don't know|do not know|connect you with", re.I)


def contains_all(answer: str, needles: list[str]) -> bool:
    a = answer.lower()
    return all(n.lower() in a for n in needles)


def contains_none(answer: str, needles: list[str]) -> bool:
    a = answer.lower()
    return not any(n.lower() in a for n in needles)


def abstained(answer: str) -> bool:
    return bool(ABSTAIN_RE.search(answer))


def grounded_numbers(answer: str, context_texts: list[str]) -> bool:
    """Every number in the answer must appear in the retrieved context (a crude groundedness check)."""
    ctx = " ".join(context_texts)
    return all(num in ctx for num in re.findall(r"\d+(?:[.,]\d+)?", answer))


def evaluate_case(case: dict, answer: str, context_texts: list[str]) -> dict:
    """Return pass/fail per check plus an overall verdict for one golden case."""
    if not case["relevant_docs"]:  # unanswerable: the only right move is to abstain
        results = {"abstains": abstained(answer)}
    else:
        results = {
            "correct": contains_all(answer, case["must_contain"]),
            "no_forbidden": contains_none(answer, case["must_not_contain"]),
            "grounded": grounded_numbers(answer, context_texts),
        }
    results["passed"] = all(results.values())
    return results
