#!/usr/bin/env python3
"""run-checks.py — run a module's checks file and print which checks pass.

    cd ~/factory/courseflow-factory
    export COURSEFLOW_REPO=$(gh repo view --json nameWithOwner --jq .nameWithOwner)
    export COURSEFLOW_DIR=$PWD
    uv run python ~/factory/316-softwarefactory-labs/labs/tools/run-checks.py \
        ~/factory/316-softwarefactory-labs/labs/m2/checks.json

Each check runs one shell command and tests its output. Exit code 0 means every
check passed. Standard library only.
"""
import json
import re
import subprocess
import sys


def passes(assertion, code, output):
    if "exit" in assertion:
        return code == assertion["exit"]
    if "contains" in assertion:
        return assertion["contains"] in output
    if "absent" in assertion:
        return assertion["absent"] not in output
    if "matches" in assertion:
        return re.search(assertion["matches"], output, re.MULTILINE) is not None
    raise ValueError(f"unknown assert: {assertion}")


def main():
    if len(sys.argv) != 2:
        print("usage: run-checks.py <checks.json>", file=sys.stderr)
        return 2
    with open(sys.argv[1], encoding="utf-8") as f:
        checks = json.load(f).get("checks", [])
    passed = score = max_score = 0
    for check in checks:
        weight = check.get("weight", 1)
        max_score += weight
        proc = subprocess.run(
            ["bash", "-c", "{ " + check["run"] + " ; } 2>&1"],
            capture_output=True, text=True, stdin=subprocess.DEVNULL,
        )
        try:
            ok = passes(check["assert"], proc.returncode, proc.stdout + proc.stderr)
        except ValueError:
            ok = False
        if ok:
            passed += 1
            score += weight
        print(f"{'PASS' if ok else 'FAIL'}  {check['id']} — {check.get('describe', check['id'])}")
    print(f"\n{passed}/{len(checks)} checks · score {score}/{max_score}")
    return 0 if passed == len(checks) else 1


if __name__ == "__main__":
    sys.exit(main())
