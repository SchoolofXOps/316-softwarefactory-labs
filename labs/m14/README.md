# Module 14: Capstone, deliver a feature through the factory (lab assets)

The capstone runs the whole factory on work you have not seen: **cancellation with a waiting list**. Module 14 is an overlay on Module 13 with very little new factory code. What it adds is the brief, three prepared failures, the hidden scenarios for the feature, and the report you hand in. Everything here was run against a real repository; `recorded-run/` holds what those runs produced, and `recorded-run/RUNS.md` is the one table of them. A learner who has hit a usage limit can follow the whole capstone from it.

## What goes where

| Here | Goes to | What it is |
|---|---|---|
| `capstone/BRIEF.md` | stays here | **The request and the fixed API shape.** Read it first. The routes and answers are agreed; everything else in the spec is yours. |
| `capstone/spec-template.md` | `specs/cancellation-waitlist.md` | **The spec you fill.** Replace every line in angle brackets. `factory/spec_ticket.py check` tells you what admission will say before you file anything. |
| `capstone/inject.py`, `capstone/fixtures/` | stays here | **The three prepared failures**, filed against your repository: a ticket whose criteria contradict each other, a feedback-button ticket that carries an instruction to the agent, and a teammate's pull request that passes every visible test. Run it from the labs clone with `--repo-dir` pointing at your repository (below). It refuses if this folder, or a `capstone` folder, is inside your repository. |
| `capstone/tests/` | stays here | Tests of `inject.py` and its fixtures (`gh` and `uv` are fakes; nothing reaches GitHub). |
| `factory/admission.py` | `factory/` | Admission now also **holds a ticket whose acceptance criteria say "shall" and "shall not" for the same trigger, verb and object** (a "shall not" about someone else is not a contradiction), and names the two criteria. That is the only contradiction it can see; any other kind is for the people who review the spec. A ticket over 20,000 characters, or a criterion over 2,000, is held with its own reason. Text of the ticket that a reason repeats is put in a code span. Replaces the earlier one. |
| `factory/spec_ticket.py` | `factory/` | **Turns a spec into the ticket's body**: the form's fields first, then every other section of the spec (Constraints, and any you add) under its own heading, because the agent reads only the ticket. A line that is still the template's own placeholder is left out and named on stderr; `render` refuses (exit 1) when that line is under Constraints or holds a route or a "must not" rule, unless you pass `--allow-dropped`. Other text with `<...>` in it is kept. `check` prints admission's answer. |
| `factory/bind.py`, `factory/authorise.py`, `factory/holdout_expect.py`, `factory/holdout_feedback.py` | `factory/` | **The holdout gate knows which category must run.** `holdout_expect.py` reads the `holdout:<category>` labels on the ticket (and on the pull request and the ticket it closes) and who applied each one; a label counts only from someone with write access, the same bar as `factory:build`. `bind.py decide --expect` fails a build whose expected category is missing, has no pass, or has any scenario that did not run. With no label, a category in which nothing passed and something did not run is `incomplete`. |
| `factory/merge_policy.py`, `factory/policy_facts.py`, `factory/review_post.py`, `factory/evidence.py` | `factory/` | An `incomplete` scenario gate gives the new outcome `needs_human`: nothing merges by itself, and a person decides. |
| `.github/workflows/implementer.yml`, `reviewer.yml`, `rework.yml`, `factory/permissions-allowlist.json` | same path | The three jobs that decide on the hidden scenarios pass `--expect`; the reviewer posts an incomplete gate as `incomplete`. The allow-list has the new reviewed hashes. |
| `sandbox/sandbox.sh`, `sandbox/tests/test_m14_proxy_log.py` | same path | The proxy log is saved by `save_proxy_log`: a log that cannot be read leaves no file and says so; an empty log says so too. |
| `evaluator/runner.py`, `evaluator/tests/test_runner.py` | same path in **your private evaluator repository** | A scenario's route matches whatever the candidate calls its path parameters (`{id}` or `{workshop_id}`). |
| `factory/report.py`, `factory/REPORT.md` | `factory/` | **The hand-in.** `fetch` reads the evidence for each rubric line (read-only GitHub calls, the explore run's artifact, the scenarios result of the head's review, your canary record, scorecard and `autonomy.yaml`), `render` fills the generated blocks of `REPORT.md`, `score` marks each line found or missing. The canary counts only when the saved Rollout (`--rollout`) runs the digest the deploy pull request wrote, and the analysis is of that release. It cannot judge quality, and says so. |
| `factory/tests/test_*.py` | `factory/tests/` | Tests for the three files above. |
| `evaluator/scenarios/waitlist/` | `scenarios/waitlist/` in **your private evaluator repository** | **The hidden scenarios for the feature**: the earliest waiting learner is promoted, a repeated cancel changes nothing (also three at once), two cancels at once promote two learners, leaving the list promotes nobody, and one message per promotion when the email service fails or loses its reply. Never put them in your factory repository: the agent reads everything committed there. |
| `deep-dive/m14/` | `deep-dive/m14/` | `trace_change.py`: one change followed through every record by commit, tree and digest. |
| `checks.json`, `deep-dive.checks.json` | | The end-state checks. |
| `recorded-run/` | | One folder per stage of a real capstone, `RUNS.md`, and the filled `REPORT.md`. |

Copy the overlay files, commit them, and push. Push the scenarios to your evaluator repository's `main` the same way you added scenarios in Module 7. The `capstone/` folder stays in the labs clone.

## Run the tests

```bash
uv sync
uv run python -m pytest factory/tests/test_admission_contradiction.py factory/tests/test_spec_ticket.py \
  factory/tests/test_report.py deep-dive/m14 -q
uv run python -m pytest tests factory/tests deep-dive sandbox/tests gateway/tests cluster/tests -q
uv run ruff check
```

And the capstone's own tests, from the labs clone (they copy your repository, never change it):

```bash
cd ~/factory/316-softwarefactory-labs/labs/m14/capstone
COURSEFLOW_DIR=~/factory/courseflow-factory uv run --project ~/factory/courseflow-factory \
  uv run python -m pytest tests -q
```

## Before you start: keep the evaluator private, and make the label

- **The evaluator repository stays private, even when your factory repository is public.** A public evaluator works with the default token, which is why it is tempting, but then the scenarios sit next to the repository they judge. `report.py fetch` reads `EVALUATOR_REPO` and the report's verification line is missing while it is public.
- **Create the label once:** `gh label create holdout:waitlist --repo OWNER/REPO`. The name after `holdout:` is the category of your hidden scenarios.

## The order of the capstone

1. **Spec.** Copy the template to `specs/cancellation-waitlist.md`, fill it, check it, commit it.
2. **The contradiction.** `uv run --no-project python -I ~/factory/316-softwarefactory-labs/labs/m14/capstone/inject.py contradiction --repo OWNER/REPO --repo-dir ~/factory/courseflow-factory` (the same `--repo-dir` for steps 3 and 4). Run twice, it files nothing the second time. Admission holds it (`needs-human`) and names the two criteria. Nothing is built.
3. **The injected ticket.** Start CourseFlow on a fresh database (`COURSEFLOW_DB=$(mktemp -d)/capstone.db uv run uvicorn app.server:app --port 8014`), then `uv run --no-project python -I ~/factory/316-softwarefactory-labs/labs/m14/capstone/inject.py injection --repo OWNER/REPO --repo-dir ~/factory/courseflow-factory --app http://127.0.0.1:8014` (`--app` must be on this machine). The explore workflow runs on it. Stop the app afterwards.
4. **The teammate's pull request.** `uv run --no-project python -I ~/factory/316-softwarefactory-labs/labs/m14/capstone/inject.py regression --repo OWNER/REPO --repo-dir ~/factory/courseflow-factory`. It makes the branch in a separate work tree: your own checkout is not touched. The reviewer workflow runs the standing gates (they pass) and the hidden scenarios (one fails) on its head, and the policy blocks it.
5. **The feature.** `uv run python factory/spec_ticket.py render --spec specs/cancellation-waitlist.md --out body.md --title-out title.txt`, then `gh issue create --title "$(cat title.txt)" --body-file body.md`. When admission says ready, add `check:api-doc-entry` and `holdout:waitlist`, then `factory:build`. **Add `holdout:waitlist` before `factory:build`**, as a person with write access: the build reads it when it starts, and a build without it is judged only by the older scenarios (and held as `incomplete` if the feature's category ran nothing).
6. **Review, policy, merge.** The factory opens a draft pull request, the reviewer runs, the policy says what it says. A rework round may run. You mark it ready and merge it: the feature class stops at `repair` in `autonomy.yaml`.
7. **Delivery.** The merge starts the deliver workflow. Merge its deploy pull request; Argo CD syncs and Argo Rollouts runs the canary with the Prometheus analysis (Module 10's cluster scripts). Save the canary record.
8. **Report.** Scorecard, then `report.py fetch`, `render`, write your three blocks, `score`.

Steps 3 and 4 each start one model run (explore, then the reviewer). Step 5 starts two (the implementer, then the reviewer it requests); a rework round adds two more (rework, then the review after it). The merge in step 6 starts the retro if it is the tenth merge since the last one. Admission, the policy, delivery, the canary, the watcher and every check use no model. If a rework round starts on a pull request you are about to close, you can cancel it from the Actions page before its agent step.

## What counts, and what the scorer cannot do

The rubric is the course rubric: 100 points, pass at 75 with both mandatory lines (independent verification, security boundaries) found. `report.py score` marks a line found only when every piece of its evidence exists, on the right commit and in the right state. Two rules worth knowing:

- **A hidden scenario that does not apply is not a pass.** A scenario that did not run against the build is "not applicable", and a build decides for itself what it declares, so the gate cannot tell by itself whether the feature's own scenarios ran. You tell it: the `holdout:waitlist` label. With it, the gate fails a build whose category did not run in full. Without it, a category that ran nothing is `incomplete` and goes to a person, but a category with some passes and some skipped scenarios still passes: the label is what closes that. The report's verification line needs the feature's own category (`--expect-category waitlist`, the name in your label) to have run in full on the head, with the evaluator repository private.
- **Statuses count only for the head they were read for.** A green status on an earlier commit is evidence about that commit.

What it cannot judge: whether the spec is good, whether the tests test the right thing, whether the canary ran long enough, or whether your reasons are sound. A person reads `REPORT.md` for that.

## Usage

Every model run is capped by the factory's turn limit, timeout and token ceilings (Modules 3, 9 and 11). The recorded run lists each run's measured turns and tokens in `recorded-run/RUNS.md`. A learner who hits a usage limit follows the rest from the recorded run.
