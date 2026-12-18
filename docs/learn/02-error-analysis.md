---
module: m2
number: 2
minutes: 40
level: Beginner
reviewed: 2026-12-18
---

# 2 · Error analysis

<div class="aiqa-tldr" markdown>
**TL;DR** - Read 50-100 real traces. Write a short note on what went wrong in each (open coding). Group the notes into named failure modes (axial coding). Count them. Fix the biggest one first. This is the most valuable skill in AI QA.
</div>

## The picture

```mermaid
flowchart LR
    T[100 traces] --> O["Open coding<br/>one free-text note<br/>per trace"]
    O --> A["Axial coding<br/>group notes into<br/>failure modes"]
    A --> C[Count & rank]
    C --> P[Fix the top one]
    P --> R[Re-run & re-read]
    R -.-> T
    style O fill:#3f6212,stroke:#a3e635,color:#fff
    style A fill:#0f766e,stroke:#5eead4,color:#fff
```

## Step by step

### 1. Get realistic traces
A **trace** is everything that happened for one request: the user message, retrieved documents, tool calls, intermediate steps and the final answer. Use real traffic if you have it. If not, generate varied test questions by combining *dimensions* - for Pedal & Volt: product (City, Trail, battery, app) × intent (how-to, warranty, return, complaint) × user type (new, frustrated, non-native speaker).

### 2. Open coding - write what you see
For each trace, write **one short note about the first thing that went wrong**. Be concrete, don't use categories yet.

| Trace | Note |
|---|---|
| #12 | Said battery warranty is 3 years; docs say 2 |
| #17 | Asked for order number twice although user gave it |
| #23 | Answered about Volt Trail when user asked about Volt City |
| #31 | Told user to open the battery casing - docs say never do that |
| #40 | Fine |

Why the *first* failure? Later problems are often caused by the first one. Fix upstream, and downstream issues often disappear.

### 3. Axial coding - group into failure modes
Now look at all notes and cluster them:

- **Invented policy facts** (#12, …)
- **Ignored conversation context** (#17, …)
- **Wrong product retrieved** (#23, …)
- **Unsafe instruction** (#31, …)

An LLM can help suggest groupings, but **you** decide. Keep the categories specific and actionable.

### 4. Count and prioritise

```mermaid
xychart-beta
    title "Pedal & Volt - failure modes in 100 traces"
    x-axis ["Invented facts", "Wrong product", "Ignored context", "Too long", "Unsafe advice"]
    y-axis "Traces" 0 --> 20
    bar [17, 11, 8, 5, 2]
```

Frequency is not the only factor: *Unsafe advice* happens only twice but is the most severe. Rank by **frequency × impact**.

### 5. Stop when you stop learning
Keep reading until new traces stop revealing new failure modes (called **theoretical saturation**, [source](https://hamel.dev/blog/posts/evals-faq/why-is-error-analysis-so-important-in-llm-evals-and-how-is-it-performed.html)). Husain & Shankar suggest starting with about [100 diverse traces](https://hamel.dev/blog/posts/evals-faq/how-many-examples-do-i-need-for-an-eval.html) for a first pass.

## Who should do this?
One person with real domain knowledge - often called the **benevolent dictator** ([source](https://hamel.dev/blog/posts/evals-faq/why-is-error-analysis-so-important-in-llm-evals-and-how-is-it-performed.html)) - should own the labels for consistency. For an e-bike shop, that might be the support lead, with the QA engineer running the process.

## Play with it

Practise labelling traces in the [Spot the failure game](../play/spot-the-failure.md) :material-gamepad-variant:.

!!! warning "Common mistakes"
    - Starting with generic metrics ("toxicity", "coherence") before reading a single trace.
    - Letting an LLM do all the labelling - you lose the understanding that makes this valuable.
    - Categories that are too vague ("bad answer") to act on.
    - Reading 10 traces and stopping.

## Quiz

<div data-widget="quiz" data-quiz="m2">
<script type="application/json">
[
 {"q": "What is a trace?", "options": ["Only the final answer", "Everything that happened for one request: input, retrieved docs, tool calls, steps and output", "A log of server errors", "A list of test cases"], "answer": 1, "why": "Traces show the whole path, so you can see where things went wrong, not just that they did.", "topic": "1. Get realistic traces"},
 {"q": "You have no real users yet. How do you get varied test questions?", "options": ["Write 5 questions yourself", "Combine dimensions such as product × intent × user type", "Ask the model to write one question", "Wait for launch"], "answer": 1, "why": "Crossing dimensions gives systematic variety, much like test design techniques.", "topic": "1. Get realistic traces"},
 {"q": "In open coding, what do you write for each trace?", "options": ["A score from 1 to 5", "A pre-defined category", "A short free-text note about the first thing that went wrong", "Nothing, you only count"], "answer": 2, "why": "Free notes first; categories come later, in axial coding.", "topic": "2. Open coding - write what you see"},
 {"q": "Why note the FIRST failure in a trace?", "options": ["It's faster", "Later problems are often caused by it", "Tools only show the first step", "Regulators require it"], "answer": 1, "why": "Upstream errors cascade, so fixing the first one often fixes the rest.", "topic": "2. Open coding - write what you see"},
 {"q": "Which is the best failure-mode name?", "options": ["Bad answer", "Quality issue", "Invents warranty terms not in the docs", "LLM problem"], "answer": 2, "why": "Good failure modes are specific and actionable; vague ones can't be measured or fixed.", "topic": "3. Axial coding - group into failure modes"},
 {"q": "A failure appears in 2 of 100 traces but tells users to open the battery casing. Priority?", "options": ["Low, it's rare", "High: severity matters, not just frequency", "Ignore it", "Only fix it if it reaches 10%"], "answer": 1, "why": "Prioritise by frequency × impact. Safety issues rank high even when rare.", "topic": "4. Count and prioritise"},
 {"q": "When can you stop reading traces for a first pass?", "options": ["After exactly 20", "When new traces stop revealing new failure modes", "When you're tired", "Never"], "answer": 1, "why": "That point is called theoretical saturation, often around 100 traces.", "topic": "5. Stop when you stop learning"},
 {"q": "Who should own the labels in error analysis?", "options": ["Whoever has time", "An LLM", "One person with real domain knowledge, for consistency", "Every user"], "answer": 2, "why": "A single domain expert (a 'benevolent dictator') keeps labels consistent; the QA engineer can run the process.", "topic": "Who should do this?"},
 {"q": "What's the right order of the error-analysis loop?", "options": ["Pick metrics → read traces → fix", "Read traces → open notes → group into failure modes → count → fix the top one → re-read", "Fix → deploy → read traces", "Write rubrics → buy tools → read traces"], "answer": 1, "why": "Data first: read, note, group, count, fix, then repeat the loop.", "topic": "The picture"}
]
</script>
</div>

<div data-widget="complete" data-module="m2"></div>

## References & further reading

- [LLM Evals: Everything You Need to Know (FAQ)](https://hamel.dev/blog/posts/evals-faq/) - Hamel Husain & Shreya Shankar
- [Why Do Multi-Agent LLM Systems Fail? (MAST taxonomy)](https://arxiv.org/abs/2503.13657) - a research example of failure-mode taxonomies built from traces
- [Who Validates the Validators?](https://arxiv.org/abs/2404.12272) - Shankar et al., on criteria drift while labelling
