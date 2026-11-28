# Module 1: Software Factory Fundamentals (lab assets)

Files in this folder:

| File | What it is |
|---|---|
| `worksheet.md` | The lab worksheet. Copy it to `worksheet-m1.md` in your repository and fill it in. |
| `evidence-grades.md` | The Deep Dive worksheet. Copy it to `evidence-grades-m1.md` and fill it in. |
| `checks.json` | Machine-readable end-state checks for the lab. |
| `deep-dive.checks.json` | End-state checks for the Deep Dive. |
| `recorded-run/` | A recorded run of Part B (run log excerpt, result JSON, pull request diff), for anyone who cannot run Part B. |

The lab itself is on the course site, under Module 1.

## Running the checks

The checks read two environment variables:

```bash
export COURSEFLOW_REPO=YOUR-GITHUB-USER/courseflow-factory   # owner/name of your repository
export COURSEFLOW_DIR=$HOME/courseflow-factory               # where you cloned it
```

Run the checks before the lab's Teardown step, because the health check needs the container up.
Each check is a shell command with an assertion on its exit code or output. The course runner
`labs/tools/run-checks.py` executes them (`uv run python labs/tools/run-checks.py labs/m1/checks.json`, with `COURSEFLOW_REPO` and `COURSEFLOW_DIR` set as the lab page shows); you can also run any `run` command by hand.
