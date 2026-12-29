# Multi-Agent Systems — A Team of Specialists, Not One Genius

One agent with one huge prompt is like one employee doing research, coding, review, and support in the same breath. It works for small jobs. For big jobs you hire a team: each person gets a clear role, a clean desk, and a written handoff. A [multi-agent system](../../GLOSSARY.md#multi-agent-system) does the same with models.

![Multi-agent patterns](../../assets/multi-agent.svg)

## Why split at all?

Three honest reasons:

1. **Context isolation.** Every agent has a [context window](../../GLOSSARY.md#context-window) — its desk. One agent reading 200 files fills the desk with noise, and quality drops ([context rot](../../GLOSSARY.md#context-rot)). A [subagent](../../GLOSSARY.md#subagent) that reads 200 files and returns a 10-line summary keeps the main desk clean.
2. **Specialization.** A reviewer with a reviewer prompt, reviewer tools, and no write access reviews better than a generalist told to "also check your work." Narrow roles mean narrow prompts, narrow tools, fewer mistakes.
3. **Parallelism.** Five independent research questions can run at the same time. Wall-clock time drops from 5 × 2 minutes to about 2 minutes — if the questions are truly independent.

If none of these apply, one agent is simpler and cheaper. Splitting is a tool, not a trophy.

## The four common patterns

| Pattern | Shape | Wins when | Fails when |
|---|---|---|---|
| Supervisor / worker | One [orchestrator](../../GLOSSARY.md#orchestrator) delegates, workers report back | Tasks split into independent pieces; one brain must stay coherent | Supervisor becomes a bottleneck or a single point of confusion |
| Pipeline / stations | Output of one [station](../../GLOSSARY.md#station) feeds the next | Work has natural stages: plan → code → test → review | Stages are tightly coupled and need constant back-and-forth |
| Debate / panel | Several agents argue, a judge decides | Judgment calls: design choices, risk review, grading | Facts are checkable — just check them instead of voting |
| Swarm | Many peers, no center, shared board | Exploration: search, brainstorming, fuzzing | Anything needing accountability or a single final answer |

```mermaid
flowchart LR
    U["User task"] --> S["Supervisor<br/>(plans, delegates)"]
    S --> W1["Worker A<br/>research"]
    S --> W2["Worker B<br/>code"]
    S --> W3["Worker C<br/>review"]
    W1 --> H["Handoff packets<br/>(structured results)"]
    W2 --> H
    W3 --> H
    H --> S
    S --> A["Final answer"]
```

## Handoff packets: the written brief

Agents should not pass raw chat history to each other. They pass a **handoff packet**: a small structured record — task, inputs, result, evidence (file paths, test output, links), open questions, confidence. Think of a hospital handoff note, not a corridor conversation.

A good packet lets the receiver act without re-reading everything. A bad handoff ("done, looks fine") forces the supervisor to either trust blindly or redo the work — both expensive.

## Coordination is not free: the token math

Every agent re-reads its instructions and context. Costs multiply:

- One agent, one task: about 20k tokens in, 2k out.
- Supervisor + 4 workers: supervisor 15k + each worker 20k in / 2k out + supervisor reads 4 summaries ≈ 100k+ tokens for the same job.

That is roughly **5× the tokens**. It is worth it when parallelism saves real time, isolation prevents real errors, or specialization catches real defects. It is waste when one agent could have done it in one pass. Measure cost per accepted result, not cost per call — see [evaluating agents](evaluating-agents.md).

## Shared state vs messages

Two ways for agents to coordinate:

- **Messages:** agents send packets to each other. Simple, auditable, but can become a telephone game.
- **Shared state:** agents read/write a common store — files, a task board, a database. Better for long jobs and resumability; needs locking and versioning so two agents do not overwrite each other.

Production systems usually mix both: messages for control ("your turn, here is the brief"), shared files for artifacts ("the draft is at `report.md`, commit abc123").

## Talking across systems: A2A

Inside one program, agents call each other with function calls. Across companies or products, they need a protocol. [A2A (Agent-to-Agent Protocol)](../../GLOSSARY.md#a2a-agent-to-agent-protocol) standardizes how agents advertise skills, receive tasks, stream progress, and return artifacts — the way [MCP](../../GLOSSARY.md#mcp-model-context-protocol) standardizes how agents call tools. Rule of thumb: MCP connects agents to tools; [A2A](../../GLOSSARY.md#a2a-agent-to-agent-protocol) connects agents to agents.

## A tiny example

"Audit this repo for security issues." One agent: reads files until its context is full, forgets the first half, reports shallow findings. Team version: supervisor lists 5 areas; 5 workers each audit one area with read-only tools and return packets with file:line evidence; a reviewer worker tries to disprove each finding; supervisor merges survivors into one report. More tokens, far better recall, and every claim carries evidence.

> **3 things to remember**
> 1. Split for context isolation, specialization, or parallelism — otherwise one agent wins.
> 2. Handoffs are structured packets with evidence, never raw chat or "looks fine."
> 3. Coordination multiplies tokens (often ~5×); pay it only when it buys measured quality or time.

**Go deeper:** [Agent harness and software factory](agent-harness-and-software-factory.md) · [Agents and harnesses guide](../07-agents-and-harnesses.md) · [Glossary](../../GLOSSARY.md#multi-agent-system)
