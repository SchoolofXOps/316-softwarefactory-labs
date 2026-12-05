# Module 12: Maintenance and feedback tasks, ticket sources, ratchets and retros (lab assets)

Copy the pieces into your own repository. Paths below are inside this folder; the right-hand column is where each goes. Module 12 is an overlay on Module 11: only files that are new or changed are here. Everything here was run against a real repository. `recorded-run/` holds what those runs produced, and `recorded-run/RUNS.md` is the one table of them. No kind cluster is needed in this module.

| Here | Goes to | What it is |
|---|---|---|
| `factory/ticket_source.py` | `factory/` | **The ticket sources.** `monitor` reads CourseFlow's request log (or the factory's own ledger), files one ticket when errors pass a threshold within a window, and comments on that same ticket when the problem comes back. `feedback` reads the app's feedback list and files one ticket per kind of feedback. Both find the ticket through the API by a fingerprint in a hidden marker. It runs next to the app with your `gh` login: the app holds no GitHub token. |
| `app/feedback.py`, `app/main.py`, `app/db.py`, `app/templates/base.html`, `migrations/0002_feedback.sql` | same paths | **The feedback button** on every page. `POST /api/feedback` stores what a person writes in a new table; `GET /api/feedback` lists it for an organizer. `main.py`, `db.py` and `base.html` replace the earlier ones. |
| `github/workflows/explore.yml` | `.github/workflows/` | **Explore**: for a new ticket from a ticket source, an agent in the Module 9 sandbox checks the claim against the code. It is read-only, its copy of the code is thrown away, and it answers with one JSON object. A trusted step adds exactly one of `easy`, `needs-human`, `not-a-bug`, plus `explored`, and one comment with the evidence. |
| `factory/explore_result.py`, `factory/prompts/explore.md`, `factory/untrusted.py`, `factory/safe_text.py` | `factory/` | Which tickets may be explored (and the day's cap), how the answer becomes a label, the fixed-format comment, and the file the agent reads (only the repository's own people, fenced as untrusted text). |
| `factory/typecheck.py`, `factory/strict-exceptions.txt` | `factory/` | **The stricter check**: `mypy --strict` on `app/`, minus an exception list that can only shrink. |
| `github/workflows/ratchet.yml`, `factory/prompts/ratchet.md` | `.github/workflows/`, `factory/prompts/` | **The ratchet**: started by hand (no schedule, on purpose), fixes one file from the list, takes it off, and opens one draft pull request. |
| `github/workflows/retro.yml`, `factory/retro_gate.py`, `factory/prompts/retro.md` | `.github/workflows/`, `factory/` | **The retro**: after merges, throttled, reads the merged work and proposes at most one small edit to `AGENTS.md` as a draft pull request for you to review. |
| `sandbox/sandbox.sh`, `sandbox/tests/test_tools_list.py` | `sandbox/`, `sandbox/tests/` | **Only the tools you list exist.** The wrapper now passes `--tools` (the bare names from your list, so `Bash(uv run pytest:*)` gives `Bash`) next to `--allowedTools`, which only auto-approves and still narrows `Bash` to your patterns. A list without `Bash` gives an agent with no shell. One addition: when the work copy has `.claude/skills/`, `Skill` stays, so the repository's skills can load. An empty or invalid list is refused instead of falling back to the default. Replaces the earlier wrapper. |
| `factory/changed_paths.py` | `factory/` | Adds `--only PATH` and `--max-lines N`: a patch may edit exactly the named files in place and nothing else, and no run adds a type stub (`*.pyi`). Replaces the earlier one. |
| `factory/merge_policy.py`, `factory/policy_facts.py`, `factory/protected_paths.py` | `factory/` | A change to the factory's own instructions (`AGENTS.md`, `CLAUDE.md`, `REVIEW.md`, `.claude/`, `factory/prompts/`, and the documents `AGENTS.md` tells every run to read: `docs/architecture.md`, `docs/decisions/`, `docs/lessons-learned.md`) always needs a code owner's approval, whatever the risk tier, and can never merge without a person. `mypy.ini` and `.mypy.ini` are policy files. Replace the earlier ones. |
| `factory/run_gates.py` | `factory/` | A fourth standing gate, `strict types`, after ruff, the architecture lint and the tests. Replaces the earlier one. |
| `factory/lint_arch.py` | `factory/` | Lets `app/feedback.py` write its own table. Replaces the earlier one. |
| `factory/permissions-allowlist.json`, `github/CODEOWNERS` | `factory/`, `.github/` | The reviewed entries for the nine new jobs, and code owners for the three instruction documents. Replace the earlier ones. |
| `pyproject.toml`, `uv.lock` | the repository root | mypy pinned in the dev group. A dependency change: read it before you merge it, and run `uv sync`. |
| `factory/tests/test_*.py`, `tests/test_feedback.py` | with the code | Tests for everything above. `test_merge_policy.py` and `test_run_gates.py` replace the earlier ones: one new fact in the fixture, and the fourth gate. |
| `lab-env.sh` | not copied: `source` it from the labs folder | **The lab's shell helpers**: the repository and login variables, `finish`, `newest_run`, `explore_run`, and the check that the Module 11 files are in place. It reads no credential. |
| `deep-dive/m12/` | `deep-dive/m12/` | Fingerprint trade-offs, the ratchet's report, what the retros decided, and what "no chaining" looked like on GitHub. |
| `recorded-run/` | | One folder per real run, and `RUNS.md`. |

After copying, rebuild the agent image (`docker build -f factory/agent.Dockerfile -t factory-agent .`) so that the gates in the sandbox have mypy.

## Run the tests

```bash
uv sync
uv run python -m pytest tests factory/tests deep-dive sandbox/tests gateway/tests -q
uv run ruff check
actionlint .github/workflows/*.yml
uv run python factory/permissions_check.py
uv run python factory/supply_chain_check.py pins
uv run python factory/supply_chain_check.py images
uv run python factory/typecheck.py check
```

## Every time-bound value is a parameter

The default is the value for real use. The lab sets the short value.

| What | Where | Real value | Lab value |
|---|---|---|---|
| Monitor threshold | `ticket_source.py monitor --threshold` | 5 errors | 3 |
| Monitor window | `--window` | 600 seconds | 120 |
| Monitor polling | `--watch --interval` | every 60 seconds | run it once by hand |
| Ratchet trigger | `ratchet.yml` `on:` | by hand only: no schedule, because one left on after the course spends a model run a day on your subscription | `gh workflow run ratchet.yml` |
| Retro throttle | repository variable `FACTORY_RETRO_EVERY` | 10 merged pull requests per retro | 1 (every merge) |
| Size of a ratchet change | `FACTORY_RATCHET_MAX_LINES` | 80 lines | the same |
| Size of a retro proposal | `FACTORY_RETRO_MAX_LINES` | 15 lines | the same |
| New feedback tickets per run | `ticket_source.py feedback --max-new` | 3 | 3 |
| Explore runs that reach the model, per 24 hours | repository variable `FACTORY_EXPLORE_PER_DAY` | 10 | the same |
| Feedback reports per client address per hour | `app/feedback.py` `PER_CLIENT_PER_HOUR` | 10 | the same |
| Feedback reports from everyone per hour | `app/feedback.py` `TOTAL_PER_HOUR` | 200 | the same |
| Size of one feedback request | `app/feedback.py` `MAX_BODY` | 8192 bytes | the same |

Set the lab value with `gh variable set FACTORY_RETRO_EVERY --body 1`, and delete it in Teardown so the real default applies.

## The monitor and the feedback button

```bash
COURSEFLOW_DB=courseflow.db uv run uvicorn app.server:app --port 8000 > courseflow.log 2>&1 &
uv run python -I factory/ticket_source.py monitor --log courseflow.log --repo OWNER/REPO --threshold 3 --window 120
uv run python -I factory/ticket_source.py feedback --app http://localhost:8000 --repo OWNER/REPO
```

What counts as a booking error is a `POST /api/workshops/{id}/bookings` that the app answered with a 5xx. A 409 (the workshop is full, or already booked) is the app saying no correctly, and it does not count. The recorded run made real errors by making the database file read-only (`chmod a-w courseflow.db`), the way a full or read-only volume does in production. Undo it with `chmod u+w courseflow.db`.

One ticket per problem:

- The fingerprint is a hash of the rule, the route template and the status class (monitor), or of the page and the feedback text in lower case without punctuation (feedback). It is written in a hidden marker on the **first line** of the ticket body and of every comment the script writes.
- On every run the script lists the **open** tickets with the source's label **that your login filed**, and reads only those markers. Anyone can paste a marker into an issue, but nobody else can file as you. Nothing is kept on disk.
- Each marker also records what it covered (the last error's time, or the feedback ids), so reading the same log or the same rows again adds nothing.
- A closed ticket does not catch a new breach: a problem that comes back after a fix gets a new ticket.

Anyone who can reach the app can write feedback, and every ticket starts an explore run, so three things are bounded:

- `ticket_source.py feedback --max-new N` (default 3) files at most N **new** tickets in one run. The rest are reported as `{"action": "deferred", "count": K}` and the next run files the next batch. A comment on a ticket that already exists does not count.
- The endpoint refuses a request body over 8 KB with `413`, and answers `429` with `Retry-After` when one client address sends more than 10 reports an hour or all clients together send more than 200. The numbers are constants in `app/feedback.py`. The limiter lives in the app's memory, so a restart clears it, and behind a proxy every client may share one address.
- The page says "Feedback may be published as a public ticket. Do not include personal details." The ticket also has e-mail addresses and long numbers removed. A name or an address written in words is not found: the notice is the control for those.

`X-User` says who is asking and is not a login. The app has no login, so anyone who can reach it can send that header and read every feedback row. Keep it on your own machine or network.

Tickets about the factory's own runs (`--rule factory-run-failed --log ~/factory/runs/ledger.jsonl`) get `source:factory` instead of `source:monitor`. Explore skips them, and no workflow starts from them: when the factory is failing, a person reads the ticket.

## Explore

A ticket opened with `source:monitor` or `source:feedback` starts `explore.yml` (`issues: opened`). You can also start it by hand: `gh workflow run explore.yml -f issue=N`. It runs only if the author of the ticket has write access, the ticket is open, it does not carry `source:factory` and it has not been explored yet. The kill switch from Module 11 applies.

The agent's tools are `Read, Glob, Grep, Write, Bash(uv run pytest:*)`. It may write a throw-away test and run it, but its copy of the code and its patch are deleted on the runner. The job's token is read-only. Only its final answer is used:

```json
{"label": "easy", "reproduced": true, "reason": "small-contained-fix", "summary": "...", "evidence": ["app/main.py:97"], "files": ["app/main.py"]}
```

**What is posted.** The comment on the ticket is built by the trusted step from fixed words, the label, a `reason` from a fixed list (nine reasons, each with fixed words), and `path:line` references that exist in the repository (a bounded set of characters, a file inside the repository, a line the file has). No sentence the agent wrote is posted: the ticket can be written by anyone, and a comment is a public place. The agent's `summary` and evidence text stay in the run's `explore-run` artifact (kept 7 days) after the outbox scan, and the comment says so. Read them as untrusted text. `@` names, closing keywords such as `Fixes #1`, links and images are neutralised in what is kept.

**What the agent reads.** The ticket body and the comments of the repository's own people (an `OWNER`, `MEMBER` or `COLLABORATOR`, or the Actions bot), fenced and marked as untrusted ticket text. Comments from every other account are counted and left out: the file says "N comments from accounts outside the repository were not included".

The repository's own people are recognised by association, or, when the workflow passes `--repo` (explore and retro do), by write access: an author GitHub reports as `CONTRIBUTOR` (members of an organisation often keep their membership private) is kept when the repository's permission for that account is `admin`, `maintain` or `write`. Any lookup error leaves the text out.

**The daily cap.** Before an explore run starts, the gate counts the explore runs of the last 24 hours whose `explore` job reached the model, from this workflow's own run history. At `FACTORY_EXPLORE_PER_DAY` (default 10) or more, the ticket gets `needs-human` and a fixed comment, and no model runs. It does not get `explored`, so you can start explore for it by hand once the count has dropped. If the run history cannot be read, the gate fails and no model runs. The count can be exceeded by the number of tickets opened in the same moment, which `--max-new` bounds.

If a run was stopped before it answered, the ticket carries `explored` and `needs-human`. To explore it again, remove `explored` and start `gh workflow run explore.yml -f issue=N`.

`explore_result.py parse` accepts exactly one of the three labels. Anything else, or no answer at all (a crash, a cancel, a scan that withheld the answer), becomes `needs-human`. A separate job with `issues: write` and no agent adds the label and `explored`, and writes one comment. Nothing here adds `factory:build`: whether to build stays a person's decision.

Known overlap: Module 6's admission workflow also runs on a new ticket. It adds `needs-human` to a ticket that does not use the ticket form, and monitor and feedback tickets never do. So a ticket can carry both `needs-human` (from admission) and `easy` (from explore). The explore comment, marked `<!-- factory-explore -->`, says which label explore chose.

## The ratchet

```bash
gh workflow run ratchet.yml
```

- `typecheck.py next` picks the first name on `factory/strict-exceptions.txt` that an unattended run may change. `app/logs.py` and `app/metrics.py` are policy files, so they are left for a person.
- **The list is in dependency order**, with a file before the files that call it. Under `--strict`, calling an untyped function is an error, so `app/bookings.py` cannot pass while `app/db.py`'s `transaction()` is untyped.
- The agent may edit only that one file (`changed_paths.py --only "$FILE" --max-lines 80`). Trusted code, not the agent, takes the name off the list and checks that the list only shrank. Then every standing gate runs on a clean export in the no-network container.
- One ratchet pull request at a time: while one is open, the next run does nothing. Only a pull request opened by this repository's own bot counts: a pull request from a fork that happens to use the branch name `factory/ratchet-...` does not.
- **A file that keeps failing is skipped.** If the ratchet failed three times on the same file within its last twenty runs without opening a pull request, the next run takes the next file on the list and writes a warning that a person should look at the first one. The skip lasts until those runs age out of the window.
- The pull request description is a template: the file, what was checked, and each gate's name and exit code. No line of a gate's output is copied into it.

The list can only shrink:

- `typecheck.py shrink-only --base OLD --head NEW` fails when a name was added.
- `typecheck.py check` exempts only names that are on **every** list it is given. The gate passes it the base's list and the candidate's, so an added name exempts nothing.
- In a strict file, `# type: ignore`, inline `# mypy:` settings and `no_type_check` are findings, not fixes. So is any `*.pyi` stub under `app/`, and `changed_paths.py` refuses a patch that adds a stub anywhere.

## The retro

```bash
gh variable set FACTORY_RETRO_EVERY --body 1     # lab value: every merge
# merge a pull request, or: gh workflow run retro.yml -f pr=N
```

- The gate (`retro_gate.py decide`) counts merged pull requests since the last retro. That is the later of two moments: the last proposal was opened, or the last run whose agent step ran. A retro that proposed nothing still read those merges.
- It never runs for a maintenance pull request, and those do not count towards the throttle. A maintenance pull request is a retro, a ratchet, a delivery bump, anything labelled `factory:no-chain`, or a branch named `factory/retro-*`, `factory/ratchet-*` or `deliver/*`. So merging the retro's own proposal starts nothing.
- While a retro proposal is open, no new one starts.
- The agent reads the merged pull requests as data and may edit only `AGENTS.md`, at most 15 lines, in place. "Change nothing" is an allowed answer, and both recorded retros gave it.
- The agent reads, for each merged pull request, the title, the files, and the description, comments and reviews of the repository's own people only, fenced as untrusted text.
- The count restarts after any earlier run whose agent step started, even if the job failed afterwards, and an error reading the run history stops the gate instead of reading as "no earlier run". A pull request from a fork on a `factory/retro-...` branch is not a proposal.
- A proposal is a draft pull request labelled `factory:retro` and `factory:no-chain`. **Its description is fixed words and the numbers of the pull requests that were read.** The agent's reasoning is in the run's `retro-run` artifact (`proposal.json`, after the outbox scan), not in the description. The diff is the proposal. **It always needs a person.** `AGENTS.md` is a policy file (high tier) and a factory instruction, so the merge policy asks a code owner to approve it whatever the risk tier says, and never lets it merge on its own.

## Why no fix run starts another

| What | Why it starts no other run |
|---|---|
| Explore's labels and comment | They are written with the job's own `GITHUB_TOKEN`, whose events start no workflow. `explore.yml` listens to `opened` only. A monitor repeat is a comment, so it does not explore the ticket again. |
| Ratchet and retro pull requests | They are opened with the job's own token. GitHub listed a `pull_request` run of `scan.yml` for each, `action_required` with **zero jobs**: it waits for your approval, and nothing ran. These workflows dispatch nothing (no `actions: write`). Both pull requests change policy files, so if you ask the reviewer for a review, the rework loop hands them to you instead of reworking them. |
| A ticket you file with a `source:*` label | It does start `implementer.yml` (`issues: labeled`), which stops at its first job because the label is not `factory:build`. A fix run still needs a person to add `factory:build`. |
| Merging a retro proposal | The retro gate skips a maintenance pull request. |
| A ticket about the factory's own runs | It carries `source:factory`. Explore skips it, and nothing else listens for it. |

`factory/tests/test_m12_workflows.py` checks every row of this table that a file can show. `recorded-run/06-no-chain/` is every run during the recording.

## Where the checks look

`checks.json` and `deep-dive.checks.json` run from your clone (`COURSEFLOW_DIR`, default: the current folder). Set `COURSEFLOW_REPO` to `OWNER/REPO`. The checks marked "needs your own runs" read your tickets and pull requests through `gh`.

## What is not proven, or not done

- **A retro proposal pull request was not opened live.** Two real retros ran: one on Actions after a merge, one on a laptop in the sandbox, on two factory pull requests with review history. Both read the work and answered "no change", each with its reasons (`recorded-run/04-retro/`). The publish job (judge the patch again, push, open the draft with the two labels) has the same shape as the ratchet's publish job, which did run live. Its checks are tested (`test_m12_maintenance.py`, `test_m12_workflows.py`).
- **The merge policy's instruction rule** (a code owner for any `AGENTS.md` change, never without a person) is tested with recorded shapes of the facts. It was not run against a live retro pull request, because there was none.
- **The feedback button was driven through its endpoint.** The recording sent the same request the page's script sends (`POST /api/feedback` with `text` and `page`). The button and its script are checked by `tests/test_feedback.py`, not by clicking in a browser.
- **The ratchet ran once**, on the smallest file. The dependency order of the rest of the list comes from the container run in `recorded-run/05-gates-in-the-container/`, not from a ratchet run on each file. A ratchet that fails on the same file run after run means the list needs reordering.
- **One explore run was cancelled by hand** (ticket #97, a reworded duplicate). Its explore job had run for five minutes, so it probably reached the model, and it is counted as an agent run. It left no answer, which is how the missing-artifact defect in the label step was found and fixed.
- **Ticket wording.** The monitor's ticket gives counts and times, not log lines. The live explore run asked for "the actual 5xx records from the request log". Adding a few redacted lines to the ticket is an open improvement.

## Limits that remain

These are known, and the page you are reading does not hide them.

- **The retro still publishes agent text: the lines it adds to `AGENTS.md`.** The branch is pushed before a person reads it, so the text is public from that moment. The checks are a filter, not a proof. `retro_gate.py diff-check` refuses a diff whose added lines hold a link, an image, an `@` name, a hexadecimal run of 20 characters or more, or a long run of letters, digits and `+ = _ -` that mixes letters and digits (what base64 and reversed tokens look like). It does not catch a short payload written as ordinary prose inside the 15 lines. Its checks are tuned to refuse, so a rule that quotes a long generated name may be refused too: a person adds it. The pull request is a draft, its description holds no agent text, the proposal's own reasoning is in the scanned artifact, and a person reads the diff before merging. The credential is readable by the retro agent's process inside the sandbox (Module 9), so what stops it from being published is these checks and the scan, not the agent's good behaviour.
- **Explore's comment still carries a few bits chosen by the agent**: the label (three values), `reproduced`, the reason (nine values) and up to six `path:line` references to files and lines that exist. That is far too little to carry a credential in one comment, and each comment costs a model run, which the daily cap bounds.
- **A repository collaborator can still write something misleading** in a ticket or a comment. The filter keeps strangers out of the prompt; it does not make a trusted person's text true. The agent's answer reaches a public place only as fixed words, and a person decides what to build.
- **The daily cap is counted from the run history**, so it can be passed by the tickets opened in the same moment (at most `--max-new` per feedback run), and a count that cannot be read stops the run instead of passing it.
- **The circuit breaker is not used by explore, ratchet or retro.** It counts failed builds of the fix workflow on one commit, which is not what these runs do. They are bounded by the kill switch (checked before any agent runs), the daily cap, the throttle, one open pull request at a time, and the skip of a file that keeps failing.
- **The ratchet pushes agent-written code (one file, at most 80 lines) to a branch before a person reads it.** The trusted checks bound what the patch may touch and how big it is, and the pull request is a draft, but the branch is public from the push.
- **The feedback limits are in the app's memory**, so a restart clears them, and behind a proxy every client may share one address. A comment on a ticket that exists already is not limited by `--max-new`.
- **Personal details written as words** (a name, a street) are not found by the e-mail and number filter. The notice under the button is the control for those.
- **Comments in `recorded-run/` that were posted before these changes show the earlier comment format** (the agent's summary and evidence lines, in full). The comment your run posts has the fixed format described above.
