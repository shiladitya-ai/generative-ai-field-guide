# 07 · Agents and Harnesses


> **In simple words:** An agent is a worker. The harness is its manager: tools, budgets, approvals, safety checks, and a record of everything it did.

> Terms in **bold** are defined in the [Glossary](../GLOSSARY.md).

![Agent harness: loop, tools, policy, verifier, budgets, trace, and approvals](../assets/guide-agents.svg)

## Chatbot vs workflow vs agent

| | Chatbot | Workflow | Agent |
|---|---------|----------|-------|
| Control flow | Human each turn | Fixed code path | Model chooses next step in a loop |
| Example | "Explain this error" | Nightly report pipeline | "Fix the failing build" — reads errors, edits, re-runs |
| Predictability | High | Highest | Lowest — needs a harness |

An **agent** = model + tools + loop + state, pursuing a goal. A **harness**
is everything around the model that makes that safe and measurable: policy,
budgets, approvals, verifiers, tracing, sandboxing. Slogan from the sister
project: *agents propose, deterministic systems decide.*

## The agent loop

```mermaid
flowchart TD
    Goal["Goal + constraints + budget"] --> Think["Model decides next action"]
    Think --> Tool{"Tool call?"}
    Tool -->|yes| Policy["Policy check: allowed? approval needed?"]
    Policy --> Exec["Execute tool in sandbox"]
    Exec --> Observe["Observation (untrusted data, fenced)"]
    Observe --> Think
    Tool -->|final answer| Verify["Deterministic verifier + eval gate"]
    Verify -->|pass| Done["Done: report with trace"]
    Verify -->|fail| Think
```

Loop guards are harness responsibilities, not model promises: max steps,
max tokens/cost, wall-clock timeout, repeated-action detection, and a forced
final answer when budget runs out. Stopping must be *guaranteed by code*.

## Tool calling

**Tool calling** (function calling): the model emits structured JSON
(JavaScript Object Notation) naming a tool + arguments; your code validates
against a schema, executes, and returns the result as an observation.

Example tools for a coding agent: `read_file(path)`, `search_code(query)`,
`run_build()`, `apply_patch(diff)`. Design rules: narrow tools, read-only by
default, workspace-jailed paths, idempotent where possible, errors returned
as data the model can react to.

## MCP and A2A: standard interfaces

- **Model Context Protocol ([MCP](../GLOSSARY.md#mcp-model-context-protocol))**: an open protocol (JSON-RPC over stdio or
  HTTP) by which hosts (IDEs (Integrated Development Environments), agent
  harnesses) discover and call tools/resources/prompts from **MCP servers**.
  Example: one MCP server exposing `search_docs` works in every MCP host —
  write the integration once. Treat third-party MCP servers as untrusted
  code: pin versions, least-privilege credentials, review tool descriptions
  (they enter the model's context).
- **Agent2Agent ([A2A](../GLOSSARY.md#a2a-agent-to-agent-protocol))**: protocol for agents to delegate tasks to other
  agents across systems, with capability cards and task lifecycle.
- Also standardize: `AGENTS.md` (repo instructions for agents), git, CI
  (Continuous Integration), [OpenTelemetry](../GLOSSARY.md#opentelemetry) traces ([09](09-evaluation-safety-observability.md)).

## Planning, reflection, multi-agent patterns

| Pattern | Idea | Example | Watch out |
|---------|------|---------|-----------|
| Plan-and-execute | Plan first, then steps | Migration plan → per-file edits | Plan goes stale; replan on failure |
| Reflection / self-critique | Model reviews own output | Reviewer pass on a patch | Same-model blind spots; prefer deterministic verifier |
| Router + specialists | Triage to expert agents/stations | Repair vs review vs docs station | Routing errors; keep fallback |
| Parallel workers | Independent subtasks concurrently | Review 20 files in parallel | Cost multiplies; merge conflicts |
| Supervisor | One agent coordinates others | Factory orchestrator over stations | Complexity; start single-agent |

## Harness responsibilities

| Responsibility | Mechanism | Example |
|----------------|-----------|---------|
| Policy | Allow/deny lists, risk tiers | `run_shell` denied; `read_file` allowed |
| Budgets | Steps/tokens/cost/time caps | 20 steps, 100K tokens, $1 per run |
| Approvals | Human-in-the-loop (HITL) for risky actions | Approve patch before apply; hash-bound approval so approved ≠ applied drift |
| Verification | Deterministic checks | Build passes, tests pass, schema valid |
| Tracing | Structured log per step | JSONL (JSON Lines) trace: prompt hash, tool, tokens, latency |
| Sandbox | Filesystem/network isolation | Workspace jail; no network by default |
| Memory | Scoped, inspectable | [06](06-rag-context-memory.md) memory types |

## Autonomy ladder

Grant autonomy per station, earned by measured reliability:

1. **Suggest** — model proposes, human does everything.
2. **Draft** — model produces artifact (patch/PR (Pull Request) draft), human approves.
3. **Act with approval** — executes after human OK on risky steps.
4. **Act autonomously, verified** — verifier gate + audit trail; e.g. only
   after a station holds its eval gate for 50 consecutive runs.
5. **Fully autonomous** — rare, narrow, reversible domains only.

## Software factory stations

A **software factory** decomposes delivery into stations with narrow
contracts, each with inputs, outputs, acceptance criteria, and evals:
intake → readiness → plan → implement/repair → review → test → security →
release → learn. Failures feed back as new eval cases ("every failure
teaches"). See the sister repo
[ai-software-factory](https://github.com/shiladitya-ai/ai-software-factory).

## Worked example: build-break repair station

1. Input: a repo whose build fails; golden task with known break.
2. Station prompts a local [SLM](../GLOSSARY.md#slm-small-language-model) with compiler errors + file content, requiring
   schema-constrained JSON: `{"root_cause": ..., "patched_file_content": ...}`.
3. Policy: patch applies only inside the task workspace; human approval (or
   `--yes` in eval mode) before writing.
4. Verifier: `dotnet build` must pass *and* identifiers must be preserved
   (anti-gaming guard against degenerate stub files that compile by deleting
   the program).
5. Trace logs attempts, tokens, latency. Measured baseline for a 4B local
   model on 50 such tasks: 45/50 — with one category at 0/5 becoming the
   fine-tuning target ([05](05-training-and-fine-tuning.md)).

Run `examples/agent_loop.py` for a dependency-free loop with tool registry,
step budget, validation, and trace log.

## Worked example and failure modes

A build-repair agent gets a failing repo: it reads the compiler error (observation), patches one file (tool call), runs `dotnet build` (deterministic verifier), and stops when green or after 12 steps / 60k tokens. Baseline: 45/50 tasks repaired, median 4 tool calls, ~18k tokens per accepted repair. The harness — not the model — enforces the step budget, workspace jail, approval for writes outside scope, and a trace you can replay. Autonomy rises only after 50 consecutive gate passes.

Price agents per accepted outcome: total tokens, tool calls, wall-clock, and human review minutes divided by tasks that pass the verifier. A cheap model that needs three retries and heavy review often costs more than a stronger model that lands first try. That single metric — cost per accepted change — keeps model choice, autonomy level, and harness investment honest as all three evolve.

| Symptom | Cause | Fix |
|---|---|---|
| Agent loops forever | No stopping condition/budget | Step + token caps; loop detection; force-final |
| Tool call malformed | Weak schema adherence (small model) | Schema-constrained decoding; repair retries |
| Deletes/edits wrong files | Blast radius too large | Workspace jail; approval tiers; dry-run diffs |
| Prompt injection via tool output | Untrusted data treated as instructions | Fence observations; deterministic sanitizer |

**Next:** [08 Architecture and Design Patterns](08-architecture-and-design-patterns.md)
