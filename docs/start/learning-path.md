# Learning path & progress

Follow the modules in order - each one builds on the last. Expect about **30-45 minutes per module**, plus time for the exercises.

```mermaid
flowchart TB
    subgraph F[" Foundations "]
      M1[1 Why AI is hard to test] --> M2[2 Error analysis] --> M3[3 Rubrics & agreement]
    end
    subgraph A[" Automate "]
      M4[4 Eval suites & metrics] --> M5[5 Testing RAG] --> M6[6 LLM judges]
    end
    subgraph S[" Scale "]
      M7[7 Agents & multi-turn] --> M8[8 Production & CI]
    end
    subgraph P[" Protect "]
      M9[9 Red-teaming & safety] --> M10[10 Regulation & governance] --> M11[11 Fairness & responsible AI]
    end
    F --> A --> S --> P
```

## Your progress

Mark modules complete at the bottom of each lesson, and earn XP from quizzes and games. Levels go from **Curious Tester** to **Eval Architect**.

<div data-widget="progress"></div>

## Suggested weekly plan

| Week | Do this |
|---|---|
| 1 | Modules 1-3. Play [Spot the failure](../play/spot-the-failure.md). Read 20 traces from any chatbot you use and write notes. |
| 2 | Modules 4-6. Use the [calculators](../play/calculators.md). Build a tiny eval suite with pytest for a toy RAG app. |
| 3 | Modules 7-8. Add one LLM judge and check it against 30 of your own labels. |
| 4 | Modules 9-11. Run a prompt-injection test set. Take the [final quiz](../play/final-quiz.md). Pick a [portfolio project](../career/projects.md). |
