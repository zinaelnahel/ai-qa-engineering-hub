---
module: m7
number: 7
minutes: 40
level: Advanced
reviewed: 2026-12-18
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
 {"q": "The agent says 'Your return is created'. How do you verify?", "options": ["Trust the message", "Check the tool log or database for the created return", "Ask an LLM judge if it sounds right", "Count the words"], "answer": 1, "why": "Check the end state with code; agents can claim success without acting.", "topic": "Three levels of checks"},
 {"q": "Which check is usually the most important for an agent?", "options": ["Trajectory length", "End state", "Politeness", "Token count"], "answer": 1, "why": "End state is what users care about; trajectory checks help diagnose failures.", "topic": "Three levels of checks"},
 {"q": "Why not require one exact sequence of tool calls?", "options": ["It's too slow", "Several valid paths often exist, so check constraints instead", "Tools are random", "It's illegal"], "answer": 1, "why": "Constraints like 'look up before create' and 'no repeats' allow valid variation.", "topic": "Three levels of checks"},
 {"q": "The agent calls create_return with order 4471 when the user said 4417. Which failure is it?", "options": ["Loop", "Wrong arguments", "Gave up too early", "Over-refusal"], "answer": 1, "why": "Right tool, wrong argument: a tool-call argument check catches it.", "topic": "Typical agent failures"},
 {"q": "The agent calls lookup_order 9 times in a row. What check catches this?", "options": ["A trajectory constraint such as 'no repeated calls' or a step budget", "A spelling check", "A tone judge", "Nothing"], "answer": 0, "why": "Loops are trajectory failures; constrain repeats and steps.", "topic": "Typical agent failures"},
 {"q": "What is a simulated user?", "options": ["A test account", "An LLM playing a customer with a persona and goal", "A load-testing tool", "A human tester"], "answer": 1, "why": "Simulated users let you run many multi-turn conversations automatically.", "topic": "Multi-turn conversations"},
 {"q": "What's the main risk of simulated users?", "options": ["They're too slow", "They may behave unlike real users", "They cost nothing", "They can't use tools"], "answer": 1, "why": "Seed them from real conversations and read transcripts to keep them honest.", "topic": "Multi-turn conversations"},
 {"q": "Where should agent evals that issue refunds run?", "options": ["Against production systems", "In a sandbox with fake data", "On a developer's personal account", "Nowhere"], "answer": 1, "why": "Agents take real actions, so test them in sandboxes.", "topic": "Typical agent failures"},
 {"q": "In the module's sequence diagram, what must happen BEFORE the agent calls create_return?", "options": ["Nothing", "lookup_order confirms the order exists and is eligible", "The agent apologises", "The user restarts the chat"], "answer": 1, "why": "Eligibility is checked first: a trajectory constraint you can test.", "topic": "The picture"}
]
</script>
</div>

<div data-widget="complete" data-module="m7"></div>

## References & further reading

- [τ-bench: tool-agent-user interaction benchmark](https://arxiv.org/abs/2406.12045)
- [Why Do Multi-Agent LLM Systems Fail? (MAST)](https://arxiv.org/abs/2503.13657)
- [OWASP Top 10 for Agentic Applications](https://genai.owasp.org/2025/12/09/owasp-top-10-for-agentic-applications-the-benchmark-for-agentic-security-in-the-age-of-autonomous-ai/) - security risks specific to agents (December 2025)
- [Inspect AI](https://inspect.aisi.org.uk/) - UK AI Security Institute's framework, good for agent evals in sandboxes
