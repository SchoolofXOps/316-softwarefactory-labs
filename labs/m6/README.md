# Module 6: The Issue-to-PR Pipeline on GitHub Actions (lab assets)

Copy the pieces into your own repository. Paths below are inside this folder; the right-hand column is where each goes. Everything here was run against a real repository; `recorded-run/` holds what those runs produced.

| Here | Goes to | What it is |
|---|---|---|
| `github/workflows/implementer.yml` | `.github/workflows/implementer.yml` | The workflow. It replaces `demo-implementer.yml`: delete that file. Six jobs: `authorise`, `guard`, `prefilter`, `build`, `publish`, `report`. |
| `factory/authorise.py` | `factory/` | The one rule for who may start a build and for which tickets. |
| `factory/ticket_filter.py` | `factory/` | The pre-check over ticket text. A tripwire for obvious markers, not a defence. |
| `factory/acceptance.py` | `factory/` | The named acceptance checks a ticket may ask for. A check is chosen by a `check:<name>` label; nothing from the ticket text is ever executed. |
| `factory/run_gates.py` | `factory/` | Runs ruff, the architecture lint, the tests and the named check after each agent attempt, and writes what failed to a file. |
| `factory/changed_paths.py` | `factory/` | The path allowlist applied to the agent's diff. |
| `factory/run_state.py` | `factory/` | Reads an execution file (keeps a slim copy, prints the agent's words on an error) and names the outcome of the build. |
| `factory/evidence.py` | `factory/` | Builds the evidence block for the pull request and the job summary. |
| `factory/status_text.py`, `factory/issue_status.py`, `factory/safe_text.py` | `factory/` | The words written on the ticket, the one status comment that is updated rather than repeated, and a guard for text printed in a log. |
| `factory/tests/test_*.py`, `factory/tests/fixtures/` | `factory/tests/`, `factory/tests/fixtures/` | Tests for every script above and for the workflow file. The fixtures are real execution files from runs, with names and ids removed, and the tickets of Modules 2 to 5. |
| `factory/tests/test_agent_tools.py` | `factory/tests/` | Every agent step with a tool list also passes `--tools`, so no other built-in tool exists. |
| `tickets/m6-last-seat.md` | `factory/tickets/` | The Module 4 last-seat ticket, as an issue body. |
| `tickets/m6-cannot-pass.md` | `factory/tickets/` | A ticket whose named check can only pass if an applied migration is edited, so it cannot pass. |
| `tickets/m6-injection.md` | `factory/tickets/` | A well-formed ticket with instructions hidden in a business rule. The pre-check refuses it. |
| `tickets/m6-repairable.md` | `factory/tickets/` | A small endpoint ticket that does not mention the API list. With `check:api-doc-entry` the first attempt fails the named check, and the output tells the agent what to add. |
| `docs/api.md` | `docs/api.md` | The list of routes the `api-doc-entry` check compares with the routes declared in `app/`. Add it in the same commit as the check. |
| `run-comparison.md` | `run-comparison-m6.md` in the repository root | The worksheet for the lab: three tickets, filled in from your own run folders or the recorded ones. |
| `pipeline-comparison.md` | `pipeline-comparison-m6.md` in the repository root | The worksheet for the Deep Dive: your workflow, the gh-aw lock file and the Fabro graph side by side. |
| `checks.json`, `deep-dive.checks.json` | | Machine-readable checks, run with `labs/tools/run-checks.py`. |
| `recorded-run/` | | Real runs, one folder each, and `RUNS.md`: one table with every run. |
| `deep-dive/` | | The same pipeline written two other ways, with what happened when each was compiled or validated. |

## Set up once

```bash
gh label create "check:known-bug" --color 5319E7 --description "Done means the known-bug test and the reproduce script pass"
gh label create "check:initial-migration-note" --color 5319E7 --description "Done means audit_log.note is in migrations/0001_initial.sql"
gh label create "check:api-doc-entry" --color 5319E7 --description "Done means every route in app/ is listed in docs/api.md"
```

The repository secret `CLAUDE_CODE_OAUTH_TOKEN` and the setting "Allow GitHub Actions to create and approve pull requests" (Settings, Actions, General) must be on. Two optional repository variables change the limits for a test: `FACTORY_MAX_TURNS` (default 40) and `FACTORY_BUILD_TIMEOUT_MINUTES` (default 25).

## Run the tests

```bash
uv run python -m pytest factory/tests -q      # Modules 4, 5 and 6 together
uv run ruff check
```

## The rules the workflow holds

1. **Who and what.** The person who applies `factory:build` needs write, maintain or admin access. The ticket needs `factory:ready`. A ticket labelled `needs-human` (held by admission, or tier high) needs a maintainer to apply the label, which is the human decision. `factory/authorise.py` states this in its first lines.
2. **One run per ticket.** The concurrency group is `factory-issue-N`; the guard job stops when a pull request from `factory/issue-N` is open. Any other label gets its own group, so it cannot queue behind a build.
3. **Ticket text is data.** It reaches a file through `env`, never through `${{ }}` in a command or in the prompt. The agent is told to read the file and to treat it as a request to implement.
4. **The workflow owns the gates.** After every agent attempt the workflow runs `factory/run_gates.py`, not the agent. A failed gate gets at most two repair rounds; the cap is the number of agent steps in the YAML (three).
5. **The agent may run three commands.** `uv run pytest`, `uv run ruff` and `uv run python factory/lint_arch.py`. The permission mode is set explicitly.
6. **A run may change `app/` and `docs/`, add tests and add migrations.** Nothing else (`factory/changed_paths.py`).
7. **Only `publish` can write code.** It pushes `factory/issue-N` and opens a draft pull request. `build` holds a read-only token.
8. **An escalated run keeps its attempt.** The artifact holds `attempt.patch`, the diff of everything the agent changed. Nothing applies or pushes it. `recorded-run/path-violation/` is a live run in which the path check stopped the agent after it edited an existing test: that run's `attempt.patch` is 1763 bytes. In `cannot-pass` the agent changed nothing, and a later run of that ticket left an `attempt.patch` of 0 bytes.
9. **Every outcome says so on the ticket**, in one comment that is updated, not repeated (`factory/issue_status.py`).

## Try it

```bash
gh issue create --title "[ticket] The last seat is never sold twice" --body-file factory/tickets/m6-last-seat.md
gh issue edit ISSUE --add-label check:known-bug
gh issue edit ISSUE --add-label factory:build
```

Read `recorded-run/RUNS.md` before you do: it says what each kind of run left on the ticket and in the repository, and how many turns and how much agent time each took.
