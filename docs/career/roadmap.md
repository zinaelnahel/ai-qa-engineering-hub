---
description: A 90-day roadmap for QA engineers moving into AI QA - the roles, what each does, keywords in job ads and a week-by-week plan.
---

# 🗺️ From QA to AI QA in 90 days

A realistic plan for a working QA engineer with 5-8 hours a week. Adjust the pace, but keep the order: **understand → practise → prove**.

```mermaid
flowchart LR
    A["Days 1-30<br/>Understand"] --> B["Days 31-60<br/>Practise"] --> C["Days 61-90<br/>Prove & apply"]
    A -.- A1[Modules 1-5<br/>skills check]
    B -.- B1[Modules 6-10<br/>build an eval suite]
    C -.- C1[Portfolio project<br/>CV, mock interviews]
    style A fill:#0f766e,stroke:#5eead4,color:#fff
    style B fill:#0e7490,stroke:#22d3ee,color:#fff
    style C fill:#3f6212,stroke:#a3e635,color:#fff
```

## Roles you can aim for

| Role (common titles) | What you'd do | Typical keywords in job ads |
|---|---|---|
| **AI QA Engineer** / AI Quality Engineer | Test AI features end to end, build eval suites, own quality gates | LLM testing, evals, test automation, Python, RAG |
| **LLM Evaluation Engineer** | Design datasets, metrics and judges; statistics on results | evaluation, LLM-as-a-judge, metrics, benchmarks |
| **AI Test Automation Engineer** | Automate evals in CI, tracing, tooling | pytest, CI/CD, promptfoo, DeepEval, observability |
| **AI Red Teamer** / AI Security Tester | Attack AI systems: prompt injection, data leakage, jailbreaks | red teaming, OWASP LLM, adversarial testing |
| **Responsible AI / AI Governance Analyst** | Fairness and bias testing, risk assessments, documentation, compliance evidence | responsible AI, fairness, bias, EU AI Act, NIST AI RMF, ISO/IEC 42001 |

!!! tip "Search tip"
    Many roles don't say "QA". Search job boards for **"LLM evaluation"**, **"evals"**, **"AI quality"**, **"red teaming"** and **"Applied AI engineer evaluation"** as well as "AI QA".

## Days 1-30: understand

| Week | Do this | Done when… |
|---|---|---|
| 1 | Take the [skills self-check](skills-check.md). Read modules [1](../learn/01-why-ai-is-hard-to-test.md) and [2](../learn/02-error-analysis.md). | You can explain why one passing run proves little. |
| 2 | Pick any chatbot you can use. Read 30 of its answers and write open notes. Play [Spot the failure](../play/spot-the-failure.md). | You have a list of 3-5 named failure modes. |
| 3 | Modules [3](../learn/03-rubrics-and-agreement.md) and [4](../learn/04-eval-suites-and-metrics.md). Write a binary rubric for your top failure mode. | A friend labels 20 answers with your rubric and you compute kappa. |
| 4 | Module [5](../learn/05-rag-evaluation.md). Learn enough Python to run pytest and read a CSV. | You can explain retrieval vs generation failures. |

## Days 31-60: practise

| Week | Do this | Done when… |
|---|---|---|
| 5 | Build a tiny RAG app over 10-20 documents (a tutorial is fine). | It answers questions from your documents. |
| 6 | Module [6](../learn/06-llm-judges.md). Write one LLM judge and check it against 30+ of your own labels. | You can report its TPR and TNR. |
| 7 | Modules [7](../learn/07-agents-and-multi-turn.md) and [8](../learn/08-production-and-ci.md). Put your evals in a GitHub Action. | A pull request shows pass/fail per failure mode. |
| 8 | Modules [9](../learn/09-red-teaming-and-safety.md), [10](../learn/10-regulation-and-governance.md) and [11](../learn/11-fairness-and-responsible-ai.md). Add 15 prompt-injection cases and 10 counterfactual pairs. | Your gate blocks a deliberately vulnerable prompt. |

## Days 61-90: prove & apply

| Week | Do this | Done when… |
|---|---|---|
| 9 | Polish one [portfolio project](projects.md): README with results, limitations and pinned versions. | A stranger understands it in 2 minutes. |
| 10 | [Rewrite your CV and LinkedIn](translate-your-experience.md). | Each AI claim is backed by a project link. |
| 11 | Two full rounds in the [interview simulator](interview-simulator.md); drill weak topics. | You score 80%+ on a mixed round. |
| 12 | Apply, share what you built on LinkedIn, keep the news habit (10 min a day on the [news page](../news/index.md)). | 🎉 |

!!! info "Optional: certification"
    The ISTQB® Certified Tester AI Testing (CT-AI) certificate is recognised by many QA employers. It complements, but does not replace, hands-on eval experience. Its sister site [CT-AI Quest](https://ct-ai-study-desk.vercel.app/) helps you prepare for free.
