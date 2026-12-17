# What is AI QA engineering?

<div class="aiqa-tldr" markdown>
**TL;DR** - AI QA engineers make sure AI features are reliable, safe and actually useful. They find how the system fails, turn that into measurable checks ("evals"), and keep those checks running as the product changes.
</div>

## Classic QA vs AI QA

| | Classic software QA | AI QA |
|---|---|---|
| Expected result | One correct output | Many acceptable outputs |
| Same input, same output? | Yes | Not guaranteed - even at temperature 0 |
| Failure looks like | Crash, error, wrong value | Fluent, confident, **wrong** answer |
| Main tools | Unit / API / UI tests | Code checks **plus** human review, LLM judges, statistics |
| "Done" means | All tests pass | Failure rates are known, low enough, and monitored |
| Test data | Written up front | Discovered by reading real traces |

The good news: **your QA instincts transfer**. Test design, boundary cases, regression suites, risk-based prioritisation and a nose for "this looks fine but isn't" are exactly what AI teams lack.

## What the job involves

```mermaid
mindmap
  root((AI QA<br/>engineer))
    Find failures
      Read traces
      Error analysis
      Exploratory testing
    Measure
      Rubrics
      Code checks
      LLM judges
      Statistics
    Automate
      Eval suites in CI
      Regression cases
      Quality gates
    Protect
      Red-teaming
      Prompt injection tests
      Guardrails
      Fairness & bias
    Monitor
      Tracing
      Sampling production
      Drift and cost
    Govern
      EU AI Act
      Documentation
      Risk management
```

## Skills to build

- **Testing fundamentals** - test design techniques, risk-based testing (ISTQB vocabulary helps).
- **LLM basics** - prompts, tokens, temperature, context windows, RAG, tool calling, agents.
- **Evals** - error analysis, rubrics, metrics, LLM-as-a-judge and how to validate it.
- **Python** - most eval tooling is Python (pytest, notebooks, eval frameworks).
- **Statistics, lightly** - agreement (kappa), confidence intervals, paired comparisons.
- **Security** - OWASP Top 10 for LLM applications, prompt injection, data leakage.
- **Communication** - explaining "the model is 92% reliable on this, here's what that means" to product people.

## Job titles you will see

AI QA Engineer · AI Quality Engineer · LLM Evaluation Engineer · AI Test Automation Engineer · Applied AI Engineer (evals) · AI Red Teamer · Responsible AI Specialist · AI Governance Analyst · Forward Deployed Engineer (evals-heavy)

[Continue to the learning path :material-arrow-right:](learning-path.md){ .md-button .md-button--primary }
