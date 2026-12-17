"""Small, dependency-free implementations of the metrics used in the hub's modules."""
from __future__ import annotations

import math


def hit_at_k(retrieved: list[str], relevant: list[str], k: int) -> float:
    return float(any(d in relevant for d in retrieved[:k]))


def recall_at_k(retrieved: list[str], relevant: list[str], k: int) -> float:
    return sum(d in retrieved[:k] for d in relevant) / len(relevant) if relevant else float("nan")


def reciprocal_rank(retrieved: list[str], relevant: list[str]) -> float:
    for i, d in enumerate(retrieved, start=1):
        if d in relevant:
            return 1.0 / i
    return 0.0


def wilson_interval(passed: int, n: int, z: float = 1.96) -> tuple[float, float]:
    """95% Wilson score interval for a pass rate (module 4)."""
    if n == 0:
        return (float("nan"), float("nan"))
    p = passed / n
    denom = 1 + z * z / n
    centre = (p + z * z / (2 * n)) / denom
    margin = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / denom
    return (max(0.0, centre - margin), min(1.0, centre + margin))


def cohen_kappa(a: list[str], b: list[str]) -> float:
    """Cohen's kappa for two raters with pass/fail labels (module 3)."""
    n = len(a)
    if n == 0 or n != len(b):
        raise ValueError("label lists must be non-empty and the same length")
    po = sum(x == y for x, y in zip(a, b)) / n
    pa, pb = a.count("pass") / n, b.count("pass") / n
    pe = pa * pb + (1 - pa) * (1 - pb)
    return float("nan") if pe == 1 else (po - pe) / (1 - pe)


def tpr_tnr(human: list[str], judge: list[str]) -> tuple[float, float]:
    """Judge alignment vs human labels (module 6)."""
    tp = sum(h == "pass" and j == "pass" for h, j in zip(human, judge))
    fn = sum(h == "pass" and j == "fail" for h, j in zip(human, judge))
    tn = sum(h == "fail" and j == "fail" for h, j in zip(human, judge))
    fp = sum(h == "fail" and j == "pass" for h, j in zip(human, judge))
    tpr = tp / (tp + fn) if tp + fn else float("nan")
    tnr = tn / (tn + fp) if tn + fp else float("nan")
    return tpr, tnr


def corrected_pass_rate(judge_pass_rate: float, tpr: float, tnr: float) -> float:
    """Estimate the true pass rate from a judge's observed rate (module 6)."""
    denom = tpr + tnr - 1
    if denom <= 0:
        raise ValueError("judge is no better than chance")
    return min(1.0, max(0.0, (judge_pass_rate + tnr - 1) / denom))


def mcnemar_exact(fixed: int, broken: int) -> float:
    """Two-sided exact McNemar p-value from discordant pairs (module 4)."""
    n = fixed + broken
    if n == 0:
        return 1.0
    k = min(fixed, broken)
    p = sum(math.comb(n, i) for i in range(k + 1)) / 2 ** n
    return min(1.0, 2 * p)


def pass_hat_k(n: int, c: int, k: int) -> float:
    """Unbiased estimate that k random runs all pass, given c passes in n runs (tau-bench)."""
    if k > n:
        raise ValueError("k must be <= n")
    return math.comb(c, k) / math.comb(n, k)
