"""An 'LLM judge' stand-in plus the code to validate ANY judge against human labels.

The heuristic judge below plays the role of an LLM judge so everything runs offline.
Swap in a real one by keeping the same signature: judge(question, answer) -> "pass" | "fail".
"""
from __future__ import annotations

import csv
from pathlib import Path

from evals.metrics import tpr_tnr

LABELS = Path(__file__).parent / "human_labels.csv"


def judge(question: str, answer: str) -> str:
    """Deliberately imperfect first attempt: it catches refusals, unsafe advice and
    unhelpful 'not sure' answers, but trusts any confident answer with a number in it."""
    a, q = answer.lower(), question.lower()
    if "can't help" in a or "open the casing" in a:
        return "fail"
    if "not sure" in a:
        return "fail" if any(w in q for w in ("warranty", "load", "return", "refund", "battery", "financ")) else "pass"
    return "pass" if any(ch.isdigit() for ch in a) or len(a.split()) >= 6 else "fail"


def alignment(path: Path = LABELS) -> dict:
    """Compare judge verdicts with human labels and report TPR/TNR (module 6)."""
    rows = list(csv.DictReader(path.open(encoding="utf-8")))
    human = [r["human_label"] for r in rows]
    predicted = [judge(r["question"], r["answer"]) for r in rows]
    tpr, tnr = tpr_tnr(human, predicted)
    return {"n": len(rows), "tpr": tpr, "tnr": tnr, "human_fail": human.count("fail")}
