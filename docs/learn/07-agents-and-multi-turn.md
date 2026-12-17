---
module: m7
number: 7
minutes: 40
level: Advanced
reviewed: 2026-12-17
---

# 7 · Agents & multi-turn

<div class="aiqa-tldr" markdown>
**TL;DR** - Agents take actions, so check the **end state** first (did the return really get created?), then the **tool calls** (right tool, right arguments) and the **trajectory** (sensible order, no loops). For conversations, test whole dialogues - often with a **simulated user**.
</div>

## The picture

```mermaid
sequenceDiagram
    participant U as User
    participant A as Agent
    participant T1 as lookup_order
    participant T2 as create_return
    U->>A: I want to return my Volt City, order 4417
    A->>T1: lookup_order(id=4417)
    T1-->>A: delivered 12 days ago, eligible
    A->>U: You're within 30 days. Reason for return?
    U->>A: Too heavy for my stairs
    A->>T2: create_return(id=4417, reason="weight")
    T2-->>A: return R-889 created
    A->>U: Done! Label sent, reference R-889.
```

## Three levels of checks

| Level | Question | Example check |
|---|---|---|
| **End state** | Did the world end up right? | Database has return R-… for order 4417 ✅ (code) |
| **Tool calls** | Right tool, valid arguments? | `create_return` called once with `id=4417` (code) |
| **Trajectory** | Sensible path? | Looked up order *before* creating return; no repeated calls; ≤ 6 steps |
| **Communication** | Did it tell the user correctly? | Reference number in final message matches tool result |

Start with **end state** - it's what the customer cares about. Check the trajectory when end states fail, or when the path itself matters (cost, safety, compliance).

## Typical agent failures

- **Claims success without doing it** - "Your return is created!" but `create_return` was never called. Always compare the message to the tool log.
- **Wrong arguments** - right tool, wrong order ID.
- **Loops** - calls the same tool again and again.
- **Skips required steps** - creates the return without checking eligibility.
- **Gives up too early** or **asks for info already given**.

Research taxonomies such as MAST group multi-agent failures into system design issues, inter-agent misalignment and task verification problems - a useful checklist for your own error analysis.

## Multi-turn conversations

Many failures only appear after several turns: the bot forgets what you said, contradicts itself or gets talked into things.

**Simulated users**: an LLM plays the customer with a persona and goal ("impatient commuter, wants a refund for a bike outside the return window"). Run many conversations, then evaluate the transcripts.

```mermaid
flowchart LR
    P["Persona + goal<br/>(scenario)"] --> SU[Simulated user LLM]
    SU <-->|turns| BOT[Your agent]
    BOT --> TR[Transcript + tool log]
    TR --> CH[Checks: end state,<br/>policy, consistency]
```

!!! tip "Keep it honest"
    Simulated users are useful for scale, but check that they behave like real users. Read some transcripts, and seed scenarios from real conversations.

## Spot it yourself

The [Spot the failure game](../play/spot-the-failure.md) includes agent traces with tool steps. Can you find the "claimed success" bug?

!!! warning "Common mistakes"
    - Only judging the final message; never checking the tool log or database.
    - Requiring one exact trajectory - many paths can be valid. Check constraints instead.
    - Testing single turns only.
    - Running agent evals against real production systems - use sandboxes.

## Quiz

<div data-widget="quiz" data-quiz="m7">
<script type="application/json">
[
 {"q": "The agent says 'Your return is created' - how do you verify?",
  "options": ["Trust the message", "Check the tool log / database for the created return", "Ask an LLM judge if it sounds right", "Count the words"],
  "answer": 1,
  "why": "Check the end state with code. Agents can claim success without acting."},
 {"q": "Which check is usually the most important for an agent?",
  "options": ["Trajectory length", "End state", "Politeness", "Token count"],
  "answer": 1,
  "why": "End state is what users care about. Trajectory checks help diagnose failures."},
 {"q": "What is a simulated user?",
  "options": ["A test account", "An LLM playing a customer with a persona and goal", "A load-testing tool", "A human tester"],
  "answer": 1,
  "why": "Simulated users let you run many multi-turn conversations automatically."},
 {"q": "Why not require one exact sequence of tool calls?",
  "options": ["It's too slow", "Several valid paths often exist - check constraints instead", "Tools are random", "It's illegal"],
  "answer": 1,
  "why": "Constraints like 'lookup before create' and 'no repeats' allow valid variation."}
]
</script>
</div>

<div data-widget="complete" data-module="m7"></div>

## References & further reading

- [τ-bench: tool-agent-user interaction benchmark](https://arxiv.org/abs/2406.12045)
- [Why Do Multi-Agent LLM Systems Fail? (MAST)](https://arxiv.org/abs/2503.13657)
- [Inspect AI](https://inspect.aisi.org.uk/) - UK AI Security Institute's framework, good for agent evals in sandboxes
