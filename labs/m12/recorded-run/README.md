# Module 12 recorded run

Real runs of this module's files against one repository. They cover: the monitor filing one ticket and then commenting on it, the feedback endpoint filing tickets, two explore runs on Actions, one ratchet run on Actions that opened a pull request, two retro runs (one on Actions after a merge, one on a laptop in the sandbox), retro gate decisions that reached no model, and the standing gates in the no-network container. `RUNS.md` is the one table of what ran. Use these files when a step will not run for you, or to compare with what you see.

Every value here comes from one run. Times, turns, run ids, ticket and pull request numbers will be different on your machine.

## How this recording differs from your run

- **The booking errors came from a read-only database file** (`chmod a-w courseflow.db` while the app ran). The app was started on port 8765, not 8000.
- **The feedback was sent to the endpoint the button uses**, with the same JSON the page's script sends, not by clicking in a browser.
- **The ratchet took `app/notifications.py`**, the first name on the list that it may change. Your first ratchet run takes the same file, unless you have fixed it already.
- **Neither retro proposed a change**, so no retro pull request was opened in this recording. Your retro may propose one; the README says what it must look like.
- **One explore run (#97) was cancelled by hand.** It was a reworded duplicate of #96, filed because the feedback fingerprint matches exactly after normalising. Its label step then failed, which is how a defect was found and fixed (see `RUNS.md`). Your copy of `explore.yml` has the fix.

## Redactions

The same in every file: the repository is `OWNER/REPO` and the account that ran the monitor is `LOGIN`. Local folders are `...`, and every commit in a ledger line is `COMMIT`. Ledger lines keep the turns, the tool calls and the time. The raw execution files (the whole conversation) and the telemetry files are not here: every telemetry file passed the allow-list scan on the runner, and the ledger lines hold the numbers.

## Folders

| Folder | What is in it |
|---|---|
| `01-monitor-ticket/` | The request-log lines of the booking requests. The monitor's output for three runs: filed, the same log again (quiet), and a repeat (commented). Ticket #95 with every comment on it. The explore run on it: its result, ledger line, jobs and proxy log. |
| `02-feedback-ticket/` | The four feedback rows. `ticket_source.py feedback` for three runs: filed, quiet, then a comment on #96 and a new ticket #97 for the reworded report. The tickets, the explore run on #96, and the jobs of the cancelled run on #97. |
| `03-ratchet/` | The ratchet run: its patch (one file, and one line off the list), the path check, every gate and its output, the ledger line, the jobs, pull request #98, and the `scan.yml` run that GitHub listed for it: `action_required`, zero jobs. |
| `04-retro/` | `actions-run/`: the gate's decision after #99 was merged, the agent's proposal (`changed: false`), the path check (nothing changed), the jobs (publish skipped). `laptop-run/`: the same prompt on two factory pull requests, in the sandbox on a laptop, and its reply. `gate-only-runs.txt`: four gate decisions that reached no model. |
| `05-gates-in-the-container/` | The standing gates in the no-network container on the feedback branch (all pass, `strict types` included). The strict-types gate on a tree whose list dropped `app/bookings.py` without fixing it (fails with mypy's errors). This is how the dependency order of the list was found. |
| `06-no-chain/` | Every workflow run in the repository during the recording, in order. |
