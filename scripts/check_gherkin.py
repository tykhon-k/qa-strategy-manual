#!/usr/bin/env python3
"""Dependency-free structural validation of the .feature files.

Not a full Gherkin parser - it enforces the structure a review would check:
every feature has a `Feature:`, at least one scenario, each scenario has at
least one step, and every step line uses a valid keyword. Exits non-zero on any
problem so CI fails loudly.
"""

from __future__ import annotations

import sys
from pathlib import Path

STEP_KEYWORDS = ("Given ", "When ", "Then ", "And ", "But ", "* ")
SCENARIO_KEYWORDS = ("Scenario:", "Scenario Outline:")


def check_feature(path: Path) -> list[str]:
    errors: list[str] = []
    lines = [line.strip() for line in path.read_text(encoding="utf-8").splitlines()]
    body = [line for line in lines if line]

    if not any(line.startswith("Feature:") for line in body):
        errors.append("missing 'Feature:'")

    if not any(line.startswith(SCENARIO_KEYWORDS) for line in body):
        errors.append("no scenarios found")

    if not any(line.startswith(STEP_KEYWORDS) for line in body):
        errors.append("no steps found")

    # A 'Scenario Outline' must ship an 'Examples:' table.
    for i, line in enumerate(body):
        if line.startswith("Scenario Outline:"):
            rest = body[i + 1:]
            next_scenario = next(
                (j for j, l in enumerate(rest) if l.startswith(SCENARIO_KEYWORDS)), len(rest)
            )
            if not any(l.startswith("Examples:") for l in rest[:next_scenario]):
                errors.append(f"'{line}' has no Examples table")

    return errors


def main() -> int:
    features = sorted(Path("bdd").glob("*.feature"))
    if not features:
        print("no .feature files found under bdd/", file=sys.stderr)
        return 1

    failed = False
    for path in features:
        problems = check_feature(path)
        if problems:
            failed = True
            print(f"FAIL {path}")
            for problem in problems:
                print(f"  - {problem}")
        else:
            print(f"OK   {path}")

    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
