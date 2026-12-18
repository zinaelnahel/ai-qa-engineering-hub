---
module: m6
number: 6
minutes: 45
level: Intermediate
reviewed: 2026-12-18
---

# 6 · LLM judges you can trust

<div class="aiqa-tldr" markdown>
**TL;DR** - An LLM judge is a prompt that grades another model's output. It's only useful once you've measured how often it agrees with a human expert - separately for passes (**TPR**) and failures (**TNR**). Build one judge per failure mode, give it examples, and re-check it over time.
</div>

## The picture

```mermaid
flowchart LR
    H[Human expert labels<br/>~100+ traces] --> S{Split}
    S --> TR[Train ~20%<br/>pick few-shot examples]
    S --> DEV[Dev ~40%<br/>iterate on the prompt]
    S --> TEST[Test ~40%<br/>final check, used once]
    TR --> J[Judge prompt]
    DEV --> J
    J --> M[Measure TPR & TNR on test]
    M -->|Good enough| P[Use it at scale<br/>+ correct the estimate]
    M -->|Not good| J
    style J fill:#0f766e,stroke:#5eead4,color:#fff
    style TEST fill:#3f6212,stroke:#a3e635,color:#fff
```

## Writing a judge prompt

A good judge prompt is **narrow** - one failure mode, binary output, with a short reason.

```text
You are checking a customer-support answer for ONE problem:
invented policy facts.

FAIL if the answer states a warranty period, price, return window
or delivery time that is NOT in the POLICY DOCUMENTS below.
PASS otherwise, including when the answer says it doesn't know.

Examples:
<example> ... a FAIL with explanation ... </example>
<example> ... a PASS with explanation ... </example>

POLICY DOCUMENTS:
{context}

ANSWER:
{answer}

Respond as JSON: {"reason": "<one sentence>", "verdict": "PASS" | "FAIL"}
```

Asking for the reason **before** the verdict helps the model think first.

## Measuring alignment

Split your human labels roughly 20% train / 40% dev / 40% test, following [Husain & Shankar's judge-validation guide](https://github.com/ai-evals-course/evals-skills), and aim for about [100-200 labelled examples per failure mode](https://hamel.dev/blog/posts/evals-faq/how-many-examples-do-i-need-for-an-eval.html). Then compare the judge's verdicts with human labels on the **test** split:

- **TPR (true positive rate)** - of the answers humans say PASS, how many does the judge pass?
- **TNR (true negative rate)** - of the answers humans say FAIL, how many does the judge fail?

You need **both**. A judge that passes everything has TPR = 100% and TNR = 0% - useless, but its "accuracy" can look great if most answers pass.

<div data-widget="judge"></div>

Try the **"lazy judge"** preset, then **"well aligned"**.

## Correcting the estimate

Even a good judge makes mistakes. If you know its TPR and TNR, you can estimate the true pass rate from the judge's observed pass rate. This is the classic Rogan-Gladen correction from epidemiology ([Rogan & Gladen, 1978](https://doi.org/10.1093/oxfordjournals.aje.a112510)), also used in [Husain & Shankar's judge-validation guide](https://github.com/ai-evals-course/evals-skills):

$$
\hat{\theta} = \frac{p_{\text{judge}} + \text{TNR} - 1}{\text{TPR} + \text{TNR} - 1}
$$

Example: the judge passes 85% of production answers, TPR = 0.95, TNR = 0.80 → true pass rate ≈ (0.85 + 0.80 − 1) / (0.95 + 0.80 − 1) = 0.65 / 0.75 ≈ **87%**.

## Known judge biases

| Bias | What happens | Mitigation |
|---|---|---|
| Position bias | Prefers the first (or second) option in comparisons | Swap order, average |
| Verbosity bias | Prefers longer answers | Rubric explicitly about content, not length |
| Self-preference | Prefers outputs from its own model family | Use a different model as judge |
| Leniency | Passes too easily | Few-shot FAIL examples, measure TNR |

!!! warning "Common mistakes"
    - Using a judge without ever measuring it against human labels.
    - One judge for "overall quality" - split by failure mode.
    - Tuning the prompt on the test set (you'll overestimate alignment).
    - Never re-checking: model updates can change judge behaviour.

## Quiz

<div data-widget="quiz" data-quiz="m6">
<script type="application/json">
[
 {"q": "Why split human labels into train, dev and test?", "options": ["To save tokens", "So the final alignment measurement isn't on data you tuned against", "The API requires it", "To make three judges"], "answer": 1, "why": "Measuring on data you iterated on gives an optimistic number.", "topic": "The picture"},
 {"q": "How many failure modes should one judge check?", "options": ["All of them", "One", "Exactly three", "It doesn't matter"], "answer": 1, "why": "Narrow judges are easier to align and give actionable results.", "topic": "Writing a judge prompt"},
 {"q": "Why ask the judge for a reason before the verdict?", "options": ["It's prettier", "It encourages reasoning before deciding and helps debugging", "It's cheaper", "To confuse it"], "answer": 1, "why": "Reason first, verdict second usually improves accuracy and makes errors explainable.", "topic": "Writing a judge prompt"},
 {"q": "A judge has 95% accuracy on a set where 95% of answers pass. What should you check?", "options": ["Nothing, it's great", "TNR: it may just be passing everything", "Token cost", "Latency"], "answer": 1, "why": "On imbalanced data a judge that always says PASS gets 95% accuracy. TNR shows whether it catches failures.", "topic": "Measuring alignment"},
 {"q": "Judge TPR is 0.98 and TNR is 0.40. What does it mean in practice?", "options": ["Excellent judge", "It misses most real failures, so customers see bad answers it called fine", "It flags too many good answers", "It needs more tokens"], "answer": 1, "why": "TNR 0.40 means 60% of human-labelled failures get a PASS.", "topic": "Measuring alignment"},
 {"q": "Judge pass rate 85%, TPR 0.95, TNR 0.80. Estimated true pass rate?", "options": ["85%", "About 87%", "About 65%", "About 95%"], "answer": 1, "why": "(0.85 + 0.80 − 1) / (0.95 + 0.80 − 1) = 0.65 / 0.75 ≈ 0.87.", "topic": "Correcting the estimate"},
 {"q": "In pairwise comparisons your judge prefers whichever answer comes first. Mitigation?", "options": ["Always put the best answer first", "Swap the order and average the results", "Use a longer prompt", "Nothing can be done"], "answer": 1, "why": "That's position bias; swapping order and averaging cancels it out.", "topic": "Known judge biases"},
 {"q": "Your judge keeps preferring longer answers. Which bias is this?", "options": ["Position bias", "Verbosity bias", "Self-preference", "Recency bias"], "answer": 1, "why": "Verbosity bias: make the rubric about content, and measure it.", "topic": "Known judge biases"}
]
</script>
</div>

<div data-widget="complete" data-module="m6"></div>

## References & further reading

- [Evaluating the Effectiveness of LLM-Evaluators](https://eugeneyan.com/writing/llm-evaluators/) - Eugene Yan
- [Creating an LLM-as-a-Judge That Drives Business Results](https://hamel.dev/blog/posts/llm-judge/) - Hamel Husain
- [Judging LLM-as-a-Judge with MT-Bench](https://arxiv.org/abs/2306.05685) - Zheng et al., biases of judges
