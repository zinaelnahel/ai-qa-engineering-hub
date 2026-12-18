---
module: m1
number: 1
minutes: 25
level: Beginner
reviewed: 2026-12-18
---

# 1 · Why AI is hard to test

<div class="aiqa-tldr" markdown>
**TL;DR** - LLM apps can answer the same question differently each time, have many acceptable answers instead of one, and fail *fluently*. So instead of "does it pass?", we ask "**how often** does it fail, **how**, and **is that acceptable**?"
</div>

## The picture

```mermaid
flowchart LR
    subgraph Classic[" Classic software "]
      I1[Input] --> F1[Deterministic code] --> O1[One expected output]
    end
    subgraph LLM[" LLM app "]
      I2[Input] --> P[Prompt + context<br/>+ model + tools] --> D{{Distribution of<br/>possible outputs}}
      D --> G1[Great answer]
      D --> G2[OK answer]
      D --> B1[Confident but wrong]
      D --> B2[Refuses for no reason]
    end
```

## Four reasons it is different

### 1. Outputs vary from run to run
Language models pick each next word from a probability distribution. Even with *temperature 0*, the same request can come back differently. A well-known [investigation by Thinking Machines Lab](https://thinkingmachines.ai/blog/defeating-nondeterminism-in-llm-inference/) traced much of this to the server, not the model: the result of the maths can shift slightly depending on how many other requests are processed in the same batch. The practical lesson: **never trust a single run**.

<div data-widget="nondeterminism"></div>

### 2. Many answers are correct
"Hold power for 5 seconds" and "Press and hold the power button for about five seconds" are both right. `assertEqual` is useless here. You need checks that understand meaning: rules about *properties* of the answer, reference comparisons, or carefully validated LLM judges.

### 3. Failures are silent and fluent
A crash is obvious. A friendly, well-formatted answer that invents a 3-year warranty (the real one is 2 years) looks perfect - until a customer relies on it. These **hallucinations** are why reading real outputs matters so much.

### 4. Everything is connected
An answer depends on the prompt, the retrieved documents, the model version, tool results, the conversation so far and even the provider's infrastructure. Change one, and behaviour elsewhere can shift. That's why you need **regression suites** and **version pinning**.

## What changes for you as a tester

| Old habit | New habit |
|---|---|
| One run per test | Several runs, report a rate |
| Exact expected output | Properties, rubrics, references |
| Write tests first | **Read traces first**, then write tests for the failures you saw |
| Pass / fail per build | Pass rates with thresholds, compared to a baseline |
| Generic metrics ("helpfulness 4.2/5") | Specific failure modes ("invents warranty terms: 6%") |

!!! warning "Common mistakes"
    - Copying a generic metric from a framework without checking if it measures *your* problem.
    - Testing with 5 hand-written questions and declaring victory.
    - Treating an average score as "quality". Averages hide the rare but serious failures.

## Quiz

<div data-widget="quiz" data-quiz="m1">
<script type="application/json">
[
 {"q": "In the module's picture, what does an LLM app produce for one input?", "options": ["Exactly one expected output", "A distribution of possible outputs, some good and some wrong", "Always the same output if the prompt is fixed", "Only error messages when it fails"], "answer": 1, "why": "An LLM app samples from a distribution: great answers, OK answers, confident wrong answers and needless refusals can all come from the same input.", "topic": "The picture"},
 {"q": "You run a test once at temperature 0 and it passes. What can you conclude?", "options": ["The feature works", "Very little: outputs can still vary between runs", "The model is deterministic", "You should lower the temperature further"], "answer": 1, "why": "Even at temperature 0 outputs can vary (for example due to server-side batching). Run several times and report a rate.", "topic": "1. Outputs vary from run to run"},
 {"q": "A teammate says 'it passed in my run, so it's fixed'. What's the best reply?", "options": ["Agree, one pass is proof", "Ask to run it several times and compare pass rates before and after", "Ask them to raise the temperature", "Ask for a screenshot"], "answer": 1, "why": "With non-deterministic systems, compare rates over repeated runs, not single results.", "topic": "1. Outputs vary from run to run"},
 {"q": "Why is assertEqual usually the wrong check for a chatbot answer?", "options": ["It's too slow", "Many differently worded answers are correct", "Python can't compare strings", "It only works on numbers"], "answer": 1, "why": "Open-ended outputs have many acceptable forms. Check properties, references or rubrics instead.", "topic": "2. Many answers are correct"},
 {"q": "Which failure is most typical for LLM apps?", "options": ["A stack trace", "A 500 error", "A fluent, confident answer that is wrong", "A timeout"], "answer": 2, "why": "Hallucinations look like good answers, which is why reading outputs matters so much.", "topic": "3. Failures are silent and fluent"},
 {"q": "Nobody changed your code, but answers got worse overnight. Which is the most likely cause?", "options": ["Something the answer depends on changed: model version, retrieved documents or tools", "Python updated itself", "The tests are wrong", "Users ask fewer questions"], "answer": 0, "why": "Answers depend on prompt, context, model version and tools. That's why you pin versions and keep regression suites.", "topic": "4. Everything is connected"},
 {"q": "What should come first when you start evaluating a new LLM feature?", "options": ["Pick 10 metrics from a library", "Read real outputs and note what goes wrong", "Buy an eval platform", "Fine-tune the model"], "answer": 1, "why": "Metrics should come from the failures you actually observe (module 2).", "topic": "What changes for you as a tester"},
 {"q": "Which result format fits AI QA best?", "options": ["'All tests green'", "'Helpfulness average 4.2/5'", "'Invents warranty terms in 6% of answers (95% CI 3-10%)'", "'The model seems fine'"], "answer": 2, "why": "Report specific failure modes as rates with uncertainty, not averages or single pass/fail results.", "topic": "What changes for you as a tester"}
]
</script>
</div>

<div data-widget="complete" data-module="m1"></div>

## References & further reading

- [Defeating Nondeterminism in LLM Inference](https://thinkingmachines.ai/blog/defeating-nondeterminism-in-llm-inference/) - Thinking Machines Lab
- [Your AI Product Needs Evals](https://hamel.dev/blog/posts/evals/) - Hamel Husain
- [What We've Learned From A Year of Building with LLMs](https://applied-llms.org/) - Yan, Bischof, Frye, Husain, Liu, Shankar
