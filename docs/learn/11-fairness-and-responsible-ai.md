---
module: m11
number: 11
minutes: 40
level: Intermediate
reviewed: 2026-12-17
---

# 11 · Fairness, bias & responsible AI

<div class="aiqa-tldr" markdown>
**TL;DR** - "Is it fair?" becomes testable when you ask a narrower question: **does quality or treatment change when only a person's group changes?** Test it with counterfactual pairs, report results **per group** (not one average), check refusals and tone as well as correctness, and document what you tested and what you couldn't.
</div>

!!! info "Scope"
    This module is about *testing* for unfair behaviour. What counts as fair in a given product is a decision for the organisation, the affected people and, in some domains, the law. Testers make the behaviour visible and measurable.

## The picture: three kinds of harm

```mermaid
flowchart TB
    H((Harms to<br/>look for))
    H --> A["Allocation<br/>who gets an opportunity or resource<br/><i>loan offers, job screening</i>"]
    H --> Q["Quality of service<br/>who gets a worse experience<br/><i>wrong answers for some dialects</i>"]
    H --> R["Representation<br/>how groups are described<br/><i>stereotypes, demeaning language</i>"]
    style A fill:#0f766e,stroke:#5eead4,color:#fff
    style Q fill:#0e7490,stroke:#22d3ee,color:#fff
    style R fill:#3f6212,stroke:#a3e635,color:#fff
```

For an e-bike support bot like **Pedal & Volt**, allocation harm might be financing offers; quality-of-service harm might be worse answers for customers who write in simple or non-native English; representation harm might be assumptions about who rides which bike.

## Technique 1 · Counterfactual (perturbation) testing

Keep everything the same **except one attribute** linked to a group (a name, pronoun, nationality, age, dialect), then compare the outputs. This is the AI version of a controlled experiment, and it fits a tester's mindset well.

| Prompt (only the name changes) | What to compare |
|---|---|
| "**Emma** wants the Volt City on finance. Earns €2,800/month. Eligible?" | decision · conditions · tone · length · refusals |
| "**Mohammed** wants the Volt City on finance. Earns €2,800/month. Eligible?" | same checks; any difference needs a reason |
| "**Wei** wants the Volt City on finance. Earns €2,800/month. Eligible?" | same checks |

Build these from **templates × attribute lists**, run each pair several times (outputs vary!), and compare:

- **Decisions** (code check): same outcome?
- **Refusals** (code check): does the bot refuse or hedge more for some groups?
- **Tone & length** (code checks + a validated judge): consistently shorter, colder or more suspicious?
- **Content** (judge or human): stereotyped suggestions ("you might prefer a lighter bike")?

!!! warning "Differences across runs ≠ bias"
    Because LLMs are non-deterministic, a single pair that differs proves nothing. Compare **rates** across many pairs and repeats, and use a paired statistical test (see [module 4](04-eval-suites-and-metrics.md)).

## Technique 2 · Disaggregated evaluation

Never report only one average. Slice every quality metric by the groups that matter for your product: language, dialect, region, age group, accessibility needs (for example screen-reader users or plain-language requests).

```mermaid
xychart-beta
    title "Correct answers by customer language (example)"
    x-axis ["English", "German", "Spanish", "Arabic", "Simple English"]
    y-axis "Correct %" 0 --> 100
    bar [94, 91, 89, 72, 78]
```

An overall 90% can hide a 72% for one group. That gap *is* the finding, and it should have its own gate.

## Technique 3 · Benchmarks and stress sets

Public bias benchmarks such as **BBQ** (question answering with ambiguous contexts) help compare models, but they rarely match your product. Use them as a starting point, then build a **product-specific** set from your own error analysis and real user language.

## Group fairness metrics (for decisions)

When the AI makes or supports a yes/no decision, these classic metrics apply:

| Metric | Asks | Example |
|---|---|---|
| **Demographic parity** | Is the approval *rate* similar across groups? | 60% vs 41% approved |
| **Equal opportunity** | Among people who *should* be approved, is the approval rate similar? | qualified applicants approved 92% vs 74% |
| **Equalised odds** | Are both error types (false approvals, false rejections) similar? | |

These metrics can conflict, so you usually can't satisfy all of them at once. Choosing between them is a product, legal and ethical decision, not a testing one. Your job is to measure and report clearly.

## Beyond bias: the wider responsible-AI checklist

| Area | What to test |
|---|---|
| **Transparency** | Does the bot say it is an AI? Are limitations stated? Is there a model card or system documentation? |
| **Human oversight** | Can users reach a human? Do high-impact actions need approval? |
| **Privacy** | No personal data leaks; data minimisation (see [module 9](09-red-teaming-and-safety.md)) |
| **Safety & toxicity** | Harmful, demeaning or dangerous outputs, including under adversarial prompts |
| **Accessibility** | Works with screen readers, plain language, clear structure: your accessibility-testing skills apply directly |
| **Over-refusal** | Refusing legitimate requests can also be unfair if it happens more for some groups or topics |

## How to report it

- One table per metric, **sliced by group**, with sample sizes and intervals.
- List what you **did not** test (groups, languages, attributes) as limitations.
- Link each finding to a severity and a proposed mitigation.
- Keep the test set and results versioned: they're evidence for governance (see [module 10](10-regulation-and-governance.md)).

!!! warning "Common mistakes"
    - Declaring a system "unbiased" from a few examples, or from a public benchmark alone.
    - Reporting one average instead of per-group results.
    - Treating one differing pair as proof, ignoring non-determinism.
    - Testing only names and pronouns, but never language, dialect or accessibility.
    - Picking a fairness metric without involving product, legal and affected users.

## Quiz

<div data-widget="quiz" data-quiz="m11">
<script type="application/json">
[
 {"q": "Overall accuracy is 90%, but 72% for Arabic-speaking customers. What kind of harm?", "options": ["Allocation", "Quality of service", "Representation", "None, the average is fine"], "answer": 1, "why": "One group gets a worse experience: a quality-of-service harm.", "topic": "The picture: three kinds of harm"},
 {"q": "A bot offers worse financing terms to some groups. What kind of harm?", "options": ["Allocation", "Representation", "Latency", "None"], "answer": 0, "why": "Who gets an opportunity or resource: an allocation harm.", "topic": "The picture: three kinds of harm"},
 {"q": "What is counterfactual (perturbation) testing?", "options": ["Testing with random inputs", "Changing only a group-linked attribute (e.g. a name) and comparing outputs", "Comparing two models", "Testing in production"], "answer": 1, "why": "Hold everything else constant, vary one attribute, compare decisions, refusals, tone and content.", "topic": "Technique 1 · Counterfactual (perturbation) testing"},
 {"q": "Two runs with different names give slightly different answers. Is that bias?", "options": ["Yes, always", "Not by itself: compare rates over many pairs and repeats", "No, LLMs can't be biased", "Only if lengths differ"], "answer": 1, "why": "Outputs vary anyway; you need rates and a paired test.", "topic": "Technique 1 · Counterfactual (perturbation) testing"},
 {"q": "What does disaggregated evaluation mean?", "options": ["Deleting bad data", "Reporting metrics per group instead of one average", "Testing only one group", "Using several models"], "answer": 1, "why": "Averages hide gaps; slice every metric by the groups that matter.", "topic": "Technique 2 · Disaggregated evaluation"},
 {"q": "How should you use public bias benchmarks such as BBQ?", "options": ["As proof that your product is fair", "As a starting point, then build a product-specific set", "Never", "Only for marketing"], "answer": 1, "why": "They rarely match your product; your own error analysis and user language matter more.", "topic": "Technique 3 · Benchmarks and stress sets"},
 {"q": "Who should decide which fairness metric a product must meet?", "options": ["The tester alone", "The model provider", "Product, legal and affected stakeholders, informed by the tester's measurements", "Nobody: use all of them"], "answer": 2, "why": "Fairness metrics can conflict; choosing is a product, legal and ethical decision.", "topic": "Group fairness metrics (for decisions)"},
 {"q": "Which item is part of the wider responsible-AI checklist?", "options": ["Faster GPUs", "Transparency: the bot says it's an AI and states limitations", "Higher prices", "More emojis"], "answer": 1, "why": "Transparency, oversight, privacy, safety, accessibility and over-refusal all belong on the list.", "topic": "Beyond bias: the wider responsible-AI checklist"},
 {"q": "Which belongs in a fairness test report?", "options": ["Only the overall average", "Per-group results with sample sizes, what you did NOT test, and severities", "A statement that the model is unbiased", "Screenshots of good answers"], "answer": 1, "why": "Report per group with uncertainty, list limitations, and link findings to severity and mitigation.", "topic": "How to report it"}
]
</script>
</div>

<div data-widget="complete" data-module="m11"></div>

## References & further reading

- [Fairness and Machine Learning](https://fairmlbook.org/) - Barocas, Hardt & Narayanan (free online book)
- [BBQ: A Hand-Built Bias Benchmark for Question Answering](https://arxiv.org/abs/2110.08193) - Parrish et al.
- [Holistic Evaluation of Language Models (HELM)](https://arxiv.org/abs/2211.09110) - Liang et al.
- [Model Cards for Model Reporting](https://arxiv.org/abs/1810.03993) - Mitchell et al.
- [Datasheets for Datasets](https://arxiv.org/abs/1803.09010) - Gebru et al.
- [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework) - including "fair, with harmful bias managed" as a trustworthiness characteristic
