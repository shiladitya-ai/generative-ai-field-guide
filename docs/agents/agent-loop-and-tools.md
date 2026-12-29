# The Agent Loop and Tools — Perceive, Plan, Act, Observe

Every agent, from a weekend script to a frontier coding system, runs the same heartbeat. It is called the [agent loop](../../GLOSSARY.md#agent-loop):

1. **Perceive** — gather the current state: the goal, history, tool results so far.
2. **Plan** — the model decides the next action. Often just one step, not a grand master plan.
3. **Act** — call a tool, or produce the final answer.
4. **Observe** — read what *actually* happened. Not what was hoped. Reality.
5. Repeat until done, stuck, or out of budget.

![Diagram: the agent loop cycling through perceive, plan, act, observe with tools and guardrails](../../assets/agent-loop.svg)

![Animation: one agent loop turn at a time — tool call, observation, next decision](../../assets/agent-loop.gif)

The magic is step 4. A one-shot model guesses once. A looping agent guesses, *checks against reality*, and corrects. That is how a model that is right 70% of the time per step can still finish tasks: errors get caught by observations, not shipped.

## A worked example: fix the failing build

Goal: "CI is red on main. Fix it." Watch the loop turn:

| Turn | Plan (model decides) | Act (tool call) | Observe (reality replies) |
|---|---|---|---|
| 1 | See the failure | `run_tests()` | `error CS0246: type 'OrderDto' not found` in `Checkout.cs:42` |
| 2 | Find where OrderDto lives | `search_code("class OrderDto")` | Found in `Billing/OrderDto.cs`, namespace `Billing` |
| 3 | It is a missing using directive | `edit_file("Checkout.cs", add "using Billing;")` | Edit applied |
| 4 | Verify | `run_tests()` | Build passes. 1 test fails: `Checkout_Total` expected 59.99, got 60.00 |
| 5 | New problem: rounding. Inspect | `read_file("Checkout.cs", lines 40-70)` | Tax added before discount; spec says discount first |
| 6 | Fix order of operations | `edit_file(...)` | Edit applied |
| 7 | Verify again | `run_tests()` | All 214 tests green |
| 8 | Done. Report | Final answer | Summary + diff for human review |

Eight turns, two distinct bugs, zero human steering. Notice turn 4: the observation *changed the plan*. That is the loop earning its keep. A single-shot answer would have stopped after turn 3 and declared victory over a still-red build.

Real numbers to expect: a task like this might take 5–30 tool calls, 20k–200k tokens of context churn, and 1–10 minutes. That cost is why budgets exist (below).

## Anatomy of a tool call

[Tool calling](../../GLOSSARY.md#tool-calling-function-calling) is how the model touches the world. Each tool is described to the model with a **schema** — name, purpose, typed arguments:

```json
{
  "name": "search_code",
  "description": "Search the repository for a text pattern. Returns file:line matches.",
  "parameters": {
    "pattern": {"type": "string"},
    "max_results": {"type": "integer", "default": 20}
  }
}
```

The model replies not with prose but with a structured call: `search_code(pattern="class OrderDto")`. Your code — the harness — validates the arguments, runs the tool, and feeds the result back as an observation. The model never executes anything itself. It *requests*; the harness *decides and does*. That separation is where all safety lives.

Good tool design rules:

- **Few, sharp tools beat many vague ones.** Ten clear tools outperform fifty overlapping ones; the model picks wrong less often.
- **Descriptions are prompts.** "Search code" is weak. "Search the repository; returns file:line; use before editing" teaches usage.
- **Return observations, not dumps.** A 5,000-line file as a tool result floods the context. Return the relevant slice, plus how to get more.
- **Make errors informative.** `error: file not found` teaches nothing. `error: 'Checkot.cs' not found; similar: Checkout.cs` lets the model self-correct in one turn.

## Errors are observations, not exceptions

In normal software, an error stops the program. In an agent, an error is *information for the next turn*. The build error in turn 1 was not a crash; it was the most useful message in the whole run.

So harness code should catch tool failures and return them as text the model can reason about: what failed, why, and what to try instead. Only truly fatal problems — budget exhausted, permission denied on a required action — should end the run, and even then the agent should report where it got stuck.

## Stopping: budgets and loop guards

An agent that cannot stop is a liability with an [API](../../GLOSSARY.md#api-application-programming-interface) key. Every serious harness enforces:

- **Step budget:** max tool calls (say 30). Hit it → stop and report progress.
- **Token/cost budget:** max spend per run. Agents can burn $10 discovering a $0.10 answer.
- **Time budget:** wall-clock limit, especially for scheduled runs.
- **Loop guard:** same tool, same arguments, same result, three times → force a strategy change or stop. Models love retrying identical failing calls.
- **Success check:** a [deterministic verifier](../../GLOSSARY.md#deterministic-verifier) where possible — tests pass, file exists, schema valid. "The model feels done" is the weakest stopping signal. "The tests are green" is the strongest.

## Parallel tool calls

When next steps are independent — read three files, search two patterns — the model can request them in one turn and the harness runs them together. This cuts latency a lot: five 2-second searches become one 2-second batch. The rule: parallelize reads freely; serialize writes that depend on each other. Editing a file you have not read yet is how agents create the bugs they then heroically fix.

> **3 things to remember**
> 1. The loop is perceive → plan → act → observe. Observations from reality are what make agents reliable.
> 2. The model requests tool calls; the harness validates, executes, and can refuse. Safety lives in that gap.
> 3. Budgets and verifiers decide when to stop — never the model's confidence alone.

**Go deeper:** [Agents and harnesses guide](../07-agents-and-harnesses.md) · [MCP explained](mcp-explained.md) · [Glossary: Agent Loop](../../GLOSSARY.md#agent-loop)
