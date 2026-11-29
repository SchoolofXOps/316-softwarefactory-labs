#!/usr/bin/env python3
"""repeat.py: score one scenario over many runs against one candidate.

A race is a probability. One run that passes does not say the code is safe, and one run that fails
does not say how often. This runs the same scenario file N times (each run on a new server and a
new database), counts passes, and prints the pass rate with a 95 percent Wilson interval: ten
passes in ten is "at least about 72 percent", not "always".

Usage: python3 repeat.py --candidate DIR --scenario FILE [--runs 30] [--server-cmd CMD] [--no-twin]
Prints JSON. Standard library only.
"""

import argparse
import json
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import runner as runner_mod  # noqa: E402


def wilson(passed, n, z=1.96):
    if n == 0:
        return (0.0, 1.0)
    p = passed / n
    denom = 1 + z * z / n
    centre = (p + z * z / (2 * n)) / denom
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / denom
    return (max(0.0, centre - half), min(1.0, centre + half))


def score(
    candidate, scenario, runs=30, server_cmd=runner_mod.DEFAULT_SERVER, twin=None, start_timeout=30
):
    modules, _ = runner_mod.load_scenarios_from_file(scenario)
    module = modules[0]
    run = runner_mod.Runner(candidate, server_cmd, twin, start_timeout)
    counts = {"passed": 0, "failed": 0, "errored": 0, "not_applicable": 0}
    for _ in range(runs):
        counts[run.run_one(module)["status"]] += 1
    lo, hi = wilson(counts["passed"], runs)
    return {
        "runs": runs,
        **counts,
        "pass_rate": counts["passed"] / runs,
        "wilson95": [round(lo, 3), round(hi, 3)],
    }


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--candidate", required=True)
    parser.add_argument("--scenario", required=True)
    parser.add_argument("--runs", type=int, default=30)
    parser.add_argument("--server-cmd", default=runner_mod.DEFAULT_SERVER)
    parser.add_argument("--no-twin", action="store_true")
    args = parser.parse_args(argv)
    twin = None
    if not args.no_twin:
        sys.path.insert(0, str(HERE))
        from twin.email_twin import EmailTwin

        twin = EmailTwin().start()
    result = score(args.candidate, args.scenario, args.runs, args.server_cmd, twin)
    if twin:
        twin.stop()
    print(json.dumps(result))
    return 0


if __name__ == "__main__":
    sys.exit(main())
