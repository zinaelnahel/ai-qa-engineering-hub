# 🧪 Portfolio projects

!!! tip "Fastest start"
    Start from the [starter kit](../play/starter-kit.md) (one click with GitHub's *Use this template*): a complete offline eval project with three guided projects that become portfolio pieces.

Each project proves specific skills. Do 2-3 well rather than 10 half-finished.

| Project | Proves | Size |
|---|---|---|
| **Error analysis write-up** of a public chatbot or your own toy app: 100 traces, failure-mode taxonomy, counts, recommendations | Error analysis, communication | 1 weekend |
| **RAG eval suite**: small docs set, labelled relevant chunks, retrieval metrics + groundedness checks + unanswerable questions, in pytest with CI | RAG testing, automation | 1-2 weeks |
| **Validated LLM judge**: 150 human labels, train/dev/test split, TPR/TNR report, corrected pass-rate estimate | Judge alignment, statistics | 1 week |
| **Agent sandbox tests**: a tiny tool-using agent with end-state, tool-arg and trajectory checks, plus simulated users | Agent evaluation | 2 weeks |
| **Prompt-injection test set** for a RAG app, with defences and a before/after report | Security | 1 week |
| **Eval gate in CI**: GitHub Action that blocks a PR when a failure-mode rate regresses vs baseline | Engineering, CI | A few days |

## What reviewers look for

- A clear **README**: problem, approach, results, limitations.
- **Numbers with context** ("invented facts fell from 12% to 3% on 120 cases, p < 0.05").
- **Pinned versions** and reproducible scripts.
- Honest **limitations** - this signals seniority.
