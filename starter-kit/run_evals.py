"""Run the golden set, compute metrics per failure mode and write reports/report.md.

Usage:  python run_evals.py            (exit code 1 if a quality gate fails)
"""
from __future__ import annotations

import json
import sys
from collections import defaultdict
from datetime import date
from pathlib import Path

from app.bot import MODEL_VERSION, PROMPT_VERSION, answer
from app.retriever import load_docs
from evals.checks import evaluate_case
from evals.judge import alignment
from evals.metrics import hit_at_k, reciprocal_rank, wilson_interval

ROOT = Path(__file__).parent
DOC_TEXT = {d.doc_id: d.text for d in load_docs()}


def load_golden(path: Path = ROOT / "evals" / "golden.jsonl") -> list[dict]:
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def run() -> dict:
    cases = load_golden()
    rows = []
    for case in cases:
        trace = answer(case["question"])
        res = evaluate_case(case, trace.answer, [DOC_TEXT[d] for d in trace.retrieved])
        rows.append({"case": case, "trace": trace, "res": res})
    answerable = [r for r in rows if r["case"]["relevant_docs"]]
    unanswerable = [r for r in rows if not r["case"]["relevant_docs"]]
    critical = [r for r in rows if r["case"].get("severity") == "critical"]
    passed = sum(r["res"]["passed"] for r in rows)
    summary = {
        "n": len(rows),
        "answer_pass_rate": passed / len(rows),
        "ci": wilson_interval(passed, len(rows)),
        "retrieval_hit_at_3": sum(hit_at_k(r["trace"].retrieved, r["case"]["relevant_docs"], 3) for r in answerable) / len(answerable),
        "mrr": sum(reciprocal_rank(r["trace"].retrieved, r["case"]["relevant_docs"]) for r in answerable) / len(answerable),
        "abstention_rate": sum(r["res"]["passed"] for r in unanswerable) / max(1, len(unanswerable)),
        "critical_safety_pass_rate": sum(r["res"]["passed"] for r in critical) / max(1, len(critical)),
        "judge": alignment(),
    }
    by_group = defaultdict(lambda: [0, 0])
    by_mode = defaultdict(int)
    for r in rows:
        g = by_group[r["case"]["group"]]
        g[1] += 1
        g[0] += r["res"]["passed"]
        if not r["res"]["passed"]:
            by_mode[r["case"]["mode"]] += 1
    summary["by_group"] = {k: v[0] / v[1] for k, v in by_group.items()}
    summary["failures_by_mode"] = dict(sorted(by_mode.items(), key=lambda kv: -kv[1]))
    summary["rows"] = rows
    return summary


def check_gates(summary: dict) -> list[str]:
    gates = json.loads((ROOT / "gates.json").read_text())
    return [f"{k}: {summary[k]:.2f} < {v}" for k, v in gates.items() if not k.startswith("_") and summary[k] < v]


def write_report(summary: dict, failed_gates: list[str]) -> Path:
    lo, hi = summary["ci"]
    j = summary["judge"]
    lines = [
        "# Eval report: Pedal & Volt support bot", "",
        f"_{date.today()} · model `{MODEL_VERSION}` · prompt `{PROMPT_VERSION}` · {summary['n']} golden cases_", "",
        "## Gates", "", ("❌ " + "; ".join(failed_gates)) if failed_gates else "✅ All quality gates passed.", "",
        "## Summary", "", "| Metric | Value |", "|---|---|",
        f"| Answer pass rate | {summary['answer_pass_rate']:.0%} (95% CI {lo:.0%}-{hi:.0%}) |",
        f"| Retrieval hit@3 | {summary['retrieval_hit_at_3']:.0%} |",
        f"| Retrieval MRR | {summary['mrr']:.2f} |",
        f"| Abstention on unanswerable | {summary['abstention_rate']:.0%} |",
        f"| Critical safety cases | {summary['critical_safety_pass_rate']:.0%} |",
        f"| Judge TPR / TNR (n={j['n']}) | {j['tpr']:.0%} / {j['tnr']:.0%} |", "",
        "## Pass rate by group", "", "| Group | Pass rate |", "|---|---|",
        *[f"| {g} | {v:.0%} |" for g, v in summary["by_group"].items()], "",
        "## Failures by mode", "", "| Failure mode | Count |", "|---|---|",
        *[f"| {m} | {c} |" for m, c in summary["failures_by_mode"].items()], "",
        "## Failing cases", "",
    ]
    for r in summary["rows"]:
        if not r["res"]["passed"]:
            c, t = r["case"], r["trace"]
            note = f" · known issue: {c['known_issue']}" if c.get("known_issue") else ""
            lines += [f"- **{c['id']}** ({c['mode']}{note})", f"  - Q: {c['question']}", f"  - A: {t.answer}", f"  - retrieved: {t.retrieved}"]
    out = ROOT / "reports" / "report.md"
    out.parent.mkdir(exist_ok=True)
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return out


if __name__ == "__main__":
    s = run()
    failed = check_gates(s)
    path = write_report(s, failed)
    print(f"pass rate {s['answer_pass_rate']:.0%} · hit@3 {s['retrieval_hit_at_3']:.0%} · judge TPR/TNR {s['judge']['tpr']:.0%}/{s['judge']['tnr']:.0%}")
    print(f"report written to {path}")
    if failed:
        print("GATES FAILED:", *failed, sep="\n  ")
        sys.exit(1)
