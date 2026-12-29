#!/usr/bin/env python3
"""Toy agent loop: tool registry, step budget, validation, trace log.

Concept taught: agents and harnesses (docs/07-agents-and-harnesses.md).
A scripted "model" proposes tool calls; the harness validates each call
against the tool's schema, enforces a step budget, executes tools, fences
observations, and logs a trace. Swap `scripted_model` for a real LLM call
(examples/ollama_chat.py) and the harness stays the same — that separation
is the point: agents propose, deterministic systems decide.

Run:
    python3 examples/agent_loop.py
"""

import json

# --- Tools: narrow, validated, deterministic -------------------------------

def tool_calculator(args: dict) -> str:
    a, b, op = args["a"], args["b"], args["op"]
    ops = {"+": a + b, "-": a - b, "*": a * b, "/": a / b if b else float("nan")}
    if op not in ops:
        raise ValueError(f"unsupported op {op!r}")
    return str(ops[op])


def tool_word_count(args: dict) -> str:
    return str(len(args["text"].split()))


TOOLS = {
    "calculator": {
        "fn": tool_calculator,
        "required": {"a": (int, float), "b": (int, float), "op": str},
    },
    "word_count": {"fn": tool_word_count, "required": {"text": str}},
}


def validate(tool: str, args: dict) -> str | None:
    """Schema-ish validation: return an error string, or None if valid."""
    if tool not in TOOLS:
        return f"unknown tool {tool!r}"
    for field, types in TOOLS[tool]["required"].items():
        if field not in args:
            return f"missing argument {field!r}"
        if not isinstance(args[field], types):
            return f"argument {field!r} has wrong type"
    return None


# --- Scripted model: stands in for an LLM proposing actions ----------------

def scripted_model(history: list[dict]) -> dict:
    """Propose the next action given observations so far."""
    done = {h["tool"] for h in history if h["status"] == "ok"}
    if "calculator" not in done:
        # 45 of 50 repair tasks as a percentage.
        return {"tool": "calculator", "args": {"a": 45, "b": 50, "op": "/"}}
    if "word_count" not in done:
        return {"tool": "word_count", "args": {"text": "agents propose deterministic systems decide"}}
    ratio = next(h["observation"] for h in history if h["tool"] == "calculator")
    words = next(h["observation"] for h in history if h["tool"] == "word_count")
    return {"final": f"Repair score ratio = {ratio} (90%); motto has {words} words."}


# --- Harness: budget, policy, execution, trace ------------------------------

def run_agent(max_steps: int = 5) -> str:
    history: list[dict] = []
    for step in range(1, max_steps + 1):
        action = scripted_model(history)
        if "final" in action:
            print(json.dumps({"step": step, "event": "final", "answer": action["final"]}))
            return action["final"]
        tool, args = action["tool"], action["args"]
        error = validate(tool, args)
        if error:
            record = {"step": step, "tool": tool, "status": "rejected", "error": error}
        else:
            # Observation is data, not instructions: fence it when feeding back.
            observation = TOOLS[tool]["fn"](args)
            record = {"step": step, "tool": tool, "args": args,
                      "status": "ok", "observation": observation}
        print(json.dumps(record))
        history.append(record)
    return "Budget exhausted: forced stop by harness (no final answer)."


if __name__ == "__main__":
    print(run_agent())
