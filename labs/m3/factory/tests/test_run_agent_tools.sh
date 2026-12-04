#!/usr/bin/env bash
# The tool list of factory/run-agent.sh: only the named tools exist. Plain bash, no test framework, no subscription needed:
# the agent is replaced by tests/stub-agent.sh through FACTORY_AGENT_CMD.
# Needs Docker running and the agent image built (see the README).
# Prints PASS/FAIL per case and exits non-zero if any case failed.
set -u

here=$(cd "$(dirname "$0")" && pwd)
wrapper=$here/../run-agent.sh
stub=$here/stub-agent.sh
work=$(mktemp -d "${TMPDIR:-/tmp}/run-agent-test.XXXXXX")
trap 'rm -rf "$work"' EXIT

passed=0; failed=0
pass() { echo "PASS: $1"; passed=$((passed + 1)); }
fail() { echo "FAIL: $1${2:+ ($2)}"; failed=$((failed + 1)); }
expect_eq() { # name expected actual
  if [ "$2" = "$3" ]; then pass "$1"; else fail "$1" "expected '$2', got '$3'"; fi
}
expect_true() { # name command...   (the command's exit status is the assertion)
  local name=$1; shift
  if "$@" >/dev/null 2>&1; then pass "$name"; else fail "$name" "command failed: $*"; fi
}
# Read one top-level or nested key from a pretty-printed JSON file (no jq on purpose).
jget() { # file key
  sed -n 's/^ *"'"$2"'": \(.*[^,]\),\{0,1\}$/\1/p' "$1" | head -n 1 | sed 's/^"\(.*\)"$/\1/'
}
agent_containers() { docker ps -a --filter name=factory-agent- -q | sort; }

# --- fixtures: a tiny git repository standing in for the learner's repository ---------------
repo=$work/repo
mkdir -p "$repo" && cd "$repo" || exit 1
git init -q . && git config user.email t@example.com && git config user.name t
echo "# fixture" > README.md
mkdir app && echo "print('hi')" > app/main.py
printf '.venv/\nfactory/runs/\n' > .gitignore
git add -A && git commit -q -m fixture

ticket() { printf 'STUB_MODE: %s\n\nDo the thing.\n' "$1" > "$work/ticket-$1.md"; echo "$work/ticket-$1.md"; }
token_file=$work/agent.env
secret="sentinel-$RANDOM$RANDOM-not-a-real-token"
echo "CLAUDE_CODE_OAUTH_TOKEN=$secret" > "$token_file"; chmod 600 "$token_file"

# Run the wrapper; stdout/stderr and exit code are kept for assertions.
run() { # extra env assignments are passed through "env"
  rc=0
  env FACTORY_AGENT_ENV="$token_file" FACTORY_AGENT_CMD="$stub" "$@" >"$work/stdout" 2>"$work/stderr" || rc=$?
}

before=$(agent_containers)
t_ok=$(ticket ok)

# --allowedTools only auto-approves; --tools decides which tools exist (bare names, no patterns).
out=$work/ok
run "$wrapper" "$t_ok" --budget 0.50 --tools "Read,Edit" --out "$out"
expect_eq "tools: exit 0" 0 "$rc"
expect_true "tools: only the named tools exist" grep -q -- '--allowedTools Read,Edit --max-budget-usd 0.50 --tools Read,Edit"' "$out/result.json"

# --- 2b. the tool list: bare names, Skill only for a repository with skills, never a fallback ----
run "$wrapper" "$t_ok" --out "$work/tools-default"
expect_true "tools: the default list gives bare names, Bash without its pattern" grep -q -- '--tools Read,Edit,Write,Glob,Grep,Bash"' "$work/tools-default/result.json"
run "$wrapper" "$t_ok" --tools "Read,Bash(uv run pytest:*),Bash(git diff:*),Read" --out "$work/tools-dup"
expect_true "tools: repeated names are listed once" grep -q -- '--tools Read,Bash"' "$work/tools-dup/result.json"
mkdir -p .claude/skills/demo && echo "# demo" > .claude/skills/demo/SKILL.md
git add -A && git commit -q -m skill
run "$wrapper" "$t_ok" --tools "Read,Edit" --out "$work/tools-skill"
expect_true "tools: a repository with skills keeps the Skill tool" grep -q -- '--tools Read,Edit,Skill"' "$work/tools-skill/result.json"
git reset -q --hard HEAD~1
# the "$(id)" case must reach the wrapper as text
# shellcheck disable=SC2016
for bad in "" "," "Read, Edit" "Read,,Edit" "Read;touch x" 'Bash(uv run pytest:*' '$(id)' "Read,*"; do
  run "$wrapper" "$t_ok" --tools "$bad" --out "$work/tools-bad"
  expect_eq "tools: refuse '$bad' -> exit 2" 2 "$rc"
  expect_true "tools: refusal of '$bad' says what is wrong" grep -q 'tool names' "$work/stderr"
  expect_true "tools: nothing ran for '$bad'" test ! -e "$work/tools-bad/result.json"
done

expect_eq "cleanup: no factory-agent container left" "$before" "$(agent_containers)"

echo
echo "$passed passed, $failed failed"
[ "$failed" -eq 0 ]
