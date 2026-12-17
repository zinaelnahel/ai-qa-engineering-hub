# 📋 Interview question guide

Read strong answer outlines here, then **practise them under pressure in the [mock interview simulator](interview-simulator.md)** (41 questions, timer, voice and scorecard).

Click a question to see a strong answer outline.

??? question "How would you start evaluating an LLM feature that has no evals?"
    Get or generate realistic traces → read ~100 and write open notes → group into failure modes → rank by frequency × severity → write rubrics for the top ones → automate with code checks first, then validated judges → add to CI with gates → sample production. Mention that you'd avoid generic off-the-shelf metrics until you know the failure modes.

??? question "How do you know if an LLM judge is reliable?"
    Label a set of traces with a domain expert, split into train/dev/test, iterate the prompt on dev, then measure TPR and TNR on test. Explain why accuracy alone is misleading on imbalanced data. Mention re-checking after model updates and correcting production estimates using TPR/TNR.

??? question "The new prompt scores 3 points higher. Do we ship?"
    Ask: how many cases, same cases (paired)?, how many repeats, pinned versions? Look at cases that flipped in both directions and run McNemar or a bootstrap. Check per-failure-mode results - an overall gain can hide a regression in a critical area like safety.

??? question "How do you test a RAG system?"
    Separately: retrieval (hit rate, recall@k, MRR with labelled relevant chunks) and generation (groundedness, correctness, abstention on unanswerable questions, citation accuracy). Use a diagnosis table to decide whether to fix retrieval or generation.

??? question "How would you test an agent that processes refunds?"
    End-state checks in a sandbox (refund created, correct amount, eligibility respected), tool-call argument checks, trajectory constraints (lookup before refund, no loops, step budget), message-vs-tool-log consistency, adversarial cases (social engineering, prompt injection), least-privilege and human approval for large refunds.

??? question "How do you deal with non-determinism in tests?"
    Run multiple times, report rates and pass^k, use confidence intervals, pin model versions and parameters, avoid exact-match assertions, separate flaky infrastructure from model variance.

??? question "What is prompt injection and how do you test for it?"
    Direct vs indirect. Build an attack set (instructions in documents, web pages, emails; multi-turn; encodings), use red-team tools to scale, check with code where possible, gate at zero on known cases, and recommend defence in depth - not just system-prompt wording.

??? question "How does your QA background help in AI evaluation?"
    Map skills explicitly: exploratory testing → error analysis, acceptance criteria → rubrics, regression → golden sets, flaky tests → statistical repeats, CI → eval gates. Give one concrete story with numbers.

!!! tip "Bring a portfolio"
    Nothing beats saying "here's a repo where I did this" - see [portfolio projects](projects.md).
