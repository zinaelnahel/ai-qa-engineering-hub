---
module: m3
number: 3
minutes: 35
level: Beginner
reviewed: 2026-12-18
---

# 3 · Rubrics & agreement

<div class="aiqa-tldr" markdown>
**TL;DR** - Turn each failure mode into a **binary pass/fail rule** with examples. Have two people label the same traces. If they disagree too often (low **Cohen's kappa**), the rule is unclear - fix the wording before automating anything.
</div>

## Why pass/fail beats 1-5 scales

| 1-5 scale | Pass / fail |
|---|---|
| "Is this a 3 or a 4?" - people disagree | "Did it state a warranty term that isn't in the docs?" - clear |
| Averages like 3.7 hide what's wrong | "Fails on 6% of traces" is actionable |
| Hard to automate reliably | Easy to turn into code checks or judges |

If you need nuance, use **several binary checks** instead of one scale.

## Anatomy of a good rubric

!!! example "Rubric: Invented policy facts"
    **FAIL** if the answer states any warranty period, price, return window or delivery time that is **not** present in the retrieved policy documents.

    **PASS** if all such facts are present in the documents, or the bot says it doesn't know and offers to connect to a human.

    **Examples**

    - ❌ "Your battery is covered for 3 years." (docs: 2 years)
    - ✅ "The battery warranty is 2 years from purchase."
    - ✅ "I'm not sure about that - let me connect you with our team."

    **Edge cases**: Rounding ("about two years") counts as PASS. Mentioning the general EU 2-year legal guarantee *without* docs counts as FAIL - it's still not from our sources.

A rubric has a **name, a definition, pass & fail examples and edge cases**. The edge cases come from disagreements - every time two reviewers disagree, write down the decision.

## Measuring agreement

Raw agreement is misleading. If 90% of answers pass, two reviewers who both say "pass" to everything agree 90% of the time - without reading anything!

**Cohen's kappa** corrects for agreement expected by chance:

$$
\kappa = \frac{p_o - p_e}{1 - p_e}
$$

- \(p_o\) = how often the reviewers actually agree
- \(p_e\) = how often they would agree by chance, given how often each says PASS

Rough guide, using the classic [Landis & Koch (1977)](https://doi.org/10.2307/2529310) scale: below 0.4 = rewrite the rubric · 0.41-0.60 = moderate · 0.61-0.80 = substantial · above 0.80 = almost perfect. Many teams treat about 0.6 as the minimum before automating a rubric. [McHugh (2012)](https://pmc.ncbi.nlm.nih.gov/articles/PMC3900052/) argues this scale is too lenient for high-stakes work: on her stricter scale 0.60-0.79 is only *moderate* and 0.80+ is *strong*. For safety or compliance rules, aim higher.

## Try it

Two reviewers labelled the same traces. Enter how they agreed and disagreed:

<div data-widget="kappa"></div>

Click **"82% agree, but…"**: each reviewer passes 90% of answers and they agree on 82% of them, yet kappa is 0. The reviewers never agree on the *failures* - the cases that matter.

## The workflow

```mermaid
sequenceDiagram
    participant A as Reviewer A
    participant B as Reviewer B
    participant R as Rubric
    A->>R: Labels 30 traces
    B->>R: Labels the same 30
    R-->>A: Kappa = 0.45 😬
    A->>B: Discuss the disagreements
    B->>R: Add edge cases & examples
    A->>R: Label 30 new traces
    B->>R: Label 30 new traces
    R-->>B: Kappa = 0.82 ✅
```

!!! warning "Common mistakes"
    - Reporting raw agreement instead of kappa.
    - Checking agreement on the same traces you used to fix the rubric (use fresh ones).
    - Very rare failures: with 1 failure in 100 traces, kappa is unstable. Collect more failing examples.
    - One giant rubric for "quality". Split it into specific failure modes.

## Quiz

<div data-widget="quiz" data-quiz="m3">
<script type="application/json">
[
 {"q": "Why prefer binary pass/fail over a 1-5 scale?", "options": ["It looks simpler on dashboards", "People agree more and results are actionable", "LLMs can't output numbers", "Scales are not allowed"], "answer": 1, "why": "Binary questions are applied more consistently and point at a specific fix.", "topic": "Why pass/fail beats 1-5 scales"},
 {"q": "You need nuance about answer quality. What do you do?", "options": ["Switch to a 1-10 scale", "Use several binary checks, one per failure mode", "Average the scores", "Skip the rubric"], "answer": 1, "why": "Split nuance into several pass/fail criteria instead of one scale.", "topic": "Why pass/fail beats 1-5 scales"},
 {"q": "Which parts make a good rubric?", "options": ["Only a title", "A name, a definition, pass and fail examples, and edge cases", "A 1-5 scale with descriptions", "A link to the model card"], "answer": 1, "why": "Examples and decided edge cases are what make two people apply the rule the same way.", "topic": "Anatomy of a good rubric"},
 {"q": "Where do a rubric's edge cases come from?", "options": ["The model provider", "Disagreements between reviewers", "Random sampling", "A template"], "answer": 1, "why": "Every resolved disagreement becomes an edge-case rule or example.", "topic": "Anatomy of a good rubric"},
 {"q": "Two reviewers agree 92% of the time, but kappa is 0.1. What does that mean?", "options": ["The rubric is great", "Most agreement is due to chance; they rarely agree on failures", "Kappa is broken", "Use a 1-5 scale"], "answer": 1, "why": "With many passes, high raw agreement happens by chance. Kappa reveals disagreement on the cases that matter.", "topic": "Measuring agreement"},
 {"q": "Roughly what kappa would you want before automating a rubric with a judge?", "options": ["Above 0", "Around 0.2", "Around 0.6 or higher", "Exactly 1.0"], "answer": 2, "why": "Below about 0.4 the rubric needs rewriting; around 0.6+ is substantial agreement.", "topic": "Measuring agreement"},
 {"q": "After rewriting the rubric, how should you re-check agreement?", "options": ["On the same traces", "On fresh traces", "Skip it", "Ask the model"], "answer": 1, "why": "Re-using the traces you already discussed overestimates agreement.", "topic": "The workflow"},
 {"q": "In the kappa calculator, what happens with 81 both-pass, 9 and 9 disagreements and 1 both-fail?", "options": ["Kappa is about 0.9", "Raw agreement is 82% but kappa is about 0", "Kappa is negative 1", "The calculator fails"], "answer": 1, "why": "High agreement on easy passes hides that the reviewers almost never agree on a failure.", "topic": "Try it"}
]
</script>
</div>

<div data-widget="complete" data-module="m3"></div>

## References & further reading

- [Creating an LLM-as-a-Judge That Drives Business Results](https://hamel.dev/blog/posts/llm-judge/) - Hamel Husain (critique shadowing)
- [Interrater reliability: the kappa statistic](https://pmc.ncbi.nlm.nih.gov/articles/PMC3900052/) - McHugh, plain-language explanation and a stricter interpretation scale
- [The measurement of observer agreement for categorical data](https://doi.org/10.2307/2529310) - Landis & Koch (1977), the origin of the moderate / substantial / almost perfect bands
