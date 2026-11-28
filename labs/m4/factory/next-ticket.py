#!/usr/bin/env python3
"""next-ticket.py: print the next ticket the factory may build.

Reads the issues as JSON, the way this prints them:
  gh issue list --state all --limit 200 --json number,title,state,body,labels
It reads a file or standard input and prints the lowest-numbered ticket that is
open, labelled `factory:ready`, and whose dependencies are all closed.

A dependency is a `Depends on: #N, #M` line in the body, or the same numbers under a
"### Depends on" heading (what the issue form writes).

  next-ticket.py [FILE] [--number]
Exit codes: 0 found one, 1 nothing ready, 2 bad input, 3 dependency cycle.

Why --state all: a closed dependency is only visible if closed issues are in the list. A
dependency that is not in the list at all is treated as NOT closed, so a typo blocks a ticket
instead of letting it jump the queue.
Standard library only.
"""

import argparse
import json
import re
import sys

READY_LABEL = "factory:ready"
INLINE = re.compile(r"^[ \t]*depends[ \t]+on[ \t]*:(.*)$", re.IGNORECASE | re.MULTILINE)
HEADING = re.compile(r"^###[ \t]+depends[ \t]+on[ \t]*$", re.IGNORECASE | re.MULTILINE)
NEXT_HEADING = re.compile(r"^###[ \t]+", re.MULTILINE)
NUMBER = re.compile(r"#(\d+)")


class CycleError(Exception):
    """The tickets depend on each other in a loop; no order exists."""

    def __init__(self, path: list[int]):
        self.path = path
        super().__init__("dependency cycle: " + " -> ".join(f"#{n}" for n in path))


def parse_dependencies(body: str | None) -> list[int]:
    """Issue numbers named after 'Depends on', each once, in the order written."""
    text = (body or "").replace("\r\n", "\n")
    found: list[int] = []
    for m in INLINE.finditer(text):
        found += [int(n) for n in NUMBER.findall(m.group(1))]
    for m in HEADING.finditer(text):
        rest = text[m.end() :]
        nxt = NEXT_HEADING.search(rest)
        found += [int(n) for n in NUMBER.findall(rest[: nxt.start()] if nxt else rest)]
    return list(dict.fromkeys(found))


def is_open(issue: dict) -> bool:
    return str(issue.get("state", "")).upper() == "OPEN"


def is_ready(issue: dict) -> bool:
    return any(
        str(label.get("name", "")).lower() == READY_LABEL for label in issue.get("labels", [])
    )


def find_cycle(deps: dict[int, list[int]]) -> list[int] | None:
    """Depth-first search over open tickets. Returns a path that ends where it began."""
    state: dict[int, int] = {}  # 1 = on the current path, 2 = finished
    stack: list[int] = []

    def visit(n: int) -> list[int] | None:
        state[n] = 1
        stack.append(n)
        for d in deps.get(n, []):
            if d not in deps:  # closed or unknown: cannot be part of a loop of open tickets
                continue
            if state.get(d) == 1:
                return stack[stack.index(d) :] + [d]
            if d not in state:
                found = visit(d)
                if found:
                    return found
        stack.pop()
        state[n] = 2
        return None

    for n in sorted(deps):
        if n not in state:
            found = visit(n)
            if found:
                return found
    return None


def pick_next(issues: list[dict]) -> dict | None:
    by_number = {i["number"]: i for i in issues}
    open_deps = {i["number"]: parse_dependencies(i.get("body")) for i in issues if is_open(i)}
    cycle = find_cycle(open_deps)
    if cycle:
        raise CycleError(cycle)
    for number in sorted(open_deps):
        issue = by_number[number]
        if not is_ready(issue):
            continue
        # every dependency must be present in the list AND closed
        if all(d in by_number and not is_open(by_number[d]) for d in open_deps[number]):
            return issue
    return None


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Print the next ticket whose dependencies are closed."
    )
    parser.add_argument(
        "file", nargs="?", default="-", help="issues JSON (default: standard input)"
    )
    parser.add_argument("--number", action="store_true", help="print only the issue number")
    try:
        args = parser.parse_args(argv)
    except SystemExit as e:
        return int(e.code) if isinstance(e.code, int) else 2
    try:
        raw = sys.stdin.read() if args.file == "-" else open(args.file, encoding="utf-8").read()
        issues = json.loads(raw)
        if not isinstance(issues, list) or not all(
            isinstance(i, dict) and "number" in i for i in issues
        ):
            raise ValueError("expected a JSON list of issues, each with a number")
    except (OSError, ValueError) as e:  # json.JSONDecodeError is a ValueError
        print(f"next-ticket: {e}", file=sys.stderr)
        return 2
    try:
        issue = pick_next(issues)
    except CycleError as e:
        print(f"next-ticket: {e}", file=sys.stderr)
        return 3
    if issue is None:
        print("nothing ready")
        return 1
    print(issue["number"] if args.number else f"#{issue['number']} {issue['title']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
