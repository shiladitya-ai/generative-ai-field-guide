# Agents — The Simple Guide

An **agent** is an AI model that does not just answer. It works toward a goal, step by step, using tools, checking its own results, and deciding what to do next.

## The one-picture idea

Think of a new intern with a laptop.

- The **model** is the intern's brain. Smart, fast, sometimes confidently wrong.
- **Tools** are the laptop, the phone, and the office keys. Files, search, code, email, [APIs](../../GLOSSARY.md#api-application-programming-interface).
- The **loop** is the work habit: look, decide, act, check the result, repeat.
- **Memory** is the notebook. Notes from this task, and lessons from old ones.
- **Guardrails** are the manager's rules. "Ask before spending money. Never delete production data."

A chatbot is the intern answering questions in a meeting. An agent is the intern you hand a ticket to — and come back to find the work done, or a clear report of where it got stuck.

```mermaid
flowchart LR
    G["Goal<br/>(your ticket)"] --> M["Model<br/>(the brain)"]
    M --> T["Tools<br/>(hands: files, search, code)"]
    T --> O["Observation<br/>(what actually happened)"]
    O --> M
    M --> R["Result<br/>+ report"]
    H["Memory + guardrails<br/>(notebook + manager's rules)"] -.-> M
```

## Chatbot vs copilot vs agent

These three words get mixed up. The real difference is **who drives, and for how long**.

| | Chatbot | Copilot | Agent |
|---|---|---|---|
| You give it | A question | A task, step by step | A goal |
| It does | Replies with text | Suggests; you accept or reject | Plans, acts, checks, retries |
| Tools | Usually none | Some, inside your app | Many, across systems |
| Runs for | Seconds | While you watch | Minutes to hours |
| Example | "What is a [KV](../../GLOSSARY.md#kv-cache-key-value-cache) cache?" | Autocomplete in your editor | "Fix the failing build and open a PR" |

None of these is "better." A chatbot is right for questions. A copilot is right when you want to stay in the driver's seat. An [agent](../../GLOSSARY.md#agent) earns its keep when the path to the goal is not known in advance — when step 3 depends on what step 2 finds.

## Map of this folder

| Page | Question it answers |
|---|---|
| [What is an agent?](what-is-an-agent.md) | A definition that survives the hype — and when not to use one |
| [The agent loop and tools](agent-loop-and-tools.md) | Perceive, plan, act, observe — with a worked build-fix example |
| [MCP explained](mcp-explained.md) | The USB-C plug for tools: host, client, server, safety |
| [Agent memory](agent-memory.md) | Working, episodic, semantic, procedural — mapped to real storage |
| [Multi-agent systems](multi-agent-systems.md) | When several agents beat one — and when they just add cost |
| [Agent harness and software factory](agent-harness-and-software-factory.md) | The scaffolding that makes agents reliable at scale |
| [Agent safety and approvals](agent-safety-and-approvals.md) | Permissions, approval gates, prompt injection, sandboxes |
| [Evaluating agents](evaluating-agents.md) | Golden tasks, success rates, cost per accepted result |

## A tiny example

You say: "The build broke. Fix it."

A chatbot explains common build errors. An agent runs the build, reads the error, opens the file, edits the code, runs the build again, sees a *different* error, fixes that too, runs the tests, and reports: "Two fixes, tests green, here is the diff." Same brain. The loop, the tools, and the checking are what changed.

That checking matters. An agent that cannot verify its work is just a chatbot with hands. The whole craft of this folder is making the loop trustworthy: good tools, honest observations, budgets, approvals, and evals.

> **3 things to remember**
> 1. Agent = model + tools + loop + memory + guardrails. Remove one and it degrades fast.
> 2. The loop is the product: act, observe reality, adjust. One-shot answers are not agency.
> 3. Autonomy is a dial, not a switch. Earn more of it with measured success, not demos.

**Go deeper:** [Agents and harnesses guide](../07-agents-and-harnesses.md) · [Evaluation, safety, observability](../09-evaluation-safety-observability.md) · [Glossary](../../GLOSSARY.md)
