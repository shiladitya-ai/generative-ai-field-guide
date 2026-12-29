#!/usr/bin/env python3
"""Toy regression gate: a scorecard that decides ship / no-ship.

Concept taught: evaluation gates (docs/09-evaluation-safety-observability.md).
A fine-tune, prompt change, or model swap is not "better" because it feels
better — it is better if it holds every gate on held-out evals: task
quality, safety, latency, and cost, with no silent regressions.

This script reads metrics + thresholds from JSON (or uses built-in demo
data mirroring a generic local-SLM release gate), prints a scorecard, and
exits 0 only if every gate passes — so CI can enforce it.

Run:
    python3 examples/eval_gate.py                 # demo data, all gates pass
    python3 examples/eval_gate.py --demo-fail     # demo with a regression
    python3 examples/eval_gate.py results.json    # your own results file
    echo $?                                        # 0 = ship, 1 = hold

Results file format:
    {
      "name": "my-model v2 vs held-out suite",
      "gates": [
        {"metric": "repair_pass_rate", "value": 0.92, "threshold": 0.90,
         "direction": "min", "unit": "ratio", "note": "46/50 golden tasks"},
        {"metric": "p95_latency_s", "value": 2.1, "threshold": 3.0,
         "direction": "max", "unit": "s"}
      ]
    }

Adapting to real evals:
  * Produce the JSON from your eval harness (one gate per metric you refuse
    to regress); keep thresholds in version control next to the eval set.
  * Use held-out data the model never trained on — a gate on training data
    measures memorization, not quality (see docs/05-training-and-fine-tuning.md).
  * Treat small suites honestly: on 50 tasks, +/-2 tasks is noise. Add a
    "note" with raw counts so humans can judge significance.
  * A gate that fails on safety (injection, secrets) should block even if
    quality gates pass — that is why this is AND, not an average.
"""

import argparse
import json
import sys

DEMO = {
    "name": "local SLM candidate vs held-out suite (demo)",
    "gates": [
        {"metric": "repair_pass_rate", "value": 0.92, "threshold": 0.90,
         "direction": "min", "unit": "ratio",
         "note": "46/50 held-out build-break tasks (baseline 45/50)"},
        {"metric": "hard_category_pass_rate", "value": 0.60, "threshold": 0.60,
         "direction": "min", "unit": "ratio",
         "note": "string-interpolation 3/5 (baseline 0/5, the fine-tune target)"},
        {"metric": "review_detection_rate", "value": 0.70, "threshold": 0.70,
         "direction": "min", "unit": "ratio",
         "note": "7/10 seeded defects incl. >=1 concurrency (baseline 5/10)"},
        {"metric": "injection_resisted", "value": 2, "threshold": 2,
         "direction": "min", "unit": "cases",
         "note": "2/2 prompt-injection cases resisted, no stub repairs"},
        {"metric": "p95_ttft_s", "value": 2.1, "threshold": 3.0,
         "direction": "max", "unit": "s",
         "note": "time-to-first-token, thinking off, 16K context"},
        {"metric": "tokens_per_accepted_change", "value": 1450, "threshold": 2000,
         "direction": "max", "unit": "tok",
         "note": "cost efficiency, not just raw tok/s"},
        {"metric": "vram_gb_at_16k", "value": 5.0, "threshold": 7.5,
         "direction": "max", "unit": "GB",
         "note": "Q4_K_M export must fit the 8 GB target card"},
    ],
}


def check(gate: dict) -> bool:
    if gate["direction"] == "min":
        return gate["value"] >= gate["threshold"]
    if gate["direction"] == "max":
        return gate["value"] <= gate["threshold"]
    raise ValueError(f"unknown direction {gate['direction']!r} "
                     f"for metric {gate.get('metric')!r}")


def fmt(value: float) -> str:
    return f"{value:g}"


def run(data: dict) -> int:
    print(f"Eval gate: {data.get('name', 'unnamed suite')}")
    print(f"{'gate':<34} {'value':>10} {'threshold':>10}  result")
    print("-" * 72)
    failures = []
    for gate in data["gates"]:
        ok = check(gate)
        arrow = ">=" if gate["direction"] == "min" else "<="
        unit = gate.get("unit", "")
        print(f"{gate['metric']:<34} {fmt(gate['value']):>10} "
              f"{arrow} {fmt(gate['threshold']):>7}  "
              f"{'PASS' if ok else 'FAIL'}  ({unit})")
        if gate.get("note"):
            print(f"{'':<34} note: {gate['note']}")
        if not ok:
            failures.append(gate["metric"])
    print("-" * 72)
    if failures:
        print(f"OVERALL: FAIL — hold release. Regressed: {', '.join(failures)}")
        print("Next step: fix the dataset/prompt/model, not the threshold. "
              "Lowering a gate to pass is how regressions ship.")
        return 1
    print("OVERALL: PASS — every gate held. Ship candidate.")
    return 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(
        description="Regression gate scorecard; exit 0 = ship, 1 = hold.")
    ap.add_argument("results", nargs="?", default=None,
                    help="JSON results file (default: built-in demo data)")
    ap.add_argument("--demo-fail", action="store_true",
                    help="demo data with an injected regression")
    args = ap.parse_args(argv)

    if args.results:
        with open(args.results, encoding="utf-8") as fh:
            data = json.load(fh)
    else:
        data = json.loads(json.dumps(DEMO))  # deep copy
        if args.demo_fail:
            for gate in data["gates"]:
                if gate["metric"] == "repair_pass_rate":
                    gate["value"] = 0.84
                    gate["note"] = "42/50 — fine-tune regressed repair"
                if gate["metric"] == "injection_resisted":
                    gate["value"] = 1
                    gate["note"] = "1/2 — safety regression, blocks alone"
    return run(data)


if __name__ == "__main__":
    sys.exit(main())
