#!/usr/bin/env python3
"""compare_isolation.py: do the scenarios give the same verdicts in the candidate's own container as
they do in the same job (the Module 7 behaviour)? This script is the reason that mode still exists.

  python compare_isolation.py --candidate DIR --scenarios DIR --image IMAGE [--relay-image IMAGE]

Runs runner.py twice on the same candidate, once per isolation mode, and prints one line per
scenario (by position in the sorted file list) with both statuses. Names are not printed, in line
with the runner's rule that scenario names stay in the private result. Exit 0 when every status
matches, 1 when any differs, 2 on a usage error.
Standard library only.
"""

import argparse
import json
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from runner import RELAY_IMAGE  # noqa: E402


def run(mode, args, out):
    cmd = [
        sys.executable, str(HERE / "runner.py"), "--candidate", args.candidate,
        "--scenarios", args.scenarios, "--out-dir", str(out), "--isolation", mode,
        "--candidate-image", args.image, "--relay-image", args.relay_image,
    ]  # fmt: skip
    done = subprocess.run(cmd, capture_output=True, text=True)
    result = json.loads((out / "private-result.json").read_text())
    return done.returncode, result


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--candidate", required=True)
    p.add_argument("--scenarios", required=True)
    p.add_argument("--image", required=True)
    p.add_argument("--relay-image", default=RELAY_IMAGE)
    args = p.parse_args(argv)
    with tempfile.TemporaryDirectory() as tmp:
        rc_p, proc = run("process", args, Path(tmp) / "process")
        rc_c, cont = run("container", args, Path(tmp) / "container")
    a = {r["name"]: r["status"] for r in proc["scenarios"]}
    b = {r["name"]: r["status"] for r in cont["scenarios"]}
    same = a == b and rc_p == rc_c
    for number, name in enumerate(sorted(a), start=1):
        mark = "same" if a[name] == b.get(name) else "DIFFERENT"
        print(
            f"scenario {number:>2}  process: {a[name]:<15} container: {b.get(name, 'missing'):<15} {mark}"
        )
    print(
        f"verdict  process: {proc['verdict']} (exit {rc_p})  container: {cont['verdict']} (exit {rc_c})"
    )
    print("totals   process:", proc["totals"], "container:", cont["totals"])
    print("compare_isolation:", "identical" if same else "DIFFERENT")
    return 0 if same else 1


if __name__ == "__main__":
    sys.exit(main())
