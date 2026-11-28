# Module 4: Specifications and Acceptance Criteria (lab assets)

Copy the pieces into your own repository. Paths below are inside this folder; the right-hand column is where each goes.

| Here | Goes to | What it is |
|---|---|---|
| `specs/last-seat.md` | `specs/last-seat.md` | The reference spec for the last-seat bug. |
| `specs/TEMPLATE.md` | `specs/TEMPLATE.md` | The empty spec skeleton. |
| `tickets/one-line-complaint.md` | `factory/tickets/` | The vague ticket: one sentence. |
| `tickets/last-seat-pointer.md` | `factory/tickets/` | A ticket that only points at the spec in the repository. |
| `tickets/last-seat-issue-body.md`, `capacity-issue-body.md` | (used by the lab) | Issue bodies in the exact format the form produces. |
| `factory/prompts/spec-interview.md` | `factory/prompts/` | The interview prompt. |
| `factory/interview-turn.sh` | `factory/` | Runs the interview one `claude -p` call at a time. |
| `github/ISSUE_TEMPLATE/{factory-ticket,config}.yml` | `.github/ISSUE_TEMPLATE/` | The ticket form: the intake form of the ticket tracker. |
| `factory/admission.py`, `factory/tests/test_admission.py` | `factory/`, `factory/tests/` | Admission (the script that labels a ticket) and its tests. It reads tickets made with the form; a spec or pointer file goes to the wrapper directly. |
| `github/workflows/admission.yml` | `.github/workflows/` | Labels an issue `factory:ready` or `needs-human`. |
| `factory/verify-patch.sh`, `factory/check_last_seat_rules.py` | `factory/` | Judge an agent's `change.patch` with commands. |
| `factory/next-ticket.py`, `factory/tests/test_next_ticket.py`, `factory/tests/fixtures/` | `factory/`, `factory/tests/` | Deep Dive: pick the next ticket whose dependencies are closed. |
| `tickets/decompose/` | (Deep Dive) | One large spec, the four tickets it splits into, and the fixtures that show the pick order. |
| `spec-comparison.md` | `spec-comparison-m4.md` | The worksheet for the one-line ticket against the spec. |
| `checks.json`, `deep-dive.checks.json` | (run from the labs folder) | End-state checks for the lab and the Deep Dive. |
| `recorded-run/` | | Real runs for anyone who cannot run the agent. Its own `README.md` says what each folder shows, why the recorded issue numbers (9 and 10) differ from the lab page's (11 and 12), and why issue 10 changed label several times. |

## Run the tests

The application's `pyproject.toml` keeps `testpaths = ["tests"]`, so `uv run pytest` runs only the application tests.
Give the factory tests their path:

```bash
uv run python -m pytest factory/tests -q
```

Lint (same config as the application): `uv run ruff check factory`.

## Use the pieces

```bash
uv run python factory/admission.py --body-file body.md          # JSON; exit 0 admit, 1 hold, 2 usage error
gh issue list --state all --limit 200 --json number,title,state,body,labels | uv run python factory/next-ticket.py
factory/verify-patch.sh factory/runs/NAME/change.patch factory/runs/NAME   # clean working tree
factory/interview-turn.sh start factory/tickets/one-line-complaint.md
factory/interview-turn.sh answer "your answer"
```

Interactively, instead of the script: `claude "$(cat factory/prompts/spec-interview.md factory/tickets/one-line-complaint.md)"`.

Create the two labels before you push the workflow: `factory:ready` and `needs-human`. Push `admission.yml` to the
default branch: the `issues` event only runs the workflow file on the default branch. The workflow never adds
`factory:build`.

## Run the checks

The checks read two environment variables, the same two as Module 2:

```bash
export COURSEFLOW_REPO=YOUR-GITHUB-USER/courseflow-factory   # owner/name of your repository
export COURSEFLOW_DIR=$HOME/factory/courseflow-factory       # where you cloned it
uv run python labs/tools/run-checks.py labs/m4/checks.json
```

Run them from the root of the labs folder, with no agent run in flight.
