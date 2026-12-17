# 📖 Glossary

Use your browser's search (or the site search above) to jump to a term.

| Term | Plain-language meaning |
|---|---|
| **Abstention** | The model says "I don't know" instead of guessing. Usually desired when sources don't cover a question. |
| **Agent** | An LLM that decides which tools to call, in a loop, to reach a goal. |
| **Axial coding** | Grouping free-text failure notes into named categories (failure modes). |
| **Benevolent dictator** | One domain expert who makes the final call on labels, for consistency. |
| **Counterfactual testing** | Changing only one group-linked attribute (a name, pronoun or dialect) and comparing outputs to detect bias. |
| **Cohen's kappa** | Agreement between two labellers, corrected for agreement by chance. 1 = perfect, 0 = chance level. |
| **Context window** | How much text the model can read at once. |
| **Demographic parity** | A fairness metric: similar rates of positive outcomes across groups. |
| **Disaggregated evaluation** | Reporting metrics separately per group instead of one overall average. |
| **Drift** | Production inputs or behaviour slowly changing away from what you tested. |
| **Embedding** | A list of numbers representing the meaning of text; similar meanings are close together. |
| **Eval** | A repeatable test that measures some aspect of AI behaviour. |
| **Equal opportunity** | A fairness metric: similar approval rates among people who qualify, across groups. |
| **Failure mode** | A named, specific way the system goes wrong ("invents warranty terms"). |
| **Golden set** | Curated test cases with known good answers. |
| **Groundedness / faithfulness** | Whether every claim in an answer is supported by the provided sources. |
| **Guardrail** | A check before or after the model that blocks or fixes unwanted input/output. |
| **Hallucination** | A confident output that is false or unsupported. |
| **Hit rate@k** | Whether any relevant document appears in the top k search results. |
| **LLM-as-a-judge** | Using an LLM, with a rubric prompt, to grade outputs. Must be validated against humans. |
| **McNemar's test** | Statistical test for paired pass/fail results - is version B really better than A? |
| **MRR** | Mean reciprocal rank: average of 1 / position of the first relevant result. |
| **Non-determinism** | Same input, different outputs across runs. |
| **Open coding** | Writing free-text notes on what went wrong in each trace, without categories. |
| **pass@k** | Chance that at least one of k attempts succeeds. |
| **pass^k** | Chance that all k attempts succeed - a reliability measure. |
| **Precision@k / Recall@k** | Share of top-k results that are relevant / share of all relevant items found in the top k. |
| **Prompt injection** | Input (direct or hidden in content) that makes the model follow an attacker's instructions. |
| **RAG** | Retrieval-augmented generation: search documents, then let the model answer from them. |
| **Red-teaming** | Deliberately attacking a system to find weaknesses before real attackers do. |
| **Regression set** | Test cases from past failures, kept to make sure they stay fixed. |
| **Rubric** | Written rules that define pass/fail for a failure mode, with examples. |
| **Simulated user** | An LLM playing a user persona to generate multi-turn test conversations. |
| **Temperature** | Setting that controls randomness of the output. Lower = more predictable, not fully deterministic. |
| **Theoretical saturation** | The point where reading more traces stops revealing new failure modes. |
| **TPR / TNR** | True positive / true negative rate - how often a judge agrees with humans on passes / on failures. |
| **Trace** | The full record of one request: inputs, retrieved chunks, tool calls, outputs, metadata. |
| **Trajectory** | The sequence of steps and tool calls an agent took. |
