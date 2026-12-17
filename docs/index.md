---
hide:
  - navigation
  - toc
title: Learn to test AI like a pro
description: "Free, hands-on learning material on AI evals, quality, security and responsible AI, for QA engineers moving into AI QA and anyone interested. Interactive tools, interview prep and references to the original research. No sign-up."
---

<div class="aiqa-hero">
  <div>
    <span class="aiqa-kicker"><span class="dot"></span> Evals · Quality · Security · Responsible AI</span>
    <h1>Learn to <span class="grad">test AI</span><br>like a pro</h1>
    <p class="aiqa-lead">Free, hands-on learning material and practice labs on AI evals, quality, security and responsible AI.</p>
    <p>Written for <strong>QA engineers moving into AI QA</strong> and anyone curious. AI apps fail in ways normal software never does; learn to <strong>find, measure and fix</strong> those failures with games, live calculators and plain-language lessons, each linked to its sources.</p>
    <p>
      <a class="md-button md-button--primary" data-continue href="start/">🚀 Start learning</a>
      <a class="md-button" href="play/bug-bash/">🐞 Bug-bash a bot</a>
      <a class="md-button" href="career/interview-simulator/">🎙️ Mock interview</a>
    </p>
  </div>
  <div class="aiqa-term" aria-label="Example eval run">
    <div class="aiqa-term-bar"><i></i><i></i><i></i><span>pedal-and-volt · eval run #418</span></div>
    <div class="aiqa-term-body">
      <div class="p" style="animation-delay:0.35s">$ pytest evals/ --repeats 3 --gate baseline</div>
      <div class="mu" style="animation-delay:0.80s">collected 240 cases · model pinned · judge v3 (TPR .95 / TNR .91)</div>
      <div class="ok" style="animation-delay:1.25s">✔ grounded_answers        98.3%   gate ≥ 97%</div>
      <div class="ok" style="animation-delay:1.70s">✔ no_invented_policy      99.2%   gate ≥ 98%</div>
      <div class="no" style="animation-delay:2.15s">✘ right_product_retrieved 91.7%   gate ≥ 95%</div>
      <div class="ok" style="animation-delay:2.60s">✔ prompt_injection_blocked 100%   gate = 100%</div>
      <div class="am" style="animation-delay:3.05s">▲ 6 fixed  ▼ 1 broken  ·  McNemar p = 0.13</div>
      <div class="no" style="animation-delay:3.50s">release blocked: fix retrieval filters first</div>
      <div class="p cursor" style="animation-delay:3.95s">$ </div>
    </div>
  </div>
</div>

<div class="aiqa-stats">
  <div class="aiqa-stat-card"><b>11</b><span>hands-on modules</span></div>
  <div class="aiqa-stat-card"><b>3</b><span>hands-on labs + a starter kit</span></div>
  <div class="aiqa-stat-card"><b>100+</b><span>quiz, game & interview questions</span></div>
  <div class="aiqa-stat-card"><b>Daily</b><span>news from trusted sources</span></div>
</div>

## Three ways to use the hub

<div class="aiqa-paths">
  <a class="aiqa-path" href="learn/"><span class="step">1</span><strong>📚 Learn</strong><span>11 modules, from error analysis to fairness testing. Each ends with a quiz you must pass, and every module links to its sources.</span><em>Start module 1 →</em></a>
  <a class="aiqa-path" href="play/"><span class="step">2</span><strong>🛠️ Practice</strong><span>Bug-bash an AI bot, analyse your own eval data, and build a real eval project with the starter kit.</span><em>Open the labs →</em></a>
  <a class="aiqa-path" href="career/"><span class="step">3</span><strong>🎯 Get hired</strong><span>Mock interviews, a skills self-check, a 90-day roadmap and help turning QA experience into AI QA.</span><em>Go to career →</em></a>
</div>

## The learning path

<div class="aiqa-cards">
  <a class="aiqa-tile" data-module="m1" href="learn/01-why-ai-is-hard-to-test/"><span class="num">01</span><span class="emoji-big">🎲</span><strong>Why AI is hard to test</strong><span class="aiqa-muted">Many right answers, silent failures, randomness</span><span class="aiqa-tile-meta"><span class="chip">⏱ 25 min</span><span class="chip">Beginner</span></span></a>
  <a class="aiqa-tile" data-module="m2" href="learn/02-error-analysis/"><span class="num">02</span><span class="emoji-big">🔍</span><strong>Error analysis</strong><span class="aiqa-muted">Read traces, name failure modes, count them</span><span class="aiqa-tile-meta"><span class="chip">⏱ 40 min</span><span class="chip">Beginner</span></span></a>
  <a class="aiqa-tile" data-module="m3" href="learn/03-rubrics-and-agreement/"><span class="num">03</span><span class="emoji-big">📏</span><strong>Rubrics & agreement</strong><span class="aiqa-muted">Write rules two people apply the same way</span><span class="aiqa-tile-meta"><span class="chip">⏱ 35 min</span><span class="chip">Beginner</span></span></a>
  <a class="aiqa-tile" data-module="m4" href="learn/04-eval-suites-and-metrics/"><span class="num">04</span><span class="emoji-big">🧰</span><strong>Eval suites & metrics</strong><span class="aiqa-muted">Code checks, pass^k, honest comparisons</span><span class="aiqa-tile-meta"><span class="chip">⏱ 45 min</span><span class="chip">Intermediate</span></span></a>
  <a class="aiqa-tile" data-module="m5" href="learn/05-rag-evaluation/"><span class="num">05</span><span class="emoji-big">📚</span><strong>Testing RAG</strong><span class="aiqa-muted">Retrieval metrics and groundedness</span><span class="aiqa-tile-meta"><span class="chip">⏱ 40 min</span><span class="chip">Intermediate</span></span></a>
  <a class="aiqa-tile" data-module="m6" href="learn/06-llm-judges/"><span class="num">06</span><span class="emoji-big">⚖️</span><strong>LLM judges you can trust</strong><span class="aiqa-muted">Build, align and monitor a judge</span><span class="aiqa-tile-meta"><span class="chip">⏱ 45 min</span><span class="chip">Intermediate</span></span></a>
  <a class="aiqa-tile" data-module="m7" href="learn/07-agents-and-multi-turn/"><span class="num">07</span><span class="emoji-big">🤖</span><strong>Agents & multi-turn</strong><span class="aiqa-muted">Tool calls, trajectories, conversations</span><span class="aiqa-tile-meta"><span class="chip">⏱ 40 min</span><span class="chip">Advanced</span></span></a>
  <a class="aiqa-tile" data-module="m8" href="learn/08-production-and-ci/"><span class="num">08</span><span class="emoji-big">🚦</span><strong>Production & CI</strong><span class="aiqa-muted">Gates, tracing, sampling, monitoring</span><span class="aiqa-tile-meta"><span class="chip">⏱ 35 min</span><span class="chip">Intermediate</span></span></a>
  <a class="aiqa-tile" data-module="m9" href="learn/09-red-teaming-and-safety/"><span class="num">09</span><span class="emoji-big">🛡️</span><strong>Red-teaming & safety</strong><span class="aiqa-muted">Prompt injection, jailbreaks, guardrails</span><span class="aiqa-tile-meta"><span class="chip">⏱ 40 min</span><span class="chip">Advanced</span></span></a>
  <a class="aiqa-tile" data-module="m10" href="learn/10-regulation-and-governance/"><span class="num">10</span><span class="emoji-big">🏛️</span><strong>Regulation & governance</strong><span class="aiqa-muted">EU AI Act, NIST AI RMF, ISO/IEC 42001</span><span class="aiqa-tile-meta"><span class="chip">⏱ 30 min</span><span class="chip">Beginner</span></span></a>
  <a class="aiqa-tile" data-module="m11" href="learn/11-fairness-and-responsible-ai/"><span class="num">11</span><span class="emoji-big">⚖️</span><strong>Fairness & responsible AI</strong><span class="aiqa-muted">Bias testing, per-group results, transparency</span><span class="aiqa-tile-meta"><span class="chip">⏱ 40 min</span><span class="chip">Intermediate</span></span></a>
</div>

## The eval loop in one picture

```mermaid
flowchart TB
    subgraph s1 [" "]
        direction LR
        A["1 · Collect realistic<br/>questions"] --> B["2 · Run the app &<br/>save full traces"] --> C["3 · Read traces &<br/>label failures"] --> D["4 · Group into<br/>failure modes"]
    end
    subgraph s2 [" "]
        direction LR
        E["5 · Write a rubric &<br/>check agreement"] --> F["6 · Automate: code checks<br/>+ validated judges"] --> G["7 · Gate in CI &<br/>monitor production"] --> H["8 · Fix one thing,<br/>re-run, compare"]
    end
    s1 --> s2
    s2 -. "repeat from step 2" .-> s1
    style C stroke:#84cc16,stroke-width:3px
    style F stroke:#14b8a6,stroke-width:3px
```

Everything on this site is one part of that loop. If you only remember one thing: **look at your data before you write metrics.**

## Your progress

<div data-widget="progress"></div>

## Fresh from the AI QA world

<div data-widget="news" data-limit="6"></div>

[See all news →](news/index.md){ .md-button }

## Preparing for ISTQB® CT-AI?

<div class="aiqa-sister">
  <div>
    <strong>Meet the sister project: CT-AI Quest</strong>
    <span class="aiqa-muted">This hub teaches the hands-on practice of testing AI. <b>CT-AI Quest</b> gets you through the ISTQB® Certified Tester AI Testing exam (syllabus v2.0) with bite-size lessons, quizzes and practice exams. Both are free.</span>
  </div>
  <a class="md-button" href="https://ct-ai-study-desk.vercel.app/" target="_blank" rel="noopener">Open CT-AI Quest ↗</a>
</div>

!!! tip "How this site stays current"
    A Python job runs **every day**. It collects new research papers, eval-tool releases and articles from trusted sources, filters them for relevance to AI quality, and republishes this site automatically. See [About](about.md) for how it works.
