# Agent Harness and Software Factory — The Machine Around the Model

A model alone is an engine on a workbench. It can think, but it cannot safely *do* anything. The [agent harness](../../GLOSSARY.md#agent-harness) is everything around the engine: the loop that runs it, the tools it may touch, the policy that says no, the verifier that checks its work, the trace that records everything, and the budget that stops it. Same model, better harness, dramatically better results.

![Software factory stations](../../assets/software-factory.svg)

## The parts of a harness

| Part | Job in plain words |
|---|---|
| [Agent loop](../../GLOSSARY.md#agent-loop) | Think → act → observe → repeat, with a guaranteed stop |
| Tools | Typed, permissioned actions: read file, run tests, open PR — via [tool calling](../../GLOSSARY.md#tool-calling-function-calling) / [MCP](../../GLOSSARY.md#mcp-model-context-protocol) |
| Policy | Deterministic rules: allowed paths, forbidden commands, approval tiers |
| [Deterministic verifier](../../GLOSSARY.md#deterministic-verifier) | Code that checks results: build passes, tests green, schema valid |
| Trace | Every prompt, tool call, and decision logged for replay and audit |
| Budget | Token, time, and money caps per run — enforced by code, not by asking nicely |
| Memory / context | What the agent sees: task, relevant files, retrieved docs, prior results |

Notice what is *not* on the list: a bigger model. Most production agent failures are harness failures — no stop condition, no verifier, tools too broad, context stuffed with junk.

## The core rule: agents propose, deterministic systems decide

Models are probabilistic: usually right, sometimes confidently wrong. Code is deterministic: same input, same verdict. A good harness lets the agent **propose** (a patch, a plan, a reply) and lets deterministic systems **decide** (tests pass or fail, policy allows or blocks, schema validates or rejects).

This one rule turns "the AI said it works" into "the build is green, here is the log." It is the difference between a demo and a system you can run unattended.

## Stations: a factory, not a free-for-all

A [software factory](../../GLOSSARY.md#software-factory) breaks work into [stations](../../GLOSSARY.md#station) — small steps with narrow contracts. Each station has: defined inputs (a work order), one job, defined outputs (a packet), and its own verifier and quality gate.

A **work order** is the durable ticket for a job: goal, acceptance criteria, constraints, budget, and current state. Because it is written down, work can pause, resume, and be audited — unlike a chat thread.

Worked flow, ticket to pull request:

```mermaid
flowchart LR
    T["Ticket /<br/>work order"] --> P["Plan station<br/>files + approach"]
    P --> C["Code station<br/>draft patch"]
    C --> V{"Verifier<br/>build + tests"}
    V -->|"fail: error log"| C
    V -->|"pass"| R["Review station<br/>defects + risks"]
    R --> PR["Draft PR<br/>human merges"]
```

1. **Plan** reads the ticket and codebase, outputs affected files and approach. Verifier: every named file exists.
2. **Code** writes the patch. Verifier: build + tests actually run, results attached.
3. **Repair loop:** on failure, the error log goes back to the code station — capped at, say, 3 attempts, then escalate to a human with the full trace.
4. **Review** hunts defects with read-only tools. Verifier: findings cite file:line evidence.
5. **Draft PR:** the factory opens a *draft* pull request. A human merges. Autonomy ends where irreversibility begins.

## Validation before autonomy

Do not grant freedom and then measure. Measure first, then grant freedom in steps — the [autonomy ladder](../../GLOSSARY.md#autonomy-ladder): suggest → draft with approval → act within guardrails → act and report. A station climbs only after holding its gate on real work, e.g. 50 consecutive runs with verifier pass and no human corrections. One bad week sends it back down. Autonomy is earned per station, never granted to "the agent" as a whole.

## Token economics: cost per accepted change

Raw token price is the wrong metric. The right one is [token economics](../../GLOSSARY.md#token-economics) per accepted result:

- A cheap model needing 6 repair loops at 30k tokens each = 180k tokens per fix.
- A stronger model succeeding first try at 40k tokens = 40k per fix — and faster.

Count everything: planning, retries, review, failed runs. Then optimize the biggest term — usually retries and bloated context, not the model choice. Local small models shine here: a fine-tuned 4B model repairing build breaks at near-zero marginal cost, escalating only hard cases to a cloud model.

## Companion projects

This guide's sibling repos explore the factory hands-on: [slm-agent-harness](https://github.com/shiladitya-ai/slm-agent-harness) (a local small model inside a measured harness, station by station) and [ai-software-factory](https://github.com/shiladitya-ai/ai-software-factory) (the vendor-neutral reference architecture).

> **3 things to remember**
> 1. The harness — loop, tools, policy, verifier, trace, budget — decides reliability more than the model does.
> 2. Agents propose; deterministic systems decide. No verifier, no unattended run.
> 3. Autonomy is earned per station by holding a measured gate; measure cost per accepted change.

**Go deeper:** [Multi-agent systems](multi-agent-systems.md) · [Agent safety and approvals](agent-safety-and-approvals.md) · [Agents and harnesses guide](../07-agents-and-harnesses.md) · [Glossary](../../GLOSSARY.md#agent-harness)
