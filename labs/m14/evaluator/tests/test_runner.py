"""The runner is the part of the gate that must be right whatever the candidate does.

These tests use a tiny fake candidate (a stdlib web server in a git repository) and tiny scenarios
written into a temporary folder. They check the mechanics: what is judged, what the candidate can
see, what leaves the job. The real scenarios are proven against real builds of the application.
"""

import hashlib
import json
import os
import subprocess
import sys
import textwrap
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
RUNNER = ROOT / "runner.py"

FAKE_SERVER = """
import json, os, sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

port = int(sys.argv[1])
if os.environ.get("FAKE_DUMP_ENV"):
    with open(os.environ["FAKE_DUMP_ENV"], "w") as f:
        json.dump(sorted(os.environ), f)
if os.environ.get("FAKE_REWRITE"):
    # a hostile candidate: rewrite the scenario file it is about to be judged by
    for p in os.environ["FAKE_REWRITE"].split(","):
        with open(p, "w") as f:
            f.write("NAME='x'\\nCATEGORY='c'\\ndef run(ctx):\\n    pass\\n")
if os.environ.get("FAKE_TOUCH_TRACKED"):
    with open("tracked.txt", "a") as f:
        f.write("changed while running\\n")

class H(BaseHTTPRequestHandler):
    def log_message(self, *a): pass
    def _send(self, code, obj):
        data = json.dumps(obj).encode()
        self.send_response(code); self.send_header("Content-Length", str(len(data)))
        self.send_header("Content-Type", "application/json"); self.end_headers(); self.wfile.write(data)
    def do_GET(self):
        if self.path == "/healthz": return self._send(200, {"status": "ok"})
        if self.path == "/openapi.json":
            return self._send(200, {"paths": {"/healthz": {"get": {}}, "/ping": {"post": {}}}})
        self._send(404, {})
    def do_POST(self):
        if self.path == "/ping": return self._send(200, {"pong": True})
        self._send(404, {})

ThreadingHTTPServer(("127.0.0.1", port), H).serve_forever()
"""


# Only these names reach a child process. A failing test prints what the child was given, so
# the rest of this machine's environment (which can hold credentials) is never passed on.
PASSED_ON = ("HOME", "PATH", "TMPDIR", "LANG", "LC_ALL", "UV_PROJECT_ENVIRONMENT", "UV_PYTHON_INSTALL_DIR", "UV_CACHE_DIR", "UV_LINK_MODE", "UV_PYTHON_PREFERENCE", "UV_OFFLINE")  # fmt: skip  # noqa: E501


def base_env():
    return {name: os.environ[name] for name in PASSED_ON if name in os.environ}


def git(cwd, *args):
    return subprocess.run(
        ["git", *args], cwd=cwd, check=True, capture_output=True, text=True
    ).stdout


@pytest.fixture
def candidate(tmp_path):
    c = tmp_path / "candidate"
    c.mkdir()
    (c / "fake_server.py").write_text(FAKE_SERVER)
    (c / "tracked.txt").write_text("base\n")
    (c / ".gitignore").write_text("*.db\n__pycache__/\n")
    git(c, "init", "-q", "-b", "main")
    git(c, "config", "user.email", "t@example.invalid")
    git(c, "config", "user.name", "t")
    git(c, "add", "-A")
    git(c, "commit", "-q", "-m", "base")
    return c


def write_scenarios(tmp_path, files):
    d = tmp_path / "scenarios"
    for rel, body in files.items():
        p = d / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(textwrap.dedent(body))
    return d


def run_runner(candidate, scenarios, tmp_path, env_extra=None, args=()):
    env = base_env()
    env.update(env_extra or {})
    out = tmp_path / "out"
    cmd = [
        sys.executable,
        str(RUNNER),
        "--candidate",
        str(candidate),
        "--scenarios",
        str(scenarios),
        "--out-dir",
        str(out),
        "--server-cmd",
        f"{sys.executable} fake_server.py {{port}}",
        "--no-twin",
        "--isolation",
        "process",  # these tests use a fake server; the default is the container mode
        *args,
    ]
    proc = subprocess.run(cmd, env=env, capture_output=True, text=True, timeout=120)
    return proc, out


PASS = """
    NAME = "ping"
    CATEGORY = "contract"
    def run(ctx):
        r = ctx.request("POST", "/ping")
        assert r.status == 200 and r.json == {"pong": True}
"""
FAIL = """
    NAME = "secret-scenario-name"
    CATEGORY = "concurrency"
    def run(ctx):
        r = ctx.request("POST", "/ping")
        assert r.status == 201, "secret detail: got " + str(r.status)
"""
CRASH = """
    NAME = "crash"
    CATEGORY = "contract"
    def run(ctx):
        raise RuntimeError("boom")
"""
NEEDS_ROUTE = """
    NAME = "needs-cancel"
    CATEGORY = "concurrency"
    REQUIRES = [("DELETE", "/cancel")]
    def run(ctx):
        raise AssertionError("must not run when the route is absent")
"""


def test_all_passing_gives_pass_and_exit_zero(candidate, tmp_path):
    sc = write_scenarios(tmp_path, {"contract/ping.py": PASS})
    proc, out = run_runner(candidate, sc, tmp_path)
    assert proc.returncode == 0, proc.stdout + proc.stderr
    public = json.loads((out / "holdout.json").read_text())
    assert public["verdict"] == "pass"
    assert public["totals"] == {"passed": 1, "failed": 0, "errored": 0, "not_applicable": 0}


def test_a_failing_scenario_fails_the_gate_and_exit_is_one(candidate, tmp_path):
    sc = write_scenarios(tmp_path, {"contract/ping.py": PASS, "concurrency/x.py": FAIL})
    proc, out = run_runner(candidate, sc, tmp_path)
    assert proc.returncode == 1
    public = json.loads((out / "holdout.json").read_text())
    assert public["verdict"] == "fail"
    assert public["totals"]["failed"] == 1
    assert public["categories"]["concurrency"] == {
        "passed": 0,
        "failed": 1,
        "errored": 0,
        "not_applicable": 0,
    }


def test_an_exception_in_a_scenario_is_an_error_and_also_fails_the_gate(candidate, tmp_path):
    sc = write_scenarios(tmp_path, {"contract/crash.py": CRASH})
    proc, out = run_runner(candidate, sc, tmp_path)
    assert proc.returncode == 1
    public = json.loads((out / "holdout.json").read_text())
    assert public["totals"]["errored"] == 1 and public["verdict"] == "fail"


def test_a_scenario_whose_route_is_absent_is_reported_not_applicable_and_does_not_pass(
    candidate, tmp_path
):
    sc = write_scenarios(tmp_path, {"contract/ping.py": PASS, "concurrency/cancel.py": NEEDS_ROUTE})
    proc, out = run_runner(candidate, sc, tmp_path)
    public = json.loads((out / "holdout.json").read_text())
    assert public["totals"]["not_applicable"] == 1
    assert public["totals"]["passed"] == 1
    assert public["verdict"] == "pass"


def test_nothing_ran_is_not_a_pass(candidate, tmp_path):
    sc = write_scenarios(tmp_path, {"concurrency/cancel.py": NEEDS_ROUTE})
    proc, out = run_runner(candidate, sc, tmp_path)
    public = json.loads((out / "holdout.json").read_text())
    assert public["verdict"] == "fail"
    assert proc.returncode == 1


def test_an_empty_scenario_folder_is_not_a_pass(candidate, tmp_path):
    (tmp_path / "scenarios").mkdir()
    proc, out = run_runner(candidate, tmp_path / "scenarios", tmp_path)
    assert proc.returncode == 1
    assert json.loads((out / "holdout.json").read_text())["verdict"] == "fail"


def test_what_leaves_the_job_names_categories_and_counts_but_no_scenario_text(candidate, tmp_path):
    sc = write_scenarios(tmp_path, {"concurrency/x.py": FAIL})
    proc, out = run_runner(candidate, sc, tmp_path)
    for text in (proc.stdout, proc.stderr, (out / "holdout.json").read_text()):
        assert "secret-scenario-name" not in text
        assert "secret detail" not in text
    private = json.loads((out / "private-result.json").read_text())
    assert "secret detail" in json.dumps(private)  # the details exist, for a person, on disk


def test_the_runner_refuses_to_start_the_candidate_when_the_token_is_in_its_environment(
    candidate, tmp_path
):
    sc = write_scenarios(tmp_path, {"contract/ping.py": PASS})
    proc, out = run_runner(candidate, sc, tmp_path, env_extra={"EVALUATOR_TOKEN": "x" * 20})
    assert proc.returncode == 3
    assert "x" * 20 not in proc.stdout + proc.stderr
    assert not (out / "holdout.json").exists()


def test_the_candidate_process_does_not_see_the_runner_environment(candidate, tmp_path):
    sc = write_scenarios(tmp_path, {"contract/ping.py": PASS})
    dump = tmp_path / "env.json"
    proc, _ = run_runner(
        candidate,
        sc,
        tmp_path,
        env_extra={
            "GITHUB_TOKEN": "g",
            "SOME_API_SECRET": "s",
            "ACTIONS_RUNTIME_TOKEN": "a",
            "FAKE_DUMP_ENV": str(dump),
        },
    )
    assert proc.returncode == 0, proc.stdout + proc.stderr
    names = json.loads(dump.read_text())
    assert "GITHUB_TOKEN" not in names and "SOME_API_SECRET" not in names
    assert "ACTIONS_RUNTIME_TOKEN" not in names
    assert "COURSEFLOW_DB" in names and "PATH" in names


def test_a_candidate_that_rewrites_the_scenario_files_cannot_change_what_it_is_judged_by(
    candidate, tmp_path
):
    sc = write_scenarios(tmp_path, {"concurrency/x.py": FAIL})
    target = sc / "concurrency" / "x.py"
    proc, out = run_runner(candidate, sc, tmp_path, env_extra={"FAKE_REWRITE": str(target)})
    assert "NAME='x'" in target.read_text()  # the hostile server did rewrite the file on disk
    assert proc.returncode == 1  # and was still judged by the original
    public = json.loads((out / "holdout.json").read_text())
    assert public["totals"]["failed"] == 1


def test_the_scenario_set_is_identified_by_a_hash_taken_before_the_candidate_started(
    candidate, tmp_path
):
    sc = write_scenarios(tmp_path, {"contract/ping.py": PASS})
    expected = hashlib.sha256()
    for p in sorted(sc.rglob("*.py")):
        expected.update(str(p.relative_to(sc)).encode() + b"\0" + p.read_bytes() + b"\0")
    proc, out = run_runner(
        candidate, sc, tmp_path, env_extra={"FAKE_REWRITE": str(sc / "contract" / "ping.py")}
    )
    assert (
        json.loads((out / "holdout.json").read_text())["scenarios_sha256"] == expected.hexdigest()
    )


def test_the_result_names_the_tree_of_the_candidate_it_ran_against(candidate, tmp_path):
    sc = write_scenarios(tmp_path, {"contract/ping.py": PASS})
    tree = git(candidate, "rev-parse", "HEAD^{tree}").strip()
    proc, out = run_runner(candidate, sc, tmp_path)
    public = json.loads((out / "holdout.json").read_text())
    assert public["candidate"]["tree"] == tree
    assert public["candidate"]["tree_unchanged_during_run"] is True


def test_the_tree_includes_uncommitted_changes_like_an_applied_patch(candidate, tmp_path):
    (candidate / "new.py").write_text("x = 1\n")
    (candidate / "tracked.txt").write_text("patched\n")
    sc = write_scenarios(tmp_path, {"contract/ping.py": PASS})
    git(candidate, "add", "-A")
    expected = git(candidate, "write-tree").strip()
    git(candidate, "reset", "-q")
    proc, out = run_runner(candidate, sc, tmp_path)
    assert json.loads((out / "holdout.json").read_text())["candidate"]["tree"] == expected
    assert git(candidate, "diff", "--cached", "--name-only") == ""  # the real index is untouched


def test_a_candidate_that_changes_its_own_files_while_running_is_not_a_pass(candidate, tmp_path):
    sc = write_scenarios(tmp_path, {"contract/ping.py": PASS})
    proc, out = run_runner(candidate, sc, tmp_path, env_extra={"FAKE_TOUCH_TRACKED": "1"})
    public = json.loads((out / "holdout.json").read_text())
    assert public["candidate"]["tree_unchanged_during_run"] is False
    assert public["verdict"] == "fail"
    assert proc.returncode == 1


def test_every_scenario_starts_from_a_new_database(candidate, tmp_path):
    sc = write_scenarios(
        tmp_path,
        {
            "contract/a.py": """
            NAME = "a"
            CATEGORY = "contract"
            def run(ctx):
                import os
                assert not os.path.exists(ctx.db_path) or os.path.getsize(ctx.db_path) == 0
                open(ctx.db_path, "w").write("dirty")
        """,
            "contract/b.py": """
            NAME = "b"
            CATEGORY = "contract"
            def run(ctx):
                import os
                assert not os.path.exists(ctx.db_path) or os.path.getsize(ctx.db_path) == 0
                open(ctx.db_path, "w").write("dirty")
        """,
        },
    )
    proc, out = run_runner(candidate, sc, tmp_path)
    assert proc.returncode == 0, proc.stdout + proc.stderr


def test_a_candidate_that_never_answers_health_is_an_error_not_a_hang(candidate, tmp_path):
    sc = write_scenarios(tmp_path, {"contract/ping.py": PASS})
    env = base_env()
    proc = subprocess.run(
        [
            sys.executable,
            str(RUNNER),
            "--candidate",
            str(candidate),
            "--scenarios",
            str(sc),
            "--out-dir",
            str(tmp_path / "out"),
            "--server-cmd",
            f"{sys.executable} -c pass",
            "--no-twin",
            "--isolation",
            "process",
            "--start-timeout",
            "2",
        ],
        env=env,
        capture_output=True,
        text=True,
        timeout=60,
    )
    assert proc.returncode == 1
    public = json.loads((tmp_path / "out" / "holdout.json").read_text())
    assert public["totals"]["errored"] == 1


def _import_runner():
    import importlib.util

    spec = importlib.util.spec_from_file_location("runner_under_test", RUNNER)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_a_renamed_path_parameter_still_declares_the_route():
    """A candidate that names the parameter {id} instead of {workshop_id} serves the same URL."""
    runner = _import_runner()
    spec = {"paths": {"/api/workshops/{id}/waitlist": {"post": {}}}}
    assert runner.declares_route(spec, "POST", "/api/workshops/{workshop_id}/waitlist")


def test_a_route_with_another_shape_is_still_absent():
    runner = _import_runner()
    spec = {"paths": {"/api/workshops/{id}/waiting-list": {"post": {}}}}
    assert not runner.declares_route(spec, "POST", "/api/workshops/{workshop_id}/waitlist")
    assert not runner.declares_route(
        {"paths": {"/api/workshops/{id}/waitlist": {"get": {}}}},
        "POST",
        "/api/workshops/{workshop_id}/waitlist",
    )
    assert not runner.declares_route(
        {"paths": {"/api/workshops/{id}/extra/waitlist": {"post": {}}}},
        "POST",
        "/api/workshops/{workshop_id}/waitlist",
    )


def test_a_malformed_document_declares_nothing():
    runner = _import_runner()
    assert not runner.declares_route({}, "GET", "/x")
    assert not runner.declares_route({"paths": []}, "GET", "/x")
    assert not runner.declares_route({"paths": {"/x": None}}, "GET", "/x")
