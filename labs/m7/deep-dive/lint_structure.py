#!/usr/bin/env python3
"""lint_structure.py: a structural check for code that passes its tests and damages the design.

Rule  process-memory-state
  A mutable container (dict, list, set, defaultdict...) created empty in application code, on an
  object (`self.taken = {}`) or at module level (`cache = {}`), is state that lives and dies with
  the process. In CourseFlow the database is the source of truth and the process can be restarted
  or run twice, so a count kept in memory is wrong after the first restart. UPPER_CASE module
  constants (seed data, limits) are not flagged.

It sits beside factory/lint_arch.py and reads the same folder. Usage:
  python3 lint_structure.py [folder ...]      (default: app)      exit 0 clean, 1 violations
Standard library only.
"""

import ast
import sys
from dataclasses import dataclass
from pathlib import Path

MUTABLE_CALLS = {"dict", "list", "set", "defaultdict", "OrderedDict", "Counter", "deque"}
MESSAGE = (
    "State kept in process memory. After a restart, or with a second process, it is lost or "
    "different. Keep the value in the database and read it inside the transaction that uses it. "
    "If it is only a cache, say so in the name and make it safe to lose."
)


@dataclass(frozen=True)
class Violation:
    path: str
    line: int
    rule: str = "process-memory-state"

    def format(self):
        return f"{self.path}:{self.line} {self.rule}  {MESSAGE}"


def is_mutable_container(node):
    if isinstance(node, (ast.Dict, ast.List, ast.Set)):
        return True
    if isinstance(node, ast.Call):
        func = node.func
        name = func.id if isinstance(func, ast.Name) else getattr(func, "attr", None)
        return name in MUTABLE_CALLS
    return False


def check_file(path):
    tree = ast.parse(Path(path).read_text())
    found = []
    for node in tree.body:  # module level
        if isinstance(node, (ast.Assign, ast.AnnAssign)) and node.value is not None:
            targets = node.targets if isinstance(node, ast.Assign) else [node.target]
            names = [t.id for t in targets if isinstance(t, ast.Name)]
            if names and is_mutable_container(node.value) and not all(n.isupper() for n in names):
                found.append(Violation(str(path), node.lineno))
    for node in ast.walk(tree):  # self.x = {} anywhere in a method
        if isinstance(node, ast.Assign) and is_mutable_container(node.value):
            for t in node.targets:
                if (
                    isinstance(t, ast.Attribute)
                    and isinstance(t.value, ast.Name)
                    and t.value.id == "self"
                ):
                    found.append(Violation(str(path), node.lineno))
    return found


def check_folder(folder):
    out = []
    for path in sorted(Path(folder).rglob("*.py")):
        out += check_file(path)
    return sorted(out, key=lambda v: (v.path, v.line))


def main(argv=None):
    folders = (sys.argv[1:] if argv is None else argv) or ["app"]
    violations = []
    for folder in folders:
        if not Path(folder).is_dir():
            print(f"lint_structure: no such folder: {folder}", file=sys.stderr)
            return 2
        violations += check_folder(folder)
    for v in violations:
        print(v.format())
    if not violations:
        print("lint_structure: ok")
    return 1 if violations else 0


if __name__ == "__main__":
    sys.exit(main())
