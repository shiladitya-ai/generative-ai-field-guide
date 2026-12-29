#!/usr/bin/env python3
"""Structured output: why small models need constrained decoding + validation.

Concept taught: schema-constrained tool calls (docs/07-agents-and-harnesses.md,
docs/04-inference-and-serving.md).

A tool-calling agent is only as reliable as the JSON the model emits.
Large frontier models usually comply with "reply with JSON only"; a 4B
local SLM, thinking off, often leaks prose, wraps JSON in markdown fences,
invents fields, or sends strings where numbers belong. Two defenses, used
together:

  1. Constrained decoding — the inference engine masks tokens that would
     break the grammar/schema, so invalid JSON is *unrepresentable*.
     (llama.cpp grammars, Ollama `format`, provider structured-output modes.)
  2. Harness validation — deterministic code re-checks every payload
     against the schema before anything executes, and feeds errors back
     for a bounded repair loop. Never trust, always validate:
     agents propose, deterministic systems decide.

This example implements defense 2 as a tiny validator (no model needed)
and shows good vs bad payloads plus the repair-loop sketch.

Run:
    python3 examples/structured_output.py
"""

import json

# --- The contract: one tool, declared once ---------------------------------
# In production this is JSON Schema handed to the engine/provider AND to
# your validator, so both enforce the same shape.

TOOL_SCHEMA = {
    "name": "repair_file",
    "description": "Propose a patched file for a failing build.",
    "arguments": {
        "type": "object",
        "required": ["root_cause", "patched_file_content"],
        "properties": {
            "root_cause": {"type": "string", "min_length": 10},
            "patched_file_content": {"type": "string", "min_length": 1},
            "confidence": {"type": "number", "minimum": 0, "maximum": 1},
        },
        "additional_properties": False,
    },
}

PY_TYPES = {"string": str, "number": (int, float), "integer": int,
           "boolean": bool, "object": dict, "array": list}


def validate_tool_call(raw: str, schema: dict = TOOL_SCHEMA) -> list[str]:
    """Return a list of validation errors; empty means safe to execute."""
    errors: list[str] = []

    # Failure mode 1: prose leak / markdown fences — not JSON at all.
    try:
        payload = json.loads(raw)
    except json.JSONDecodeError as exc:
        return [f"not valid JSON ({exc.msg} at char {exc.pos}); "
                f"model leaked prose or fences around the payload"]

    if not isinstance(payload, dict):
        return ["payload must be a JSON object"]

    # Failure mode 2: wrong/missing tool name.
    if payload.get("name") != schema["name"]:
        errors.append(f"name must be {schema['name']!r}, "
                      f"got {payload.get('name')!r}")

    args = payload.get("arguments")
    if not isinstance(args, dict):
        return errors + ["arguments must be a JSON object"]

    spec = schema["arguments"]
    # Failure mode 3: missing required fields.
    for field in spec["required"]:
        if field not in args:
            errors.append(f"missing required field: {field}")
    # Failure mode 4: invented fields (hallucinated parameters).
    if not spec["additional_properties"]:
        for field in args:
            if field not in spec["properties"]:
                errors.append(f"unknown field: {field}")
    # Failure mode 5: wrong types / constraint violations.
    for field, rule in spec["properties"].items():
        if field not in args:
            continue
        value = args[field]
        expected = PY_TYPES[rule["type"]]
        # bool is a subclass of int in Python; exclude it from numbers.
        if isinstance(value, bool) and rule["type"] in ("number", "integer"):
            errors.append(f"{field}: expected {rule['type']}, got boolean")
            continue
        if not isinstance(value, expected):
            errors.append(f"{field}: expected {rule['type']}, "
                          f"got {type(value).__name__}")
            continue
        if rule["type"] == "string" and len(value) < rule.get("min_length", 0):
            errors.append(f"{field}: shorter than min_length "
                          f"{rule['min_length']}")
        if rule["type"] == "number":
            if value < rule.get("minimum", float("-inf")):
                errors.append(f"{field}: below minimum {rule['minimum']}")
            if value > rule.get("maximum", float("inf")):
                errors.append(f"{field}: above maximum {rule['maximum']}")
    return errors


# --- Payloads a small model actually emits ----------------------------------

CASES = {
    "good: clean schema-shaped call": json.dumps({
        "name": "repair_file",
        "arguments": {
            "root_cause": "Missing semicolon after return statement",
            "patched_file_content": "class P { static int F() { return 1; } }",
            "confidence": 0.9,
        },
    }),
    "bad: prose leak before JSON": (
        'Sure! Here is the fix you asked for:\n'
        '{"name": "repair_file", "arguments": {"root_cause": "x", '
        '"patched_file_content": "y"}}'
    ),
    "bad: markdown-fenced JSON": (
        '```json\n{"name": "repair_file", "arguments": '
        '{"root_cause": "Missing semicolon here", '
        '"patched_file_content": "code"}}\n```'
    ),
    "bad: missing required field": json.dumps({
        "name": "repair_file",
        "arguments": {"root_cause": "Missing semicolon after return"},
    }),
    "bad: wrong types + invented field": json.dumps({
        "name": "repair_file",
        "arguments": {
            "root_cause": 42,
            "patched_file_content": "code",
            "confidence": "very high",
            "delete_everything": True,
        },
    }),
}


def repair_loop(raw: str, max_attempts: int = 3) -> None:
    """Sketch: feed validation errors back to the model, bounded retries.

    In a real harness, `raw` comes from the model each attempt; the error
    list becomes the next prompt ("Your last reply failed validation: ...").
    The budget is the harness's, not the model's — after max_attempts the
    station fails honestly instead of looping forever.
    """
    for attempt in range(1, max_attempts + 1):
        errors = validate_tool_call(raw)
        if not errors:
            print(f"  attempt {attempt}: valid — safe to execute")
            return
        print(f"  attempt {attempt}: {len(errors)} error(s) -> "
              f"feed back to model: {errors[0]}")
        raw = CASES["good: clean schema-shaped call"]  # model retries, fixed
    print("  budget exhausted — station fails, human notified")


def main() -> None:
    print(f"Tool contract: {TOOL_SCHEMA['name']}"
          f"({', '.join(TOOL_SCHEMA['arguments']['required'])})\n")
    for label, raw in CASES.items():
        errors = validate_tool_call(raw)
        status = "VALID  " if not errors else "REJECTED"
        print(f"[{status}] {label}")
        for err in errors:
            print(f"           - {err}")
    print("\nRepair loop on the prose-leak payload:")
    repair_loop(CASES["bad: prose leak before JSON"])
    print("\nLesson: constrained decoding makes bad shapes unrepresentable;")
    print("harness validation makes them unexecutable. Small models need both.")


if __name__ == "__main__":
    main()
