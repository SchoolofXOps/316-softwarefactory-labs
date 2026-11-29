"""lint_structure.py catches code that passes its tests and damages the design.

The rule: in this application the database is the source of truth and the process may be restarted
or run twice. A mutable container created empty in application code (a dict, list or set held on an
object or at module level) is state that a restart loses. It is how "count seats in memory" gets
written. The check says where, and what to do instead.
"""

import subprocess
import sys
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "lint_structure.py"
sys.path.insert(0, str(SCRIPT.parent))

import lint_structure  # noqa: E402


def check(tmp_path, source, name="bookings.py"):
    d = tmp_path / "app"
    d.mkdir(exist_ok=True)
    (d / name).write_text(source)
    return lint_structure.check_folder(d)


def test_an_empty_dict_on_self_is_flagged(tmp_path):
    v = check(tmp_path, "class Database:\n    def __init__(self):\n        self.taken = {}\n")
    assert [x.rule for x in v] == ["process-memory-state"] and v[0].line == 3


def test_list_set_and_constructor_forms_are_flagged_too(tmp_path):
    src = (
        "class A:\n    def __init__(self):\n        self.a = []\n        self.b = set()\n"
        "        self.c = dict()\n        self.d = defaultdict(int)\n"
    )
    assert len(check(tmp_path, src)) == 4


def test_a_module_level_mutable_container_is_flagged_but_an_upper_case_constant_is_not(tmp_path):
    assert len(check(tmp_path, "cache = {}\n")) == 1
    assert check(tmp_path, "SEED_USERS = [('a', 'A')]\nLIMITS = {'x': 1}\n") == []


def test_locks_numbers_and_strings_on_self_are_fine(tmp_path):
    src = (
        "import asyncio\nclass A:\n    def __init__(self, path):\n        self.path = path\n"
        "        self.lock = asyncio.Lock()\n        self.n = 0\n"
    )
    assert check(tmp_path, src) == []


def test_a_local_variable_in_a_function_is_fine(tmp_path):
    assert check(tmp_path, "def f():\n    seen = {}\n    return seen\n") == []


def test_the_message_says_what_to_do_instead(tmp_path):
    v = check(tmp_path, "cache = {}\n")
    assert "database" in v[0].format().lower() and "restart" in v[0].format().lower()


def test_cli_exit_codes(tmp_path):
    (tmp_path / "app").mkdir()
    (tmp_path / "app" / "x.py").write_text("cache = {}\n")
    bad = subprocess.run(
        [sys.executable, str(SCRIPT), str(tmp_path / "app")], capture_output=True, text=True
    )
    assert bad.returncode == 1 and "process-memory-state" in bad.stdout
    (tmp_path / "app" / "x.py").write_text("X = 1\n")
    ok = subprocess.run(
        [sys.executable, str(SCRIPT), str(tmp_path / "app")], capture_output=True, text=True
    )
    assert ok.returncode == 0 and "ok" in ok.stdout
