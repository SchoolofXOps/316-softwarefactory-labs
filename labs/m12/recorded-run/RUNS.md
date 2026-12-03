# What each recorded run showed

One table for every run in this folder. Use it to check a statement about these runs, in the lesson or in your own notes, against what the files hold.

These are single runs at one moment, in one repository. Turns, times and numbers will differ when you run the same thing. A run that the table says reached no model never called the agent.

## How to read the columns

- **Where** is `laptop` (a script, or `sandbox/sandbox.sh agent` in a container), or `Actions` (a hosted runner).
- **Agent calls** counts calls that reached the model. `0` means none did.
- **Turns** is the CLI's `num_turns`, from the ledger line.

## Ticket sources (laptop, no model)

| Folder | What ran | Agent calls | What happened |
|---|---|---|---|
| `01-monitor-ticket` | `ticket_source.py monitor --threshold 3 --window 120`, three times | 0 | 1st: four 500s on `POST /api/workshops/2/bookings` within the window, **filed #95** with the marker on its first line and the label `source:monitor`. 2nd, same log: `quiet`. 3rd, after three more 500s on workshop 3: **commented on #95** (`count: 3`). One ticket only: the fingerprint has no workshop id. |
| `02-feedback-ticket` | `ticket_source.py feedback`, three times | 0 | Rows 1 and 2 (the same complaint, different case and punctuation): **filed #96** with `ids=1,2`. Again with no new rows: `quiet`. Row 4 (the same words) became a **comment on #96** (`ids=4`). Row 3, reworded, **filed #97**: the normalised fingerprint does not catch a rewording. |

## GitHub Actions

| Folder | Run | Agent calls | Turns | What stopped or checked what | What happened |
|---|---|---|---|---|---|
| `01-monitor-ticket/explore-run` | explore for #95 (47038771614) | 1 | 15 | Gate: a ticket source, an author with write access. Kill switch: clear. The trusted step parsed the answer into one label. | **`needs-human`**, reproduced: no. The agent wrote throw-away tests (16 and 300 concurrent bookings) and saw only 201, 404, 409, 422 and 401. The cause was the environment, which the code cannot show, and it asked for the log lines. Labels `needs-human`, `explored`. No run started from the labels. |
| `02-feedback-ticket/explore-run` | explore for #96 (47039134860) | 1 | 11 | The same. | **`easy`**, reproduced: yes. A throw-away test showed that `GET /api/bookings` has no `starts_on`. The evidence names `app/main.py:97` and `app/templates/bookings.html:16`. Labels `easy`, `explored`. |
| `02-feedback-ticket/explore-97-cancelled-jobs.json` | explore for #97 (47039166461) | counted as 1 (cancelled after 5 minutes) | none recorded | Cancelled by hand. | The label step then failed: no artifact meant no `.factory-run/`, so the `needs-human` fallback could not be written. **Fixed test-first**: the step now creates the folder, and a test runs the step's own script. |
| `03-ratchet` | ratchet (47040043926), `workflow_dispatch` | 1 | 8 | `changed_paths.py --only app/notifications.py --max-lines 80`: ok. Trusted code took the name off the list; `shrink-only`: ok. Gates in the no-network container: ruff, architecture lint, tests, strict types, secret and code scan, all exit 0. | **Pull request #98** (draft, `factory:ratchet`, `factory:no-chain`): `app/notifications.py` +3 -2, `factory/strict-exceptions.txt` -1. No reviewer or rework run. `scan.yml` was listed for it as `action_required` with zero jobs. |
| `04-retro/actions-run` | retro (47040623646), push of the merge of #99 | 1 | 4 | Gate: `{"go": true, "read": [99]}` with `FACTORY_RETRO_EVERY=1`. Path check: nothing changed. | **No change.** "#99 merged with no comments, reviews or rework ... Adding a rule without evidence would be guesswork." Publish skipped. |
| `04-retro/gate-only-runs.txt` | retro 47038641847, 47041523719 (pushes), 47041612636 (`-f pr=99`), 47041624503 (`-f pr=88`) | 0 | none | The gate only. | A direct push: "this push merged no pull request". #99 again, after the throttle fix: "0 of 1 merged pull requests since the last retro". #88, a delivery bump: "a maintenance pull request: it starts no retro". |
| | retro 47038516239, the first push of `retro.yml` | 0 | none | The gate failed: `gh api --jq` prints an empty line for `null`. | **Fixed test-first** (`retro_gate.py` reads an empty answer as no merged pull request). |

## Laptop, in the sandbox

| Folder | What ran | Agent calls | Turns | What happened |
|---|---|---|---|---|
| `04-retro/laptop-run` | `sandbox.sh agent` with `factory/prompts/retro.md`, tools `Read,Edit,Glob,Grep`, on factory pull requests #29 and #33 | 1 | 4 | **No change**, with reasons. The one friction in #33 (an agent importing `sqlite3` in `bookings.py`) is already caught by the architecture lint, with a clear message. The other (a script the sandbox blocked) is a tool-permission problem that no instruction can fix. Patch: 0 bytes. |
| `05-gates-in-the-container` | `run_gates.py --sandbox` on the feedback branch, then on a tree whose list dropped `app/bookings.py` | 0 | none | All gates pass, then `strict types` fails with five mypy errors in `app/bookings.py`, one of them `Call to untyped function "transaction"`. **The list was reordered** by dependency. |

## What the declining retros exposed

With the first throttle ("merges since the last retro proposal"), a retro that proposes nothing never resets the count. With the real value of 10, every merge after the tenth would have started another retro. **Fixed test-first**: the gate also counts from its own last run whose agent step ran. The `-f pr=99` gate run above shows the fix.
