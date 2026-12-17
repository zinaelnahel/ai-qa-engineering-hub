import math

import pytest

from evals.metrics import (cohen_kappa, corrected_pass_rate, hit_at_k, mcnemar_exact, pass_hat_k,
                           reciprocal_rank, recall_at_k, tpr_tnr, wilson_interval)


def test_retrieval_metrics():
    retrieved = ["a", "b", "c"]
    assert hit_at_k(retrieved, ["c"], 3) == 1.0 and hit_at_k(retrieved, ["c"], 2) == 0.0
    assert recall_at_k(retrieved, ["a", "z"], 3) == 0.5
    assert reciprocal_rank(retrieved, ["c"]) == pytest.approx(1 / 3)


def test_wilson_interval_contains_rate():
    lo, hi = wilson_interval(86, 100)
    assert lo < 0.86 < hi and round(lo, 2) == 0.78 and round(hi, 2) == 0.91


def test_kappa_chance_agreement_is_near_zero():
    a = ["pass"] * 81 + ["pass"] * 9 + ["fail"] * 9 + ["fail"]
    b = ["pass"] * 81 + ["fail"] * 9 + ["pass"] * 9 + ["fail"]
    assert abs(cohen_kappa(a, b)) < 0.01


def test_judge_metrics_and_correction():
    tpr, tnr = tpr_tnr(["pass", "pass", "fail", "fail"], ["pass", "fail", "fail", "pass"])
    assert (tpr, tnr) == (0.5, 0.5)
    assert corrected_pass_rate(0.85, 0.95, 0.80) == pytest.approx(0.8667, abs=1e-3)


def test_mcnemar_and_pass_hat_k():
    assert mcnemar_exact(4, 0) == pytest.approx(0.125)
    assert pass_hat_k(n=8, c=6, k=3) == pytest.approx(math.comb(6, 3) / math.comb(8, 3))
