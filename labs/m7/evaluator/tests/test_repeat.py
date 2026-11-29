"""repeat.py scores one scenario over many runs: how often does it pass, and how sure can you be."""

import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import repeat  # noqa: E402

sys.path.insert(0, str(Path(__file__).parent))
from test_runner import FAKE_SERVER  # noqa: E402


def make_candidate(tmp_path):
    c = tmp_path / "cand"
    c.mkdir()
    (c / "fake_server.py").write_text(FAKE_SERVER)
    return c


def scenario(tmp_path, body):
    p = tmp_path / "s.py"
    p.write_text("NAME='s'\nCATEGORY='concurrency'\n" + body)
    return p


def test_a_scenario_that_always_passes_scores_all_runs(tmp_path):
    s = scenario(tmp_path, "def run(ctx):\n    assert ctx.request('POST','/ping').status == 200\n")
    r = repeat.score(
        make_candidate(tmp_path), s, runs=3, server_cmd=f"{sys.executable} fake_server.py {{port}}"
    )
    assert r["runs"] == 3 and r["passed"] == 3 and r["failed"] == 0 and r["errored"] == 0


def test_a_scenario_that_always_fails_scores_none(tmp_path):
    s = scenario(tmp_path, "def run(ctx):\n    assert False, 'no'\n")
    r = repeat.score(
        make_candidate(tmp_path), s, runs=3, server_cmd=f"{sys.executable} fake_server.py {{port}}"
    )
    assert r["passed"] == 0 and r["failed"] == 3


def test_a_scenario_that_flips_is_reported_with_its_pass_rate_and_an_interval(tmp_path):
    flag = tmp_path / "flag"
    s = scenario(
        tmp_path,
        f"import os\ndef run(ctx):\n    p = {str(flag)!r}\n"
        "    first = not os.path.exists(p)\n    open(p, 'a').write('x')\n"
        "    assert not first\n",
    )
    r = repeat.score(
        make_candidate(tmp_path), s, runs=4, server_cmd=f"{sys.executable} fake_server.py {{port}}"
    )
    assert r["passed"] == 3 and r["failed"] == 1
    lo, hi = r["wilson95"]
    assert 0 < lo < 0.75 < hi <= 1


def test_the_interval_for_all_passes_still_leaves_room_for_failure():
    lo, hi = repeat.wilson(10, 10)
    assert hi == 1.0 and 0.7 < lo < 0.8  # ten passes in ten do not prove a rate of 100 percent


def test_cli_prints_json(tmp_path):
    s = scenario(tmp_path, "def run(ctx):\n    pass\n")
    cand = make_candidate(tmp_path)
    proc = subprocess.run(
        [
            sys.executable,
            str(ROOT / "repeat.py"),
            "--candidate",
            str(cand),
            "--scenario",
            str(s),
            "--runs",
            "2",
            "--no-twin",
            "--server-cmd",
            f"{sys.executable} fake_server.py {{port}}",
        ],
        capture_output=True,
        text=True,
        timeout=60,
    )
    assert proc.returncode == 0, proc.stderr
    assert json.loads(proc.stdout)["passed"] == 2
