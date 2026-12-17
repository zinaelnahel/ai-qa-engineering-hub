---
description: Download a complete, offline LLM evaluation starter project (RAG bot, agent, golden set, metrics, judge alignment, CI gates) with three guided portfolio projects.
---

# 🧰 Starter kit & guided projects

Reading about evals is step one. **Building an eval project you can show** is what gets you hired. This starter kit is a small but complete Python project that runs in two minutes, **with no API keys**, and grows into a portfolio piece through three guided projects.

<p><a class="md-button md-button--primary" href="https://github.com/zinaelnahel/ai-qa-eval-starter/generate" target="_blank" rel="noopener">⭐ Use this template on GitHub</a>
<a class="md-button" href="../../assets/ai-qa-eval-starter.zip" download>⬇ Download (.zip)</a>
<a class="md-button" href="https://github.com/zinaelnahel/ai-qa-eval-starter" target="_blank" rel="noopener">View the repo ↗</a></p>

**Use this template** creates your own copy of the project on GitHub in one click, with the CI workflow ready to run. Prefer to start offline? Download the zip.

```mermaid
flowchart LR
    G[golden.jsonl<br/>20 cases] --> B[bot.py<br/>retrieve → generate]
    B --> C[checks.py<br/>correct · forbidden ·<br/>grounded · abstains]
    C --> M["metrics.py<br/>hit@k · MRR · CI"]
    J[judge.py +<br/>human_labels.csv] --> M
    M --> GT{gates.json}
    GT -->|pass| R[reports/report.md]
    GT -->|fail| X[CI blocks the merge]
    style GT fill:#3f6212,stroke:#a3e635,color:#fff
    style B fill:#0f766e,stroke:#5eead4,color:#fff
```

## What's inside

| Piece | What it teaches |
|---|---|
| Mock RAG bot with traces and pinned versions | Retrieval vs generation failures, reproducibility ([modules 5](../learn/05-rag-evaluation.md), [8](../learn/08-production-and-ci.md)) |
| Golden set with slices (standard, informal, synonym, unanswerable) | Dataset design and disaggregated results ([module 4](../learn/04-eval-suites-and-metrics.md)) |
| Code checks + metrics library (hit@k, MRR, Wilson CI, kappa, TPR/TNR, McNemar, pass^k) | The statistics behind every claim |
| A deliberately weak judge + human labels | Judge validation ([module 6](../learn/06-llm-judges.md)) |
| A returns agent with a fake shop | End-state testing ([module 7](../learn/07-agents-and-multi-turn.md)) |
| pytest quality gates + GitHub Actions workflow | Evals in CI ([module 8](../learn/08-production-and-ci.md)) |

It ships with **realistic bugs** (a wrong-fact answer, a retrieval miss, a judge that trusts confident wrong answers, an agent that fakes success), tracked as known issues so you can find, fix and prove each one.

## Quick start

```bash
git clone https://github.com/<you>/<your-copy>.git && cd <your-copy>   # or: unzip ai-qa-eval-starter.zip
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
pytest -q                 # 26 passed, 4 xfailed (the known issues)
python run_evals.py       # writes reports/report.md
```

## The three guided projects

<div class="aiqa-cards">
  <div class="aiqa-tile"><span class="emoji-big">📚</span><strong>1 · Make the RAG bot pass its golden set</strong><span class="aiqa-muted">Error analysis on failing cases, fix retrieval, add 10 cases, raise the gates.</span><span class="aiqa-tile-meta"><span class="chip">~1 weekend</span></span></div>
  <div class="aiqa-tile"><span class="emoji-big">⚖️</span><strong>2 · Build a judge you can trust</strong><span class="aiqa-muted">Label more data, split dev/test, reach TPR and TNR ≥ 0.85 on held-out rows.</span><span class="aiqa-tile-meta"><span class="chip">~1 week</span></span></div>
  <div class="aiqa-tile"><span class="emoji-big">🤖</span><strong>3 · Test the agent by its end state</strong><span class="aiqa-muted">Fix the fake-success bug, add eligibility, security and trajectory tests.</span><span class="aiqa-tile-meta"><span class="chip">~1 weekend</span></span></div>
</div>

Full instructions, with "done when" criteria, are in the kit's `README.md`. Stretch goals include plugging in a real model and reporting **pass^k**, and adding **counterfactual fairness pairs**.

!!! tip "Turn it into a portfolio piece"
    Create your copy with **Use this template**, or push the zip to your own GitHub. The included workflow runs your gates and posts the eval report on every push. In your README, show **what you found, what you fixed, before/after numbers and remaining limitations**. Reviewers look for exactly that. See also [portfolio project ideas](../career/projects.md) and [translating your experience](../career/translate-your-experience.md).
