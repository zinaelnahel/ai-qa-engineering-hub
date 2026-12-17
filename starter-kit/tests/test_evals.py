"""Quality gates. Known issues are xfail(strict=True): once you fix one, the test
'unexpectedly passes' and fails the run, reminding you to remove `known_issue` from the golden set."""
import json
from pathlib import Path

import pytest

from app.bot import answer
from app.retriever import load_docs
from evals.checks import evaluate_case
from run_evals import check_gates, load_golden, run

DOC_TEXT = {d.doc_id: d.text for d in load_docs()}
CASES = load_golden()


def _params():
    for c in CASES:
        marks = [pytest.mark.xfail(reason=c["known_issue"], strict=True)] if c.get("known_issue") else []
        yield pytest.param(c, id=c["id"], marks=marks)


@pytest.mark.parametrize("case", list(_params()))
def test_golden_case(case):
    trace = answer(case["question"])
    res = evaluate_case(case, trace.answer, [DOC_TEXT[d] for d in trace.retrieved])
    assert res["passed"], f"{res} · answer={trace.answer!r} · retrieved={trace.retrieved}"


def test_quality_gates():
    failed = check_gates(run())
    assert not failed, failed


def test_gates_file_is_valid():
    gates = json.loads((Path(__file__).parents[1] / "gates.json").read_text())
    assert all(0 <= v <= 1 for k, v in gates.items() if not k.startswith("_"))
