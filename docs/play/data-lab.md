---
description: Upload your own LLM eval results (CSV) and get pass rates with confidence intervals, failure-mode Pareto, per-group gaps, LLM-judge TPR/TNR and reviewer agreement, all in your browser.
---

# 📊 Eval data lab

Bring your own eval results and get the analysis a senior AI QA engineer would do, in seconds: **pass rate with confidence interval, failure-mode Pareto, per-group gaps, judge alignment (TPR/TNR) and reviewer agreement (kappa)**. Then download a Markdown report for your README or pull request.

<div data-widget="datalab"></div>

## What your CSV can contain

One row per test case. Only the **human label** column is required; everything else unlocks more analysis.

| Column (any name) | Example values | Unlocks |
|---|---|---|
| Human label **(required)** | `pass` / `fail`, `1` / `0`, `yes` / `no` | Pass rate + 95% confidence interval |
| Failure mode | `invented_fact`, `wrong_product` | Failure-mode Pareto ([module 2](../learn/02-error-analysis.md)) |
| Group / slice | `English`, `Simple English` | Per-group results and gap detection ([module 11](../learn/11-fairness-and-responsible-ai.md)) |
| Judge label | `pass` / `fail` from your LLM judge | TPR, TNR and a corrected estimate ([module 6](../learn/06-llm-judges.md)) |
| Second reviewer | another person's `pass` / `fail` | Cohen's kappa ([module 3](../learn/03-rubrics-and-agreement.md)) |

!!! info "Privacy"
    Files are read with your browser's FileReader and analysed locally. Nothing is uploaded anywhere.

??? note "How the numbers are calculated"
    - **Confidence intervals** use the Wilson score interval (95%), which behaves well for small samples and rates near 0 or 100%.
    - **Gap detection** flags a group (n ≥ 10) when its whole interval lies below the overall pass rate.
    - **Corrected estimate** for a judge: θ = (p_judge + TNR − 1) / (TPR + TNR − 1).
    - **Kappa** is Cohen's kappa for two raters on binary labels.
