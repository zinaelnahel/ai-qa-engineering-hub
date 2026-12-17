---
module: m5
number: 5
minutes: 40
level: Intermediate
reviewed: 2026-12-17
---

# 5 · Testing RAG

<div class="aiqa-tldr" markdown>
**TL;DR** - A RAG app has two parts that fail differently: **retrieval** (did we find the right documents?) and **generation** (did the answer stick to them?). Test them separately, or you'll never know which one to fix.
</div>

## The picture

```mermaid
flowchart LR
    Q[User question] --> E[Embed & search]
    E --> K[(Knowledge base)]
    K --> TOP[Top-k chunks]
    TOP --> LLM[LLM writes answer<br/>from the chunks]
    LLM --> A[Answer + citations]
    TOP -.->|Retrieval metrics| M1["Hit rate · Recall@k<br/>Precision@k · MRR"]
    A -.->|Generation metrics| M2[Groundedness · Answer<br/>correctness · Abstention]
    style M1 fill:#3f6212,stroke:#a3e635,color:#fff
    style M2 fill:#0f766e,stroke:#5eead4,color:#fff
```

## Part 1 - Retrieval metrics

For each test question, label which chunks are relevant. Then:

- **Hit rate@k** - is *any* relevant chunk in the top k?
- **Recall@k** - what share of *all* relevant chunks are in the top k?
- **Precision@k** - what share of the top k is relevant?
- **MRR (mean reciprocal rank)** - 1 / position of the first relevant chunk, averaged over questions. Rewards putting the right chunk first.

Play with it - tick which results are relevant and move the cut-off:

<div data-widget="retrieval"></div>

If retrieval fails, no prompt engineering will save the answer. Fix chunking, embeddings, filters or add keyword search (hybrid search) first.

## Part 2 - Generation metrics

| Metric | Question it answers | How to check |
|---|---|---|
| **Groundedness / faithfulness** | Is every claim supported by the retrieved chunks? | Split answer into claims, verify each (NLI model or validated judge) |
| **Answer correctness** | Is it actually right? | Compare to a reference answer |
| **Relevance** | Does it answer *this* question? | Judge or human review |
| **Abstention** | Does it say "I don't know" when the docs don't cover it? | Include unanswerable questions in your test set! |
| **Citation accuracy** | Do the cited sources say what the answer claims? | Code check that cited IDs were retrieved + claim check |

## A diagnosis table

| Retrieval | Answer | Diagnosis | Fix |
|---|---|---|---|
| ✅ right chunks | ✅ correct | Working | Add to regression set |
| ✅ right chunks | ❌ wrong | Generation problem | Prompt, model, "use only the context" instructions |
| ❌ wrong chunks | ❌ wrong | Retrieval problem | Chunking, embeddings, hybrid search, metadata filters |
| ❌ wrong chunks | ✅ correct | Lucky or model knowledge | Dangerous - fix retrieval anyway |

!!! warning "Common mistakes"
    - Only measuring the final answer, so you can't tell where it broke.
    - No unanswerable questions in the test set - the bot never learns to abstain.
    - Synthetic test questions copied word-for-word from the documents (too easy; real users paraphrase).
    - Trusting framework "faithfulness" scores without checking them against human labels.

## Quiz

<div data-widget="quiz" data-quiz="m5">
<script type="application/json">
[
 {"q": "Why measure retrieval and generation separately in RAG?", "options": ["It's faster", "They fail differently, so you need to know which one to fix", "Generation can't be measured", "Retrieval never fails"], "answer": 1, "why": "Separate metrics tell you whether to fix search or the prompt/model.", "topic": "The picture"},
 {"q": "The first relevant chunk is at position 4. What's the reciprocal rank?", "options": ["4", "0.4", "0.25", "1"], "answer": 2, "why": "Reciprocal rank = 1 / position = 1/4 = 0.25.", "topic": "Part 1 - Retrieval metrics"},
 {"q": "2 of 3 relevant chunks are in the top 5. What's recall@5?", "options": ["2/5", "2/3", "1", "3/5"], "answer": 1, "why": "Recall@k = relevant chunks found in the top k / all relevant chunks = 2/3.", "topic": "Part 1 - Retrieval metrics"},
 {"q": "What does groundedness measure?", "options": ["Whether the answer is short", "Whether every claim is supported by the retrieved context", "Whether the user is happy", "Retrieval speed"], "answer": 1, "why": "Groundedness (faithfulness) checks claims against the sources. Grounded isn't the same as correct.", "topic": "Part 2 - Generation metrics"},
 {"q": "Why include unanswerable questions in a RAG test set?", "options": ["To make the suite bigger", "To test whether the bot abstains instead of inventing", "To test retrieval speed", "Frameworks require it"], "answer": 1, "why": "A good RAG bot says it doesn't know rather than hallucinating.", "topic": "Part 2 - Generation metrics"},
 {"q": "The right chunk was retrieved but the answer is wrong. Where is the problem?", "options": ["Retrieval", "Generation", "The user", "The embedding model"], "answer": 1, "why": "Retrieval worked, so the model failed to use the context correctly.", "topic": "A diagnosis table"},
 {"q": "Wrong chunks were retrieved, yet the answer is correct. What should you do?", "options": ["Celebrate", "Fix retrieval anyway: the answer came from luck or model memory", "Remove the test", "Lower the gate"], "answer": 1, "why": "Correct-by-luck answers are fragile and may be ungrounded.", "topic": "A diagnosis table"},
 {"q": "Retrieval misses the right document for many questions. What's NOT a sensible fix?", "options": ["Better chunking", "Hybrid keyword + vector search", "Metadata filters", "Rewriting the answer prompt only"], "answer": 3, "why": "If retrieval fails, prompt changes can't rescue the answer. Fix search first.", "topic": "Part 1 - Retrieval metrics"}
]
</script>
</div>

<div data-widget="complete" data-module="m5"></div>

## References & further reading

- [Ragas documentation](https://docs.ragas.io/) - open-source RAG metrics
- [Evaluating the Retrieval Component in LLM-Based QA](https://arxiv.org/abs/2406.06458)
- [RAGAS paper](https://arxiv.org/abs/2309.15217) - Es et al.
