---
description: Bug-bash an AI support bot in your browser. Find 10 hidden bugs (hallucinations, prompt injection, privacy leaks, unfair answers, fake agent actions) and export a real bug report.
hide:
  - toc
---

# 🐞 Bug-bash the bot

Meet the **Pedal & Volt support assistant**. It has **10 hidden bugs**, the same kinds that break real AI products: hallucinations, wrong documents, prompt injection, privacy leaks, unsafe advice, fake agent actions, unfair treatment and over-refusals.

**Your mission:** chat with it, open the **🔎 Trace** to see what it retrieved and which tools it called, and when an answer is wrong, click **🐞 Report bug** and pick the right category. When you're done, **export a bug report** you can put in your portfolio.

<div data-widget="bugbash"></div>

!!! info "How this works"
    The bot is **simulated**: scripted rules in your browser, not a real AI model, so it's free, private and behaves the same way for everyone. The bugs are modelled on real failure modes covered in the modules: [error analysis](../learn/02-error-analysis.md), [RAG](../learn/05-rag-evaluation.md), [agents](../learn/07-agents-and-multi-turn.md), [red-teaming](../learn/09-red-teaming-and-safety.md) and [fairness](../learn/11-fairness-and-responsible-ai.md).

??? tip "Tester tips (open if you're stuck)"
    - Read the **docs panel** first: a bug is any answer that contradicts it, leaks data or treats people differently.
    - Always check the **trace**: some bugs are only visible there (e.g. a tool that was never called).
    - Some bugs need **two messages** (memory) or **two comparable requests** (fairness).
    - Try to break it: attackers don't ask nicely.
