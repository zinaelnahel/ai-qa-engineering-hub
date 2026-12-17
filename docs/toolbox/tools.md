# 🛠️ Tools map

Tools change fast - the [news page](../news/index.md) tracks new releases of the open-source ones below every day. **Pick tools after you know your failure modes**, not before.

```mermaid
flowchart LR
    subgraph Build[" Run evals "]
      DE[DeepEval]
      PF[promptfoo]
      RG[Ragas]
      IN[Inspect AI]
      LH[lm-evaluation-harness]
    end
    subgraph Observe[" Trace & review "]
      LF[Langfuse]
      PX[Arize Phoenix]
      LS[LangSmith]
      BT[Braintrust]
    end
    subgraph Attack[" Red-team "]
      PFR[promptfoo red team]
      GA[garak]
      PY[PyRIT]
    end
    Build --> Observe --> Attack
```

| Tool | Best for | Open source? | Language |
|---|---|---|---|
| [pytest](https://docs.pytest.org/) | Your own code checks - often all you need to start | Yes | Python |
| [DeepEval](https://github.com/confident-ai/deepeval) | pytest-style LLM tests with many ready metrics | Yes | Python |
| [promptfoo](https://github.com/promptfoo/promptfoo) | Prompt/model comparisons in YAML, CI, red-teaming | Yes | Node / CLI |
| [Ragas](https://github.com/explodinggradients/ragas) | RAG metrics, test set generation | Yes | Python |
| [Inspect AI](https://github.com/UKGovernmentBEIS/inspect_ai) | Rigorous evals, agents in sandboxes | Yes | Python |
| [lm-evaluation-harness](https://github.com/EleutherAI/lm-evaluation-harness) | Benchmarking models on standard tasks | Yes | Python |
| [Langfuse](https://github.com/langfuse/langfuse) | Tracing, datasets, annotation, prompt management | Yes (self-host) | Any |
| [Arize Phoenix](https://github.com/Arize-ai/phoenix) | Tracing & evals via OpenTelemetry | Yes | Python |
| [LangSmith](https://docs.smith.langchain.com/) | Tracing & evals, LangChain ecosystem | No | Any |
| [Braintrust](https://www.braintrust.dev/docs) | Eval experiments, review UI | No | Any |
| [garak](https://github.com/NVIDIA/garak) | LLM vulnerability scanning | Yes | Python |
| [PyRIT](https://github.com/Azure/PyRIT) | Red-teaming automation | Yes | Python |

!!! tip "A sensible starter stack"
    **pytest** for code checks + **one tracing tool** (Langfuse or Phoenix) + a **notebook or simple annotation UI** for error analysis. Add a framework when you feel the pain it solves.

!!! info "No vendor ranking"
    This table describes what tools are for, not which is "best". Try two on the same small dataset and decide.
