#!/usr/bin/env python3
"""Validate package resources and fixture schema, not prose wording or model quality."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REQUIRED_FILES = (
    "SKILL.md", "skill.yaml", "references/maintenance.md",
    "references/trigger-examples.md", "references/language-probes.md",
    "references/sample-review-output.md", "references/near-miss-eval.md",
    "references/routing-cases.json", "scripts/dry_run_routing_cases.py",
)
ROUTES = {"TRIGGER", "NO_TRIGGER", "NARROW_FIRST"}


def validate_fixture(cases):
    failures = []
    if not isinstance(cases, list) or not cases:
        return ["routing fixture must be a nonempty array"]
    seen = set()
    routes = set()
    for index, case in enumerate(cases):
        if not isinstance(case, dict):
            failures.append(f"case {index} must be an object")
            continue
        identity = case.get("id")
        if not isinstance(identity, str) or not identity.strip():
            failures.append(f"case {index} needs an id")
        elif identity in seen:
            failures.append(f"duplicate case id: {identity}")
        else:
            seen.add(identity)
        prompt = case.get("prompt")
        if not isinstance(prompt, str) or not prompt.strip():
            failures.append(f"case {index} needs a prompt")
        route = case.get("expected_route")
        if not isinstance(route, str) or route not in ROUTES:
            failures.append(f"case {index} has an invalid route")
        else:
            routes.add(route)
        for key in ("must_mention", "must_avoid"):
            values = case.get(key)
            if not isinstance(values, list) or not values or any(not isinstance(v, str) or not v.strip() for v in values):
                failures.append(f"case {index}: {key} must contain rubric criteria")
    if routes != ROUTES:
        failures.append("fixture must cover select, reject and clarification")
    return failures


def main():
    failures = [f"missing resource: {name}" for name in REQUIRED_FILES if not (ROOT / name).is_file()]
    fixture = ROOT / "references/routing-cases.json"
    if fixture.is_file():
        try:
            failures.extend(validate_fixture(json.loads(fixture.read_text())))
        except (OSError, ValueError) as error:
            failures.append(f"cannot read fixture: {error}")
    for failure in failures:
        print(f"FAIL: {failure}")
    if failures:
        return 1
    print("validated error-boundary resources and fixture schema (not model behavior)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
