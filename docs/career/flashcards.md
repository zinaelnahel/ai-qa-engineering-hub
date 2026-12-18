---
description: Spaced-repetition flashcards for AI QA interviews - evals, judges, RAG, agents, statistics and security terms.
---

# 🃏 Interview flashcards

Short definitions you should be able to say in one breath. Tap a card to flip it. Cards you know move up a box and come back less often (the Leitner method).

<div data-widget="flashcards">
<script type="application/json">
[
 {"tag": "Fundamentals", "front": "Eval", "back": "A repeatable measurement of an AI system's behaviour over a dataset, usually reported as a rate per failure mode and compared with a threshold or baseline."},
 {"tag": "Fundamentals", "front": "Trace", "back": "The full record of one request: user input, retrieved context, tool calls, intermediate steps, output and metadata such as model and prompt version."},
 {"tag": "Fundamentals", "front": "Hallucination", "back": "A fluent, confident output that is false or not supported by the sources."},
 {"tag": "Fundamentals", "front": "Non-determinism", "back": "The same input can give different outputs across runs, even at temperature 0. Test with repeats and rates."},
 {"tag": "Error analysis", "front": "Open coding", "back": "Writing a short free-text note on the first thing that went wrong in each trace, without predefined categories."},
 {"tag": "Error analysis", "front": "Axial coding", "back": "Grouping open-coding notes into named, actionable failure modes, then counting them."},
 {"tag": "Error analysis", "front": "Theoretical saturation", "back": "The point where reading more traces stops revealing new failure modes."},
 {"tag": "Error analysis", "front": "Failure mode", "back": "A specific, named way the system fails, e.g. 'invents warranty terms'. Prioritise by frequency × severity."},
 {"tag": "Rubrics", "front": "Binary rubric", "back": "A pass/fail rule with definition, examples and edge cases. More consistent and actionable than 1-5 scales."},
 {"tag": "Statistics", "front": "Cohen's kappa", "back": "Agreement between two labellers corrected for chance. ~0.6+ is substantial on the Landis & Koch scale (stricter scales want 0.8+); raw agreement can be misleading on imbalanced data."},
 {"tag": "Statistics", "front": "pass@k", "back": "Probability that at least one of k attempts succeeds. Fits 'human picks the best' use cases."},
 {"tag": "Statistics", "front": "pass^k", "back": "Probability that all k attempts succeed: a reliability measure for customer-facing apps. Measure from repeated runs per question."},
 {"tag": "Statistics", "front": "McNemar's test", "back": "A paired test for pass/fail results on the same cases. Uses only the cases that flipped (fixed vs broken)."},
 {"tag": "Statistics", "front": "Confidence interval", "back": "A range for the true rate. 86/100 passing is roughly 78-91%, so small differences on small sets may be noise."},
 {"tag": "LLM judges", "front": "LLM-as-a-judge", "back": "Using an LLM with a rubric prompt to grade outputs. Must be validated against human labels before you trust it."},
 {"tag": "LLM judges", "front": "TPR (for a judge)", "back": "Of the answers humans label PASS, the share the judge also passes."},
 {"tag": "LLM judges", "front": "TNR (for a judge)", "back": "Of the answers humans label FAIL, the share the judge also fails. Low TNR means real failures slip through."},
 {"tag": "LLM judges", "front": "Position bias", "back": "A judge preferring the first or second option in a pairwise comparison. Mitigate by swapping order and averaging."},
 {"tag": "RAG", "front": "Groundedness / faithfulness", "back": "Whether every claim in the answer is supported by the retrieved context. Grounded is not the same as correct."},
 {"tag": "RAG", "front": "Recall@k", "back": "The share of all relevant chunks that appear in the top k retrieved results."},
 {"tag": "RAG", "front": "MRR", "back": "Mean reciprocal rank: the average of 1 / position of the first relevant result across queries."},
 {"tag": "RAG", "front": "Abstention", "back": "The system saying it doesn't know when the sources don't cover a question. Test it with unanswerable questions."},
 {"tag": "Agents", "front": "End-state check", "back": "Verifying the real outcome in the system (e.g. the return exists in the database), not the agent's message."},
 {"tag": "Agents", "front": "Trajectory", "back": "The sequence of steps and tool calls an agent took. Check constraints (order, no loops, step budget) rather than one exact path."},
 {"tag": "Agents", "front": "Simulated user", "back": "An LLM playing a user persona with a goal, used to test multi-turn conversations at scale."},
 {"tag": "Production", "front": "Eval gate", "back": "A CI threshold per failure mode that blocks a release when quality regresses against the baseline."},
 {"tag": "Production", "front": "Regression set", "back": "Test cases built from past failures to make sure they stay fixed."},
 {"tag": "Production", "front": "Drift", "back": "Production inputs or behaviour moving away from what you tested, e.g. new topics users ask about."},
 {"tag": "Security", "front": "Indirect prompt injection", "back": "Malicious instructions hidden in content the app reads (web pages, documents, emails) rather than typed by the user."},
 {"tag": "Security", "front": "Excessive agency", "back": "An AI system with more permissions or autonomy than it needs (OWASP LLM06). Mitigate with least privilege and human approval."},
 {"tag": "Governance", "front": "High-risk AI (EU AI Act)", "back": "Uses such as hiring or credit scoring that must meet strict requirements: risk management, documentation, accuracy, robustness, logging, oversight."},
 {"tag": "Responsible AI", "front": "Counterfactual testing", "back": "Changing only a group-linked attribute (a name, pronoun or dialect) and comparing decisions, refusals, tone and content across many pairs."},
 {"tag": "Responsible AI", "front": "Disaggregated evaluation", "back": "Reporting quality metrics per group (language, region, age, accessibility needs) instead of one average that can hide gaps."},
 {"tag": "Responsible AI", "front": "Quality-of-service harm", "back": "When some groups get a worse experience, e.g. more wrong answers for non-native speakers."},
 {"tag": "Responsible AI", "front": "Demographic parity vs equal opportunity", "back": "Similar positive-outcome rates across groups vs similar approval rates among those who qualify. They can conflict."},
 {"tag": "Governance", "front": "NIST AI RMF", "back": "A voluntary AI risk framework with four functions: Govern, Map, Measure, Manage."}
]
</script>
</div>

Ready to use them in full answers? Try the [interview simulator](interview-simulator.md).
