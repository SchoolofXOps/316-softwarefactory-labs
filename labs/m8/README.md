# Module 8: Automated review, rework and a merge policy written as code (lab assets)

Copy the pieces into your own repository. Paths below are inside this folder; the right-hand column is where each goes. Everything here was run against a real repository; `recorded-run/` holds what those runs produced and `recorded-run/RUNS.md` is the one table of every run.

| Here | Goes to | What it is |
|---|---|---|
| `github/workflows/implementer.yml` | `.github/workflows/implementer.yml` | The Module 7 workflow with two more jobs: `wip` (the review queue's limit, before `build`) and `review` (after `publish`, asks the reviewer to read the new pull request). It replaces the Module 7 file. |
| `github/workflows/reviewer.yml` | `.github/workflows/` | The automated review: six jobs, started by dispatch. |
| `github/workflows/rework.yml` | `.github/workflows/` | One rework round, started by the reviewer's last job after a failing verdict. |
| `github/CODEOWNERS` | `.github/CODEOWNERS` | Who must approve changes to the files that make the factory work. Replace `@OWNER` with your own user name first. |
| `REVIEW.md` | repository root | The review standards: ten rules with ids, three severities. The reviewer reads this file from the default branch. |
| `factory/verdict.py`, `factory/diffparse.py` | `factory/` | The structured verdict: parse the reviewer's reply, check it, drop findings that do not quote the diff, decide the verdict. |
| `factory/risk.py`, `factory/merge_policy.py`, `factory/merge-policy.json`, `factory/codeowners.py`, `factory/policy_facts.py` | `factory/` | Risk tiers from paths, the four-outcome policy, the setting that keeps the fourth outcome off, the CODEOWNERS reader, the live facts the policy reads. |
| `factory/describe_check.py`, `factory/review_input.py`, `factory/review_post.py` | `factory/` | The description check, what the reviewer reads (as files), what is written back. |
| `factory/rework_guard.py` | `factory/` | Round counting, the cap of two, and what a rework may change. |
| `factory/queue_stats.py` | `factory/` | Queue depth, pickup delay and the work-in-progress check. |
| `factory/status_text.py` | `factory/` | The Module 7 file with the `wip_limit` message and a longer `pr_opened`. It replaces the Module 7 file. |
| `factory/prompts/reviewer.md` | `factory/prompts/` | The reviewer's instructions. |
| `factory/tests/test_*.py` | `factory/tests/` | Tests for every script above and for the three workflow files (`test_workflow_file.py` replaces the Module 7 one). |
| `prs/` | anywhere you keep them | Three prepared pull requests as patches with their descriptions (a docs change, a booking change with a planted defect, a workflow change) and a fourth that shows the two-round cap. |
| `deep-dive/` | `deep-dive/` | The reviewer measured on ten diffs with known defects, and four attempts to talk it into approving. |
| `recorded-run/` | | One folder per real run and `RUNS.md`. |

## Set up once

1. Replace `@OWNER` in `.github/CODEOWNERS` with your own GitHub user name, or with a team. A user or team named there needs write access to the repository, or GitHub ignores the line.
2. Actions must be allowed to create pull requests (it already is if Module 6 worked). The reviewer needs no new secret: it uses the same `CLAUDE_CODE_OAUTH_TOKEN` and the same `evaluator` environment as Module 7.
3. Optional: set the review queue limit. Without it the limit is 5 open factory pull requests.

```bash
gh variable set FACTORY_WIP_LIMIT --body 3
```

## Run the tests

```bash
uv run python -m pytest factory/tests -q                  # Modules 4 to 8 together
uv run python -m pytest deep-dive/tests -q                # the replay script
uv run ruff check
actionlint .github/workflows/implementer.yml .github/workflows/reviewer.yml .github/workflows/rework.yml
```

## The rules the pipeline holds

1. **The reviewer reads cold.** It is given files: the diff (fetched by commit ids), the description, the ticket. It has a read-only token and the tools `Read`, `Glob` and `Grep`. Nothing that came from the pull request is ever a command line.
2. **The standards and the harness are the default branch's.** The model job checks out the default branch, never the pull request. `REVIEW.md`, `AGENTS.md` and `.claude/` therefore cannot be changed by the change that is being judged. (On pull-request events the agent action does the same by restoring those paths from the base branch; this workflow is dispatched, so it gets the property by construction.)
3. **The model proposes, code decides.** A finding is kept only if its rule is in `REVIEW.md`, its file is in the diff and its quote is a line of that file's diff. The verdict is recomputed from the kept findings: a model that says `pass` next to a kept blocker is overridden, a model that says `fail` with nothing left standing is `unusable`. Nothing merges on `unusable`.
4. **Evidence is bound to the commit.** Statuses belong to the commit they were posted on; the checks and the scenarios also carry the tree id, and the policy compares it with the head's tree.
5. **Rework is narrow and capped.** A round may change only files named in kept blocker or major findings, plus new test files. The standing checks and the hidden scenarios run again on the whole reworked change before anything is pushed. The round count is a trailer line in the commits (`Factory-Rework-Round: N`). After two rounds a person takes over. A pull request that touches `.github/`, `factory/`, an existing test or an applied migration is never reworked by the factory.
6. **The merge policy never merges.** It writes a status and a comment. The fourth outcome, `merge_without_human_review`, is implemented and tested and is switched off by `factory/merge-policy.json`.
7. **The queue has a limit.** When open factory pull requests reach `FACTORY_WIP_LIMIT`, the implementer starts no build and the ticket says why.

## Try it

```bash
# a pull request of your own, then ask for a review of it
gh workflow run reviewer.yml -f pr="$PR"
gh pr view "$PR" --comments
uv run python factory/queue_stats.py stats --repo OWNER/REPO
```

Read `recorded-run/RUNS.md` before you do: it says what each run left on the pull request, and what the table does not support.

## What a free repository can and cannot enforce

Read `CODEOWNERS` as advice until a branch protection rule or a ruleset makes it binding: GitHub only blocks a merge for a missing code-owner approval when "Require review from Code Owners" is on, and the same for the commit statuses this module posts (`factory/review`, `factory/checks`, `factory/scenarios`, `factory/merge-policy`) when they are listed as required. Whether your repository can switch those on depends on its plan and visibility; check the settings page of the repository before you rely on it. The evidence file for this module records what was checked and what was not.
