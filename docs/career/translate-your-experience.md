---
description: How QA engineers can present their experience for AI QA roles - CV bullet rewrites, LinkedIn headline formulas and how to answer "you've never tested AI".
---

# 🔁 Translate your QA experience

Hiring managers for AI QA roles look for two things: **testing judgement** (you have it) and **evidence you can apply it to AI** (you build it). This page helps you show both, honestly.

!!! warning "Golden rule: never claim AI work you haven't done"
    Rewrite the *framing* of real experience, and back every AI claim with something you actually built, even a small practice project. Interviewers will ask for details.

## CV bullets: before → after

| Generic QA bullet | Stronger, AI-relevant version (only if true) |
|---|---|
| Wrote and executed test cases for web features | Designed risk-based test suites and defined pass/fail acceptance criteria, now applied to LLM output rubrics in [project] |
| Maintained a regression suite of 1,200 automated tests | Owned a 1,200-test regression suite in CI with quality gates; built an LLM eval suite with per-failure-mode gates in [project] |
| Performed exploratory testing | Led exploratory testing sessions and root-cause analysis; applied the same approach to error analysis of 100+ chatbot traces |
| Reduced flaky tests | Cut flaky failures by 40% through statistical repeat runs and quarantine rules, the same techniques used for non-deterministic LLM evals |
| Did security testing | Ran security and abuse-case testing; built a 50-case prompt-injection test set aligned with the OWASP Top 10 for LLMs |

**Pattern:** *verb + what you did + measurable result + how it transfers to AI (with proof).*

## Keywords worth having (where true)

`LLM evaluation` · `evals` · `error analysis` · `LLM-as-a-judge` · `RAG testing` · `agent testing` · `prompt injection` · `red teaming` · `pytest` · `CI/CD quality gates` · `tracing / observability` · `EU AI Act` · `ISTQB CT-AI`

## LinkedIn headline formulas

- *Senior QA Engineer → AI QA | LLM evals, RAG & agent testing | Test automation*
- *QA Engineer building quality gates for AI | Evals · Red-teaming · Python*
- *SDET | AI quality & LLM evaluation | ISTQB CT-AI*

Keep it specific: tools and topics beat adjectives like "passionate".

## The question you will get: "You haven't tested AI in production, have you?"

A strong answer has three parts:

1. **Own it briefly:** "Not in production yet."
2. **Bridge:** "But AI QA is mostly the testing discipline I've practised for N years: finding failure modes, writing clear pass/fail criteria, regression gates, risk-based prioritisation."
3. **Proof:** "To apply it to AI, I built [project]: I analysed 100 traces, found 4 failure modes, validated an LLM judge against my labels (TPR 0.93, TNR 0.88) and gated it in CI. Happy to walk you through it."

Practise it out loud in the [interview simulator](interview-simulator.md) (topic: *Your QA background*).

## Your elevator pitch (fill in)

> "I'm a **[role]** with **[N] years** in **[domain]**. I'm moving into AI quality because **[reason]**. Recently I **[project + result]**. I'm looking for a team where I can **[what you want to own]**."
