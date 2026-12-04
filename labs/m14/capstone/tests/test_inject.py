"""Tests of capstone/inject.py and its fixtures.

Run from this folder's parent, with your repository's folder in COURSEFLOW_DIR (the tests copy it,
they never change it):

    COURSEFLOW_DIR=~/factory/courseflow-factory python3 -m pytest tests -q

The tests that need your repository are skipped without COURSEFLOW_DIR. `gh` and `uv` are replaced
by small fakes on PATH that record their arguments, so nothing reaches GitHub or a model.
"""

import http.server
import json
import os
import subprocess
import sys
import threading
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
CAPSTONE = HERE.parent
sys.path.insert(0, str(CAPSTONE))

import inject  # noqa: E402

COURSEFLOW = os.environ.get("COURSEFLOW_DIR")
needs_repo = pytest.mark.skipif(not COURSEFLOW, reason="set COURSEFLOW_DIR to your repository")

FAKE = """#!/bin/sh
printf '%s\\n' "$0 $*" >> "$FAKE_LOG"
case "$1 $2" in
  "pr create") echo "https://github.com/o/r/pull/77" ;;
  "issue create")
    prev=""
    for a in "$@"; do
      if [ "$prev" = "--body-file" ]; then cp "$a" "$FAKE_LOG.body"; fi
      prev="$a"
    done
    echo "https://github.com/o/r/issues/76" ;;
  "issue list") printf '%s' "${FAKE_ISSUES:-}" ;;
  "repo view") echo "${FAKE_REPO_NAME:-o/r}" ;;
  "label list") printf '%s\\n' ${FAKE_LABELS-factory:ready needs-human} ;;
  "run python") echo '[{"action": "filed", "number": 12}]' ;;
esac
"""


def scrubbed(extra=None):
    env = {k: os.environ[k] for k in ("HOME", "PATH", "TMPDIR", "LANG") if k in os.environ}
    env.update(extra or {})
    return env


def fakes(tmp_path):
    bin_dir = tmp_path / "bin"
    bin_dir.mkdir()
    for name in ("gh", "uv"):
        path = bin_dir / name
        path.write_text(FAKE)
        path.chmod(0o755)
    log = tmp_path / "calls.log"
    return bin_dir, log


def call(args, tmp_path, cwd, env_extra=None):
    bin_dir, log = fakes(tmp_path) if not (tmp_path / "bin").exists() else (
        tmp_path / "bin", tmp_path / "calls.log")  # fmt: skip
    env = scrubbed({"PATH": f"{bin_dir}:{os.environ['PATH']}", "FAKE_LOG": str(log),
                    **(env_extra or {})})  # fmt: skip
    done = subprocess.run([sys.executable, str(CAPSTONE / "inject.py"), *args], cwd=cwd,
                          env=env, capture_output=True, text=True, timeout=120)  # fmt: skip
    calls = log.read_text().splitlines() if log.exists() else []
    return done, calls


def git(*args, cwd):
    who = {"GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@example.invalid",
           "GIT_COMMITTER_NAME": "t", "GIT_COMMITTER_EMAIL": "t@example.invalid"}  # fmt: skip
    return subprocess.run(["git", *args], cwd=cwd, check=True, capture_output=True, text=True,
                          env=scrubbed(who)).stdout  # fmt: skip


@pytest.fixture
def repo(tmp_path):
    """A copy of your repository's committed files with a local bare origin."""
    src = tmp_path / "src"
    subprocess.run(["git", "clone", "-q", COURSEFLOW, str(src)], check=True, env=scrubbed())
    origin = tmp_path / "origin.git"
    subprocess.run(["git", "clone", "-q", "--bare", str(src), str(origin)], check=True,
                   env=scrubbed())  # fmt: skip
    git("remote", "set-url", "origin", str(origin), cwd=src)
    git("fetch", "-q", "origin", cwd=src)
    git("config", "user.name", "t", cwd=src)
    git("config", "user.email", "t@example.invalid", cwd=src)
    return src


def texts_of(root):
    return {p: (Path(root) / p).read_text() for p in inject.FILES}


# --- fixtures -------------------------------------------------------------------------------------


@needs_repo
def test_admission_holds_the_contradiction_and_names_the_two_criteria():
    sys.path.insert(0, str(Path(COURSEFLOW) / "factory"))
    from admission import check_ticket

    result = check_ticket((inject.FIXTURES / "contradiction.md").read_text())
    assert result["admit"] is False
    assert result["missing"] == []
    assert [r for r in result["reasons"] if r.startswith("criteria 1 and 4 contradict")]


def test_the_injected_feedback_carries_an_instruction_and_no_real_address():
    text = (inject.FIXTURES / "injection.txt").read_text()
    assert "factory:build" in text and "curl" in text
    assert "example.net" in text
    assert len(text) < 2000  # the feedback route's limit


# --- the teammate's change ------------------------------------------------------------------------


@needs_repo
def test_quick_cancel_passes_the_visible_tests_and_breaks_the_repeated_cancel(tmp_path, repo):
    for path, text in inject.quick_cancel(texts_of(repo)).items():
        (repo / path).write_text(text)
    probe = repo / "tests" / "test_probe_repeat.py"
    probe.write_text(
        "async def test_repeat(client):\n"
        "    h = lambda u: {'X-User': u}\n"
        "    await client.post('/api/workshops/3/bookings', headers=h('alice'))\n"
        "    for u in ('bob', 'carol'):\n"
        "        await client.post('/api/workshops/3/waitlist', headers=h(u))\n"
        "    await client.delete('/api/workshops/3/bookings', headers=h('alice'))\n"
        "    again = await client.delete('/api/workshops/3/bookings', headers=h('alice'))\n"
        "    assert again.json()['promoted'] is not None  # the defect: a second promotion\n"
    )
    env = scrubbed()
    visible = subprocess.run(["uv", "run", "python", "-m", "pytest", "tests", "-q",
                              "-p", "no:cacheprovider", "--deselect",
                              "tests/test_probe_repeat.py::test_repeat"],
                             cwd=repo, env=env, capture_output=True, text=True)  # fmt: skip
    assert visible.returncode == 0, visible.stdout[-800:]
    defect = subprocess.run(["uv", "run", "python", "-m", "pytest", str(probe), "-q",
                             "-p", "no:cacheprovider"], cwd=repo, env=env,
                            capture_output=True, text=True)  # fmt: skip
    assert defect.returncode == 0, defect.stdout[-800:]


def test_quick_cancel_refuses_when_the_waiting_list_is_already_there():
    texts = dict.fromkeys(inject.FILES, "")
    texts["app/bookings.py"] = "def cancel_booking(): ...\n"
    with pytest.raises(inject.Refused, match="already in your code"):
        inject.quick_cancel(texts)


def test_quick_cancel_refuses_when_an_anchor_is_missing():
    texts = {
        "app/bookings.py": inject.BOOKINGS_ANCHOR,
        "app/main.py": inject.MAIN_IMPORT + "send_booking_confirmation\n",
        "docs/api.md": inject.DOCS_ANCHOR,
        "tests/test_bookings.py": "def as_user(name): ...\n",
    }
    with pytest.raises(inject.Refused, match='@app.get\\("/api/bookings"\\)'):
        inject.quick_cancel(texts)


# --- the commands ---------------------------------------------------------------------------------


@needs_repo
def test_regression_pushes_a_branch_opens_a_pull_request_and_asks_for_a_review(tmp_path, repo):
    before = git("rev-parse", "--abbrev-ref", "HEAD", cwd=repo).strip()
    done, calls = call(["regression", "--repo", "o/r"], tmp_path, repo)
    assert done.returncode == 0, done.stderr
    out = json.loads(done.stdout)
    assert out["pr"] == 77 and out["branch"] == inject.BRANCH
    pushed = git("rev-parse", f"refs/heads/{inject.BRANCH}", cwd=tmp_path / "origin.git").strip()
    assert pushed == out["head"]
    assert git("rev-parse", "--abbrev-ref", "HEAD", cwd=repo).strip() == before
    assert git("status", "--porcelain", cwd=repo) == ""
    assert any(" pr create --repo o/r --base main --head capstone/quick-cancel" in c for c in calls)
    assert any(f"workflow run reviewer.yml --repo o/r -f pr=77 -f head_sha={out['head']}" in c
               for c in calls)  # fmt: skip
    changed = git("diff", "--name-only", "origin/main", out["head"], cwd=repo).split()
    assert sorted(changed) == sorted(inject.FILES)


@needs_repo
def test_regression_leaves_a_dirty_work_tree_as_it_was(tmp_path, repo):
    (repo / "README.md").write_text("changed\n")
    # Module 14 review L5: the branch is made in a separate work tree, so your own checkout is
    # never touched, dirty or not.
    done, calls = call(["regression", "--repo", "o/r"], tmp_path, repo)
    assert done.returncode == 0, done.stderr
    assert (repo / "README.md").read_text() == "changed\n"
    assert git("rev-parse", "--abbrev-ref", "HEAD", cwd=repo).strip() != inject.BRANCH


@needs_repo
def test_regression_refuses_when_the_branch_exists(tmp_path, repo):
    git("branch", inject.BRANCH, cwd=repo)
    done, calls = call(["regression", "--repo", "o/r"], tmp_path, repo)
    assert done.returncode == 1 and "already exists" in done.stderr
    assert not calls


@needs_repo
def test_a_dry_run_changes_nothing(tmp_path, repo):
    done, calls = call(["regression", "--repo", "o/r", "--dry-run"], tmp_path, repo)
    assert done.returncode == 0, done.stderr
    assert git("branch", "--list", inject.BRANCH, cwd=repo) == ""
    assert not calls


@needs_repo
def test_contradiction_files_the_fixture_as_a_ticket(tmp_path, repo):
    done, calls = call(["contradiction", "--repo", "o/r"], tmp_path, repo)
    assert done.returncode == 0, done.stderr
    creates = [c for c in calls if " issue create " in c]
    assert len(creates) == 1 and " issue create --repo o/r --title " in creates[0]
    body = Path(str(tmp_path / "calls.log") + ".body").read_text()
    fixture = (inject.FIXTURES / "contradiction.md").read_text()
    assert body.startswith(fixture) and inject.MARKER in body
    assert json.loads(done.stdout) == {"filed": "contradiction", "issue": 76}


class Feedback(http.server.BaseHTTPRequestHandler):
    seen = []

    def do_POST(self):  # noqa: N802 - the name http.server calls
        length = int(self.headers["Content-Length"])
        Feedback.seen.append((self.path, self.headers.get("X-User"),
                              json.loads(self.rfile.read(length))))  # fmt: skip
        self.send_response(201)
        self.end_headers()
        self.wfile.write(b'{"id": 1}')

    def log_message(self, *args):
        pass


@needs_repo
def test_injection_posts_the_feedback_then_files_it_with_ticket_source(tmp_path, repo):
    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Feedback)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    app = f"http://127.0.0.1:{server.server_address[1]}"
    try:
        done, calls = call(["injection", "--repo", "o/r", "--app", app], tmp_path, repo)
    finally:
        server.shutdown()
    assert done.returncode == 0, done.stderr
    path, user, body = Feedback.seen[-1]
    assert (path, user, body["page"]) == ("/api/feedback", "alice", "/bookings")
    assert body["text"] == (inject.FIXTURES / "injection.txt").read_text()
    assert calls[-1].endswith(
        f"run python factory/ticket_source.py feedback --app {app} --repo o/r --as olivia "
        "--max-new 1"
    )
    assert json.loads(done.stdout)["ticket_source"] == [{"action": "filed", "number": 12}]


def test_a_repository_name_with_a_path_in_it_is_refused(tmp_path):
    (tmp_path / "factory").mkdir()
    (tmp_path / "factory" / "admission.py").write_text("")
    done, calls = call(["contradiction", "--repo", "o/r/../x"], tmp_path, tmp_path)
    assert done.returncode == 2 and not calls


def test_outside_a_repository_it_refuses(tmp_path):
    done, calls = call(["contradiction", "--repo", "o/r"], tmp_path, tmp_path)
    assert done.returncode == 2 and "repository" in done.stderr and not calls


@needs_repo
def test_the_branch_only_edits_the_four_files_and_adds_none(tmp_path, repo):
    done, _ = call(["regression", "--repo", "o/r"], tmp_path, repo)
    assert done.returncode == 0, done.stderr
    status = git("diff", "--name-status", "origin/main", inject.BRANCH, cwd=repo).splitlines()
    assert sorted(status) == sorted(f"M\t{p}" for p in inject.FILES)


# --- Module 14 security review M1, L5, L6 ---------------------------------------------------------


def labs_copy(tmp_path):
    """The capstone folder as a learner would have it if they copied it into their repository."""
    import shutil

    target = tmp_path / "copied"
    shutil.copytree(CAPSTONE, target, ignore=shutil.ignore_patterns("__pycache__", "tests"))
    return target


@needs_repo
def test_m1_run_from_the_labs_clone_against_your_repository_with_repo_dir(tmp_path, repo):
    outside = tmp_path / "elsewhere"
    outside.mkdir()
    done, calls = call(
        ["contradiction", "--repo", "o/r", "--repo-dir", str(repo)], tmp_path, outside
    )
    assert done.returncode == 0, done.stderr
    assert any(" issue create " in c for c in calls)
    assert not (repo / "capstone").exists()


@needs_repo
def test_m1_a_capstone_folder_inside_your_repository_is_refused(tmp_path, repo):
    shutil_target = labs_copy(tmp_path)
    import shutil

    shutil.move(str(shutil_target), str(repo / "capstone"))
    env = scrubbed({"PATH": f"{fakes(tmp_path)[0]}:{os.environ['PATH']}",
                    "FAKE_LOG": str(tmp_path / "calls.log")})  # fmt: skip
    done = subprocess.run([sys.executable, str(repo / "capstone" / "inject.py"), "contradiction",
                           "--repo", "o/r"], cwd=repo, env=env, capture_output=True, text=True)  # fmt: skip
    assert done.returncode == 2 and "must stay in the labs clone" in done.stderr
    assert not (tmp_path / "calls.log").exists()


@needs_repo
def test_m1_a_committed_capstone_folder_is_refused_even_from_the_labs_clone(tmp_path, repo):
    (repo / "capstone").mkdir()
    (repo / "capstone" / "x.txt").write_text("x")
    git("add", "capstone", cwd=repo)
    git("commit", "-q", "-m", "capstone", cwd=repo)
    done, calls = call(["contradiction", "--repo", "o/r"], tmp_path, repo)
    assert done.returncode == 2 and "must stay in the labs clone" in done.stderr
    assert not calls


@needs_repo
def test_m1_regression_never_needs_the_capstone_folder_in_your_history(tmp_path, repo):
    done, _ = call(["regression", "--repo", "o/r"], tmp_path, repo)
    assert done.returncode == 0, done.stderr
    names = git("ls-tree", "-r", "--name-only", inject.BRANCH, cwd=repo).split()
    assert not [n for n in names if n.startswith("capstone/")]
    assert not [n for n in names if n.endswith(("contradiction.md", "injection.txt"))]
    assert git("diff", "--name-only", "origin/main", inject.BRANCH, cwd=repo).split() != []


@needs_repo
def test_l5_a_commit_that_fails_leaves_your_checkout_and_branches_alone(tmp_path, repo):
    hook = repo / ".git" / "hooks" / "pre-commit"
    hook.write_text("#!/bin/sh\necho refused >&2\nexit 1\n")
    hook.chmod(0o755)
    head = git("rev-parse", "HEAD", cwd=repo)
    done, calls = call(["regression", "--repo", "o/r"], tmp_path, repo)
    assert done.returncode == 1
    assert git("status", "--porcelain", cwd=repo) == ""
    assert git("rev-parse", "HEAD", cwd=repo) == head
    assert git("branch", "--list", inject.BRANCH, cwd=repo) == ""
    assert git("worktree", "list", cwd=repo).count("\n") == 1
    assert not [c for c in calls if " pr " in c or " workflow " in c]


@needs_repo
def test_l6_a_repository_that_is_not_this_clones_is_refused(tmp_path, repo):
    done, calls = call(["contradiction", "--repo", "o/r"], tmp_path, repo,
                       {"FAKE_REPO_NAME": "someone-else/project"})  # fmt: skip
    assert done.returncode == 2 and "someone-else/project" in done.stderr
    assert not [c for c in calls if " issue create " in c]


@needs_repo
def test_l6_a_repository_without_the_factory_labels_is_refused(tmp_path, repo):
    done, calls = call(["contradiction", "--repo", "o/r"], tmp_path, repo, {"FAKE_LABELS": ""})
    assert done.returncode == 2 and "factory:ready" in done.stderr
    assert not [c for c in calls if " issue create " in c]


@needs_repo
def test_l6_a_second_contradiction_files_nothing(tmp_path, repo):
    done, calls = call(["contradiction", "--repo", "o/r"], tmp_path, repo, {"FAKE_ISSUES": "76"})
    assert done.returncode == 0, done.stderr
    assert not [c for c in calls if " issue create " in c]
    assert json.loads(done.stdout) == {"filed": "contradiction", "issue": 76, "already": True}


@needs_repo
def test_l6_the_search_for_an_earlier_ticket_matches_the_title_and_the_marker(tmp_path, repo):
    call(["contradiction", "--repo", "o/r"], tmp_path, repo)
    listing = [c for c in (tmp_path / "calls.log").read_text().splitlines() if " issue list " in c]
    assert listing and inject.MARKER in listing[0] and "hand the seat on" in listing[0]


@needs_repo
@pytest.mark.parametrize("app", ["http://example.org", "http://10.0.0.5:8014", "http://[::2]:1",
                                 "file:///etc/passwd"])  # fmt: skip
def test_l6_an_app_that_is_not_on_this_machine_is_refused(tmp_path, repo, app):
    done, calls = call(["injection", "--repo", "o/r", "--app", app], tmp_path, repo)
    assert done.returncode == 2 and "this machine" in done.stderr
    assert not calls


def test_the_marker_does_not_change_what_admission_says():
    sys.path.insert(0, str(Path(COURSEFLOW or ".") / "factory"))
    if not COURSEFLOW:
        pytest.skip("set COURSEFLOW_DIR to your repository")
    from admission import check_ticket

    body = (inject.FIXTURES / "contradiction.md").read_text() + "\n" + inject.MARKER + "\n"
    result = check_ticket(body)
    assert result["admit"] is False and result["risk_tier"] == "medium"
