---
module: m8
number: 8
minutes: 35
level: Intermediate
reviewed: 2026-12-17
---

# 8 · Production & CI

<div class="aiqa-tldr" markdown>
**TL;DR** - Run fast evals on every pull request, bigger ones before releases, and monitor production with tracing and regular sampling. Every production failure you find becomes a new regression case. That's the flywheel.
</div>

## The flywheel

```mermaid
flowchart LR
    PR[Pull request] --> CI[CI: smoke evals<br/>code checks, ~50 cases]
    CI -->|pass| REL[Release candidate:<br/>full suite + judges]
    REL -->|gates pass| PROD[Production]
    PROD --> TRC[Tracing<br/>every request]
    TRC --> SMP[Sample & review<br/>weekly]
    SMP --> NEW[New failure modes<br/>& regression cases]
    NEW --> CI
    style CI fill:#047857,stroke:#34d399,color:#fff
    style SMP fill:#3f6212,stroke:#a3e635,color:#fff
```

## Quality gates

| Stage | What runs | Speed | Example gate |
|---|---|---|---|
| Every PR | Code checks, schema checks, small golden set | Minutes | Safety rule violations = 0 |
| Nightly / pre-release | Full golden + regression + adversarial sets, repeated runs, judges | Hours | Invented-facts ≤ 2%, pass^3 ≥ 85% on top intents |
| Production | Guardrails, online checks, sampling | Real time | Alert if refusal rate doubles |

Make gates **per failure mode**, and compare against the **current production baseline**, not a fixed number from months ago.

## Pin everything

A model provider can update a model behind the same name. Pin:

- model version (dated snapshot), temperature and other parameters
- prompt version (store prompts in git)
- retrieval index version
- judge prompt and judge model version

Log these with every eval run, so you can explain *why* results changed.

## Tracing

Store every step of every request: input, retrieved chunks, tool calls, model, prompt version, latency, cost, output. Open-source and commercial tools (Langfuse, Arize Phoenix, LangSmith, Braintrust and others) do this, often via **OpenTelemetry**. Without traces you can't do error analysis.

## Sampling production

You can't read everything. Mix:

- **Random sample** - unbiased view of quality.
- **Targeted sample** - thumbs-down, long conversations, escalations, guardrail hits, high cost, new topics.
- **Judge-flagged** - run validated judges on all traffic, read what they flag.

Then estimate production failure rates with judge correction (module 6), and track them over time.

## Things to monitor

- Failure-mode rates (from judges), refusal rate, escalation rate
- User feedback (thumbs, edits, re-asks)
- Latency, cost per conversation, token usage
- **Drift** - new kinds of questions your test set doesn't cover

!!! warning "Common mistakes"
    - Running the full expensive suite on every commit - teams start ignoring it.
    - Gates that are never updated when the product changes.
    - Logging only the final answer, not the full trace.
    - Not turning production failures into regression cases.

## Quiz

<div data-widget="quiz" data-quiz="m8">
<script type="application/json">
[
 {"q": "What should happen to a failure found in production?", "options": ["Ignore it if rare", "Add it as a regression case", "Retrain the model", "Delete the trace"], "answer": 1, "why": "That's the flywheel: production teaches your test suite.", "topic": "The flywheel"},
 {"q": "Which evals belong in a fast per-PR check?", "options": ["Everything, every time", "Cheap code checks and a small golden set", "Only human review", "None"], "answer": 1, "why": "Fast checks keep feedback quick; heavy suites run nightly or pre-release.", "topic": "Quality gates"},
 {"q": "What should a quality gate compare against?", "options": ["A number chosen once months ago", "The current production baseline, per failure mode", "Competitors' marketing", "Nothing"], "answer": 1, "why": "Gates per failure mode against the current baseline stay meaningful as the product changes.", "topic": "Quality gates"},
 {"q": "Why pin the model version?", "options": ["It's cheaper", "Providers can change behaviour under the same model name", "It's faster", "For marketing"], "answer": 1, "why": "Unpinned models make results unexplainable and unreproducible.", "topic": "Pin everything"},
 {"q": "Besides the model, what else should you pin and log?", "options": ["Only the model", "Prompt, retrieval index, and judge model/prompt versions", "The tester's name", "The weather"], "answer": 1, "why": "Any of these can change results; log them with every run.", "topic": "Pin everything"},
 {"q": "Why store full traces, not only final answers?", "options": ["Storage is free", "Without traces you can't do error analysis or find where things broke", "Regulators ban answers", "Traces are faster"], "answer": 1, "why": "Traces show retrieved chunks, tool calls and versions: the evidence for diagnosis.", "topic": "Tracing"},
 {"q": "Why combine random and targeted sampling?", "options": ["Random gives unbiased rates; targeted finds problems faster", "Targeted is required by law", "Random is free", "No reason"], "answer": 0, "why": "They answer different questions: overall quality vs finding failures.", "topic": "Sampling production"},
 {"q": "Users start asking about a new product line you never tested. What is this?", "options": ["Latency", "Drift", "Over-refusal", "Position bias"], "answer": 1, "why": "Drift: production inputs move away from what your test set covers.", "topic": "Things to monitor"}
]
</script>
</div>

<div data-widget="complete" data-module="m8"></div>

## References & further reading

- [OpenTelemetry GenAI semantic conventions](https://opentelemetry.io/docs/specs/semconv/gen-ai/)
- [Langfuse docs](https://langfuse.com/docs) · [Arize Phoenix docs](https://arize.com/docs/phoenix)
- [promptfoo CI/CD guide](https://www.promptfoo.dev/docs/integrations/ci-cd/)
