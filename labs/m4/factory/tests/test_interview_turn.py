"""interview-turn.sh starts the agent with only the tools it names.

--allowedTools only auto-approves; --tools decides which tools exist. The "agent" is a stub on PATH
that records its arguments. No model and no credential.
"""

import os
import subprocess
from pathlib import Path

import pytest

SCRIPT = Path(__file__).resolve().parents[1] / "interview-turn.sh"
STUB = """#!/bin/sh
printf '%s\\n' "$@" > "$STUB_ARGS"
cat > /dev/null
echo '{"session_id": "stub", "is_error": false, "result": "ok"}'
"""


@pytest.fixture
def repo(tmp_path):
    (tmp_path / "bin").mkdir()
    (tmp_path / "bin" / "claude").write_text(STUB)
    (tmp_path / "bin" / "claude").chmod(0o755)
    (tmp_path / "specs").mkdir()
    (tmp_path / "specs" / "TEMPLATE.md").write_text("template\n")
    (tmp_path / "factory" / "prompts").mkdir(parents=True)
    (tmp_path / "factory" / "prompts" / "spec-interview.md").write_text("interview\n")
    (tmp_path / "request.md").write_text("request\n")
    return tmp_path


def turn(repo, *args):
    env = {
        "HOME": str(repo),
        "PATH": f"{repo / 'bin'}{os.pathsep}{os.environ['PATH']}",
        "STUB_ARGS": str(repo / "args.txt"),
    }
    done = subprocess.run(
        ["bash", str(SCRIPT), *args], cwd=repo, env=env, capture_output=True, text=True
    )
    assert done.returncode == 0, done.stderr
    argv = (repo / "args.txt").read_text().splitlines()
    return {flag: argv[argv.index(flag) + 1] for flag in ("--tools", "--allowedTools")}


@pytest.mark.parametrize("turns", [[("start", "request.md")], [("start", "request.md"), ("answer", "yes")]])
def test_each_turn_has_only_the_tools_it_names(repo, turns):
    for args in turns:
        given = turn(repo, *args)
    assert given["--tools"] == "Read,Glob,Grep,Write"
    assert given["--allowedTools"] == "Read,Glob,Grep,Write(specs/*.md)"


def test_a_repository_with_skills_keeps_the_skill_tool(repo):
    (repo / ".claude" / "skills" / "demo").mkdir(parents=True)
    assert turn(repo, "start", "request.md")["--tools"] == "Read,Glob,Grep,Write,Skill"
