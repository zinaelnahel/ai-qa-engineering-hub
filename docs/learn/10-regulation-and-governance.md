---
module: m10
number: 10
minutes: 30
level: Beginner
reviewed: 2026-12-18
---

# 10 · Regulation & governance

<div class="aiqa-tldr" markdown>
**TL;DR** - Laws and standards increasingly ask companies to *prove* their AI is accurate, robust and monitored. AI QA engineers produce that proof: documented tests, metrics, risk logs and monitoring. Know the EU AI Act's risk levels, the NIST AI RMF functions and ISO/IEC 42001.
</div>

!!! info "Not legal advice"
    Rules and deadlines change. Always check the official texts and your legal team. The [news page](../news/index.md) tracks updates.

## EU AI Act - risk-based pyramid

```mermaid
flowchart TB
    U["🚫 Unacceptable risk - banned<br/>e.g. social scoring, manipulative AI"]
    H["⚠️ High risk - strict requirements<br/>e.g. hiring, credit scoring, critical infrastructure, medical devices"]
    L["ℹ️ Transparency obligations<br/>e.g. chatbots must say they're AI, label deepfakes"]
    M["✅ Minimal risk - no new obligations<br/>e.g. spam filters, game AI"]
    U --- H --- L --- M
    style U fill:#c62828,color:#fff
    style H fill:#ef6c00,color:#fff
    style L fill:#3f6212,stroke:#a3e635,color:#fff
    style M fill:#047857,stroke:#34d399,color:#fff
```

!!! note "When it applies (as of December 2026)"
    The Act entered into force on 1 August 2024 and applies in stages. The [Digital Omnibus on AI](https://digital-strategy.ec.europa.eu/en/faqs/digital-package), in force since 27 July 2026, moved the high-risk deadlines ([summary](https://www.whitecase.com/insight-alert/eu-ai-omnibus-enters-force-amending-ai-act)):

    | Date | What applies |
    |---|---|
    | 2 Feb 2025 | Banned (unacceptable-risk) practices; AI literacy |
    | 2 Aug 2025 | Obligations for general-purpose AI models |
    | 2 Aug 2026 | Transparency duties (e.g. telling users they're talking to an AI); providers of existing generative systems had until 2 Dec 2026 for content marking |
    | 2 Dec 2027 | High-risk systems listed in Annex III (e.g. hiring, credit scoring) |
    | 2 Aug 2028 | High-risk AI inside regulated products (Annex I, e.g. medical devices) |

    The Omnibus also added a new ban on certain harmful generative-AI practices. Dates can still change: check the official text.

There are separate obligations for providers of **general-purpose AI models** (documentation, copyright policy, and for the most capable models, evaluations and adversarial testing).

## Where QA fits in high-risk requirements

| Requirement (high-risk systems) | What QA delivers |
|---|---|
| Risk management system | Failure-mode catalogue, severity ratings, mitigations |
| Data and data governance | Test data documentation, coverage, bias checks |
| Technical documentation | Eval design, metrics, results, versions |
| Record-keeping (logging) | Tracing, audit logs |
| Human oversight | Tests that the human-review steps actually work |
| Accuracy, robustness, cybersecurity | Accuracy metrics, robustness and adversarial test results |
| Post-market monitoring | Production sampling, drift monitoring, incident tracking |

## NIST AI Risk Management Framework

Four functions, voluntary but widely used:

```mermaid
flowchart LR
    G((GOVERN<br/>culture, roles,<br/>policies)) --> MAP[MAP<br/>context &<br/>risks]
    MAP --> MEA[MEASURE<br/>test, evaluate,<br/>track]
    MEA --> MAN[MANAGE<br/>prioritise &<br/>respond]
    MAN --> MAP
```

**MEASURE** is basically everything in modules 2-9. NIST also publishes a Generative AI Profile with risks specific to LLMs.

## ISO/IEC 42001

An international **management system standard** for AI - like ISO 27001 for security, but for AI. Companies can be certified. It requires processes for risk assessment, impact assessment, lifecycle controls and continual improvement - again, evals and monitoring are the evidence.

## Practical takeaway for testers

- Keep an **eval report** per release: what was tested, versions, results per failure mode, known limitations.
- Keep a **risk register** linking failure modes → severity → tests → mitigations.
- Make it **reproducible**: pinned versions, stored datasets, scripts in git.

## Quiz

<div data-widget="quiz" data-quiz="m10">
<script type="application/json">
[
 {"q": "Under the EU AI Act, an AI used to screen job applicants is usually…", "options": ["Minimal risk", "High risk", "Banned", "Not covered"], "answer": 1, "why": "Employment and recruitment uses are listed as high-risk.", "topic": "EU AI Act - risk-based pyramid"},
 {"q": "A customer-service chatbot must at least…", "options": ["Be certified by the EU", "Tell users they're talking to an AI", "Be open source", "Run in the EU"], "answer": 1, "why": "Chatbots fall under transparency obligations.", "topic": "EU AI Act - risk-based pyramid"},
 {"q": "Which is an example of a banned (unacceptable-risk) practice?", "options": ["A spam filter", "Social scoring", "A grammar checker", "Game AI"], "answer": 1, "why": "Social scoring is among the prohibited practices.", "topic": "EU AI Act - risk-based pyramid"},
 {"q": "Which QA artefact supports the 'accuracy, robustness, cybersecurity' requirement?", "options": ["A marketing deck", "Accuracy metrics plus robustness and adversarial test results", "The org chart", "A logo"], "answer": 1, "why": "Eval results and adversarial tests are the evidence.", "topic": "Where QA fits in high-risk requirements"},
 {"q": "Which QA activity supports post-market monitoring?", "options": ["Writing a press release", "Production sampling, drift monitoring and incident tracking", "Deleting old logs", "Freezing the model forever"], "answer": 1, "why": "Monitoring after release is the evidence for post-market monitoring.", "topic": "Where QA fits in high-risk requirements"},
 {"q": "Which NIST AI RMF function covers testing and evaluation?", "options": ["Govern", "Map", "Measure", "Manage"], "answer": 2, "why": "MEASURE covers analysing, assessing, benchmarking and monitoring AI risk.", "topic": "NIST AI Risk Management Framework"},
 {"q": "What is ISO/IEC 42001?", "options": ["A model benchmark", "An AI management system standard that can be certified", "A testing framework", "An EU law"], "answer": 1, "why": "It defines requirements for an AI management system.", "topic": "ISO/IEC 42001"},
 {"q": "Which makes your evaluation evidence reproducible?", "options": ["Screenshots", "Pinned versions, stored datasets and scripts in git", "A good memory", "Running it once"], "answer": 1, "why": "Reproducible pipelines turn test results into credible evidence.", "topic": "Practical takeaway for testers"}
]
</script>
</div>

<div data-widget="complete" data-module="m10"></div>

## References & further reading

- [EU AI Act - official text and explorer](https://artificialintelligenceact.eu/)
- [European Commission: AI Act overview](https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai)
- [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework)
- [Digital Omnibus on AI - European Commission FAQ](https://digital-strategy.ec.europa.eu/en/faqs/digital-package) - the 2026 amendments and new dates
- [ISO/IEC 42001](https://www.iso.org/standard/42001)
