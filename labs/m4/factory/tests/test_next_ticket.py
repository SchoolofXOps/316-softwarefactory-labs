"""Tests for factory/next-ticket.py: pick the next ticket the factory may build.

Run from the root of your repository:  python -m pytest factory/tests/test_next_ticket.py -q
"""

import importlib.util
import json
import subprocess
import sys
from pathlib import Path

import pytest

FACTORY = Path(__file__).resolve().parent.parent
FIXTURES = Path(__file__).resolve().parent / "fixtures"
SCRIPT = FACTORY / "next-ticket.py"  # a hyphen in the name: load it by path


def load_module():
    spec = importlib.util.spec_from_file_location("next_ticket", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


nt = load_module()


def fixture(name):
    return json.loads((FIXTURES / f"{name}.json").read_text())


def run_cli(name=None, stdin=None, *args):
    cmd = [sys.executable, str(SCRIPT), *args]
    if name:
        cmd.append(str(FIXTURES / f"{name}.json"))
    return subprocess.run(cmd, capture_output=True, text=True, input=stdin)


def test_no_dependencies_picks_the_lowest_number():
    assert nt.pick_next(fixture("no-dependencies"))["number"] == 3


def test_closed_dependencies_do_not_block():
    assert nt.pick_next(fixture("closed-dependencies"))["number"] == 3


def test_open_dependency_blocks_until_it_closes():
    issues = fixture("open-dependency-blocks")
    assert nt.pick_next(issues)["number"] == 1
    for i in issues:
        if i["number"] == 1:
            i["state"] = "CLOSED"
    assert nt.pick_next(issues)["number"] == 2


def test_dependency_missing_from_the_input_blocks():
    # #2 names #99, which is not in the list. Treat it as not closed, never as done.
    assert nt.pick_next(fixture("missing-dependency"))["number"] == 7


def test_cycle_is_reported_with_its_path():
    with pytest.raises(nt.CycleError) as e:
        nt.pick_next(fixture("cycle"))
    assert set(e.value.path) == {1, 2, 3}


def test_nothing_ready_returns_none():
    assert nt.pick_next(fixture("nothing-ready")) is None


def test_only_factory_ready_tickets_are_picked():
    assert nt.pick_next(fixture("not-ready-label"))["number"] == 3


def test_closed_ticket_is_never_picked():
    assert nt.pick_next(fixture("closed-ready-ticket-skipped"))["number"] == 2


def test_dependencies_in_the_form_heading_are_read():
    issues = fixture("heading-form-dependencies")
    assert nt.pick_next(issues)["number"] == 2


def test_state_label_and_keyword_case_do_not_matter():
    assert nt.pick_next(fixture("mixed-case-and-text"))["number"] == 2


@pytest.mark.parametrize(
    "body, expected",
    [
        ("Depends on: #1, #2", [1, 2]),
        ("depends on:#3 and #4", [3, 4]),
        ("### Depends on\n\n#7\n\n### Risk tier", [7]),
        ("### Depends on\n\n_No response_\n", []),
        ("no dependency line", []),
        ("Depends on: none", []),
        ("see #5 for background", []),
        (None, []),
    ],
)
def test_parse_dependencies(body, expected):
    assert nt.parse_dependencies(body) == expected


def test_cli_prints_the_ticket_and_exits_0():
    p = run_cli("closed-dependencies")
    assert p.returncode == 0
    assert p.stdout.strip() == "#3 Ticket 3"


def test_cli_number_flag_prints_only_the_number():
    p = run_cli("closed-dependencies", None, "--number")
    assert p.stdout.strip() == "3"


def test_cli_reads_stdin():
    p = run_cli(stdin=(FIXTURES / "no-dependencies.json").read_text())
    assert p.returncode == 0
    assert p.stdout.strip() == "#3 Ticket 3"


def test_cli_nothing_ready_exits_1():
    p = run_cli("nothing-ready")
    assert p.returncode == 1
    assert "nothing ready" in p.stdout + p.stderr


def test_cli_cycle_exits_3_and_names_the_cycle():
    p = run_cli("cycle")
    assert p.returncode == 3
    assert "cycle" in p.stderr
    assert "#1" in p.stderr and "#2" in p.stderr and "#3" in p.stderr


def test_cli_bad_input_exits_2(tmp_path):
    assert run_cli(stdin="not json").returncode == 2
    assert run_cli(stdin='{"a": 1}').returncode == 2  # not a list of issues
    bad = tmp_path / "missing.json"
    assert (
        subprocess.run([sys.executable, str(SCRIPT), str(bad)], capture_output=True).returncode == 2
    )
