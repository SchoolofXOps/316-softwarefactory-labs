# Module 7: Verification, holdout scenarios, service twins and judges (lab assets)

Copy the pieces into your own repository. Paths below are inside this folder; the right-hand column is where each goes. Everything here was run against a real repository; `recorded-run/` holds what those runs produced and `recorded-run/RUNS.md` is the one table of every run.

| Here | Goes to | What it is |
|---|---|---|
| `github/workflows/implementer.yml` | `.github/workflows/implementer.yml` | The Module 6 workflow with one more job, `evaluate`, between `build` and `publish`. It replaces the Module 6 file. |
| `factory/bind.py` | `factory/` | Ties the holdout result to the exact change that will be published: the patch hash and the git tree id. |
| `factory/holdout_feedback.py` | `factory/` | The words that go back to the ticket after a holdout failure: behaviour categories only. |
| `factory/evidence.py`, `factory/status_text.py` | `factory/` | The Module 6 files with a holdout section in the evidence block and two new ticket messages. They replace the Module 6 files. |
| `factory/judge.py`, `factory/judge-agent.sh`, `factory/prompts/judge-rubric.md` | `factory/`, `factory/prompts/` | The LLM judge: rubric, prompt builder, answer reader, scoring. A soft signal, not wired into the workflow. |
| `factory/patch_report.py` | `factory/` | Says from a diff alone whether a patch changed code, edited tests, removed assertions or skipped tests. |
| `factory/rehearse-gate.sh` | `factory/` | The gate's steps on your own machine: apply a patch to a throw-away clone, run the checks, run the scenarios, decide. |
| `factory/tests/test_*.py` | `factory/tests/` | Tests for every script above and for the workflow file (`test_workflow_file.py` replaces the Module 6 one). |
| `twin/email_twin.py` | `twin/` in your repository **and** `twin/` in the evaluator repository | The email twin. |
| `evaluator/` | the root of your **private evaluator repository** | The runner, the scenarios, their tests. See `evaluator/README.md`. |
| `tickets/m7-email-confirmation.md` | `factory/tickets/` | The ticket that adds the confirmation email. Deliver it through the pipeline. |
| `tickets/m7-planted-counter.md` | `factory/tickets/` | A ticket whose agreed design has a flaw that passes every visible check. |
| `tickets/m7-seats-left.md` | `factory/tickets/` | A small, correct, read-only ticket (a seats-left total). On a base with the last-seat bug the gate blocks it; on the fixed base it passes. |
| `problem/` | `problem/` | The failing test the agent may edit, two tickets, and two scripted patches that make it pass without fixing anything. |
| `judge/` | `judge/` | Ten diffs, a blank labelling sheet, the reference labels (in `answer-key/`: do not open before you label), the recorded results of the checks on each diff, and the recorded judge runs. |
| `deep-dive/` | | Repeated scoring of one scenario, a structural check, a replay set of four past diffs. |
| `recorded-run/` | | One folder per real run and `RUNS.md`. |

## Set up once

1. Create a private repository for the evaluator and copy `evaluator/` and `twin/email_twin.py` into it.
2. In your application repository create the environment `evaluator` (Settings, Environments).
3. Create a fine-grained personal access token that can read **only** the evaluator repository, with the Contents permission set to read. Store it as the environment secret `EVALUATOR_TOKEN` of the `evaluator` environment, not as a repository secret.
4. Set the repository variable `EVALUATOR_REPO` to `<owner>/<evaluator repository>`.

```bash
gh api -X PUT repos/OWNER/REPO/environments/evaluator
gh secret set EVALUATOR_TOKEN --env evaluator          # paste the token when asked
gh variable set EVALUATOR_REPO --body OWNER/EVALUATOR_REPO
gh secret list --env evaluator                          # the name is listed, never the value
```

## Run the tests

```bash
uv run python -m pytest factory/tests -q                       # Modules 4 to 7 together
uv run ruff check
M7_RUNNER_DIR=../evaluator uv run python -m pytest factory/tests/test_rehearse_gate.py -q   # needs the runner
uv run --with pytest python -m pytest evaluator/tests -q       # in the evaluator repository
```

## The rules the gate holds

1. **The agent cannot read the scenarios or the token.** `EVALUATOR_TOKEN` is an environment secret. Only the job that names the environment receives it, and only one step of that job uses it: a checkout of the evaluator repository. `test_workflow_file.py` fails if the token is named anywhere else.
2. **Candidate code never runs next to the token.** In `evaluate` the patch is applied and the dependencies are installed first. The evaluator is fetched after that, in a step that runs no command. The scenarios run in a later step that has no secret in its environment. The runner refuses to start if an `EVALUATOR` variable is present anyway.
3. **The scenarios are read before the candidate runs.** The runner loads and hashes them into memory first, so a candidate that rewrites the files on disk changes nothing it is judged by.
4. **The result is bound to the change.** The runner records the git tree of the files it ran against. `bind.py` compares that tree with the one made when the patch was applied, and the `publish` job compares the tree of the commit it made with both. The evidence block in the pull request names the tree and the patch hash and says "yes" or "NO".
5. **Feedback is limited.** A holdout failure puts the failing behaviour categories on the ticket. No scenario name, no request, no count. The private result stays in the `evaluate` job and is never uploaded.
6. **A holdout failure goes to a person, not to a repair round.** Every round of feedback teaches the next patch a little of what is meant to be hidden. The Module 6 loop is unchanged: three agent steps and no more.
7. **A gate that cannot run stops the pull request.** If the token is missing or the evaluator cannot be read, `evaluate` fails, `publish` is skipped and the ticket says the gate could not run.
8. **The gate needs a green baseline.** It judges the whole build, so a base that fails the scenarios makes every change on it fail, including a correct, unrelated one. Fix the base first: this runner has no list of expected failures.
9. **The judge is not part of the gate.** It runs on your machine, on a diff, and what it says is advice.

## Try it

```bash
gh issue create --title "[ticket] Send a confirmation email when a booking is confirmed" --body-file factory/tickets/m7-email-confirmation.md
```

Read `recorded-run/RUNS.md` before you do: it says what each run left on the ticket and in the repository, and what the table does not support.
