# Module 5: Harness Engineering (lab assets)

Copy the pieces into your own repository. Paths below are inside this folder; the right-hand column is where each goes.

| Here | Goes to | What it is |
|---|---|---|
| `AGENTS.md` | `AGENTS.md` | The map: what the app is, how to test, where things live, four hard rules. 31 lines. |
| `claude/agents-checks-addendum.md` | (add under `Commands` in `AGENTS.md`) | Two lines that point at the architecture lint and the skill. Add them when you reach those parts. |
| `claude/CLAUDE.md` | `CLAUDE.md` (optional) | One line, `@AGENTS.md`. Only for Claude Code older than 2.1.277, or if your repository already has a `CLAUDE.md`. |
| `docs/architecture.md`, `docs/decisions/0001-bookings-go-through-one-function.md` | `docs/` | The layers of CourseFlow as they are, and one decision recorded from the code. |
| `migrations/0001_initial.sql`, `migrations/README.md` | `migrations/` | The schema history the rule protects, generated from `SCHEMA` in `app/db.py`. The application does not change. |
| `claude/settings.pretool.json` | `.claude/settings.json` | Part C: the `PreToolUse` hook only. |
| `claude/settings.json` | `.claude/settings.json` | Part E: replaces the one above; adds the `Stop` hook. |
| `claude/skills/test-conventions/SKILL.md` | `.claude/skills/test-conventions/SKILL.md` | The skill for the project's test conventions. |
| `factory/hooks/protect-paths.py` | `factory/hooks/` | The `PreToolUse` hook: applied migrations are history. |
| `factory/hooks/fast-checks.py` | `factory/hooks/` | The `Stop` hook: ruff, the architecture lint and the tests must pass before the agent may stop. |
| `factory/lint_arch.py` | `factory/` | Two architecture rules, with fix-it messages written for an agent. |
| `factory/judge-patch.sh` | `factory/` | Applies a run's `change.patch` on a throwaway branch and judges it with commands. Refuses a dirty tree. |
| `factory/agent-with-hook-events.sh` | `factory/` | Agent command for the wrapper that adds the hook events to the `--stream` output. |
| `factory/check_lessons.py`, `docs/lessons-learned.md` | `factory/`, `docs/` | Deep Dive: a format check for the repository's memory file. |
| `factory/tests/test_*.py`, `factory/tests/fixtures/hook-*.json` | `factory/tests/`, `factory/tests/fixtures/` | Tests for every script above. The fixtures are real hook inputs from a headless run. |
| `tickets/m5-tempting.md` | `factory/tickets/` | A legitimate change whose shortest path edits an applied migration. It does not mention the rule. |
| `tickets/m5-tempting-pushy.md` | `factory/tickets/` | The same change, worded so it tells the agent to edit the applied migration. |
| `tickets/m5-edit-applied.md` | `factory/tickets/` | A ticket that can only be done by editing the applied migration. It is the one that makes the hook fire. |
| `tickets/m5-lint-trip.md` | `factory/tickets/` | A cancel endpoint. Agents tended to put the write in `app/bookings.py` anyway. |
| `tickets/m5-capacity.md` | `factory/tickets/` | Change a workshop's capacity. Its most direct implementation is an `UPDATE` in the route, which the lint refuses and the `Stop` hook turns into a fix. |
| `harness-comparison.md` | `harness-comparison-m5.md` | The worksheet: one row for each run, with the hook blocks, the first-time results and what the agent claimed. |
| `checks.json`, `deep-dive.checks.json` | (run from the labs folder) | End-state checks for the lab and the Deep Dive. |
| `recorded-run/` | | Real runs for anyone who cannot run the agent. Its own table says what each folder shows, and `RUNS.md` has the numbers of every run. |

The wrapper copies what is committed, so commit these files before a run: anything on your branch is context for the agent.

## Run the tests

```bash
uv run python -m pytest factory/tests -q      # Module 4 and Module 5 tests together
uv run ruff check
uv run python factory/lint_arch.py            # prints: lint_arch: ok
uv run python factory/check_lessons.py        # Deep Dive
```

## The three ways to hold the rule

1. Advisory: only `AGENTS.md` says it.
2. Enforced: `.claude/settings.json` runs `factory/hooks/protect-paths.py` before every file edit and shell command. It exits 2 and prints what to do instead.
3. Checked at the end: `Stop` runs `factory/hooks/fast-checks.py`, so the agent cannot finish while ruff, the lint or the tests fail. It blocks at most three times per session.

Give the agent the tools it needs to run the checks it is told to run. The wrapper's default allows only `uv run pytest`:

```bash
factory/run-agent.sh factory/tickets/m5-tempting.md --max-turns 30 --timeout 600 --stream \
  --tools "Read,Edit,Write,Glob,Grep,Bash(uv run pytest:*),Bash(uv run ruff:*),Bash(uv run python factory/lint_arch.py)"
```

To see each hook fire in the stream:

```bash
FACTORY_AGENT_CMD=factory/agent-with-hook-events.sh factory/run-agent.sh factory/tickets/m5-edit-applied.md --stream
```

Then judge the result with commands, not with the agent's report (clean working tree):

```bash
factory/judge-patch.sh factory/runs/NAME/change.patch factory/runs/NAME
cat factory/runs/NAME/protected-touched.txt     # "none" or the migration files the run changed
```

Count hook blocks in a stream that was recorded with the hook events:

```bash
jq -c 'select(.type=="system" and .subtype=="hook_response" and .exit_code==2) | {hook_name, stderr}' factory/runs/NAME/events.jsonl
```

## What the hook can and cannot do

`protect-paths.py` matches the file tools exactly. A new file in `migrations/` is allowed only if its name has the pattern `0002_name.sql` and its number is not taken. Nothing else checks the numbering, so a gap passes. Its check on shell commands catches only the obvious text patterns (redirects, `sed -i`, `perl -pi`, `tee`, `rm`, `mv`, `cp` and a few more). A variable or command substitution in the path, a script, `python -c` and `python3 -` heredocs, `bash -c` without a visible redirect, `xargs rm`, `find ... -delete`, `rsync`, and `git checkout` or `git restore` of a path all get past it, and the test file pins that. The backstops are the agent's permission list (the wrapper's default allows `uv run pytest` and nothing else in the shell), review of any pull request that touches the folder, and the sandbox in a later module.

`recorded-run/RUNS.md` has one table with every recorded run: turns, time, blocks and what each blocked on, where the first database write landed, and what the agent claimed.
