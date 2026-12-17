---
hide:
  - navigation
  - toc
---

<div class="aiqa-hero" markdown>

# Learn to test AI like a pro 🧪

AI apps fail in ways normal software never does: confident wrong answers, invented policies, agents that "complete" tasks they never did. This hub teaches you how to **find, measure and fix** those failures - with plain explanations, interactive visuals and news that updates every day.

[Start learning :material-rocket-launch:](start/index.md){ .md-button .md-button--primary }
[Play a game :material-gamepad-variant:](play/spot-the-failure.md){ .md-button }
[Today's news :material-newspaper:](news/index.md){ .md-button }

</div>

## What you will learn

<div class="aiqa-cards">
  <a class="aiqa-tile" href="learn/01-why-ai-is-hard-to-test/"><span class="emoji-big">🎲</span><strong>Why AI is hard to test</strong><span class="aiqa-muted">Many right answers, silent failures, randomness</span></a>
  <a class="aiqa-tile" href="learn/02-error-analysis/"><span class="emoji-big">🔍</span><strong>Error analysis</strong><span class="aiqa-muted">Read traces, name failure modes, count them</span></a>
  <a class="aiqa-tile" href="learn/03-rubrics-and-agreement/"><span class="emoji-big">📏</span><strong>Rubrics & agreement</strong><span class="aiqa-muted">Write rules two people apply the same way</span></a>
  <a class="aiqa-tile" href="learn/04-eval-suites-and-metrics/"><span class="emoji-big">🧰</span><strong>Eval suites & metrics</strong><span class="aiqa-muted">Code checks, pass^k, honest comparisons</span></a>
  <a class="aiqa-tile" href="learn/05-rag-evaluation/"><span class="emoji-big">📚</span><strong>Testing RAG</strong><span class="aiqa-muted">Retrieval metrics and groundedness</span></a>
  <a class="aiqa-tile" href="learn/06-llm-judges/"><span class="emoji-big">⚖️</span><strong>LLM judges you can trust</strong><span class="aiqa-muted">Build, align and monitor a judge</span></a>
  <a class="aiqa-tile" href="learn/07-agents-and-multi-turn/"><span class="emoji-big">🤖</span><strong>Agents & multi-turn</strong><span class="aiqa-muted">Tool calls, trajectories, conversations</span></a>
  <a class="aiqa-tile" href="learn/08-production-and-ci/"><span class="emoji-big">🚦</span><strong>Production & CI</strong><span class="aiqa-muted">Gates, tracing, sampling, monitoring</span></a>
  <a class="aiqa-tile" href="learn/09-red-teaming-and-safety/"><span class="emoji-big">🛡️</span><strong>Red-teaming & safety</strong><span class="aiqa-muted">Prompt injection, jailbreaks, guardrails</span></a>
  <a class="aiqa-tile" href="learn/10-regulation-and-governance/"><span class="emoji-big">🏛️</span><strong>Regulation & governance</strong><span class="aiqa-muted">EU AI Act, NIST AI RMF, ISO/IEC 42001</span></a>
</div>

## The eval loop in one picture

```mermaid
flowchart LR
    A[Collect realistic<br/>questions] --> B[Run the app &<br/>save full traces]
    B --> C[Read traces &<br/>label failures]
    C --> D[Group into<br/>failure modes]
    D --> E[Write a rubric &<br/>check agreement]
    E --> F[Automate: code checks<br/>+ validated judges]
    F --> G[Gate in CI &<br/>monitor production]
    G --> H[Fix one thing,<br/>re-run, compare]
    H --> B
    style C fill:#ffc107,color:#311b92
    style F fill:#7e57c2,color:#fff
```

Everything on this site is one part of that loop. If you only remember one thing: **look at your data before you write metrics.**

## Your progress

<div data-widget="progress" data-base="learn/"></div>

## Fresh from the AI QA world

<div data-widget="news" data-limit="6"></div>

[See all news :material-arrow-right:](news/index.md){ .md-button }

!!! tip "How this site stays current"
    A Python job runs **every day**. It collects new research papers, eval-tool releases and articles from trusted sources, filters them for relevance to AI quality, and republishes this site automatically. See [About](about.md) for how it works.
