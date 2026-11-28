# Module 2: Factory Design (lab assets)

Files in this folder:

| File | What it is |
|---|---|
| `DESIGN.template.md` | The design file template. Copy it to `factory/DESIGN.md` in your repository and fill it in. |
| `tickets/m2-workshop-count.md` | The ticket for Part C: one small endpoint, `GET /api/workshops/count`. |
| `demo-implementer.yml` | The finished workflow after Part C: the concurrency group and the guard job. Compare it with your own file. |
| `runner-scorecard.md` | The Deep Dive worksheet. Copy it to `runner-scorecard-m2.md` and fill it in. |
| `checks.json` | Machine-readable end-state checks for the lab. |
| `deep-dive.checks.json` | End-state checks for the Deep Dive. |
| `recorded-run/` | A recorded run of Part C (the collision and the guarded proof), for anyone who cannot run it. Added after live validation. |

The lab itself is on the course site, under Module 2.

## Running the checks

The checks read two environment variables:

```bash
export COURSEFLOW_REPO=YOUR-GITHUB-USER/courseflow-factory   # owner/name of your repository
export COURSEFLOW_DIR=$HOME/factory/courseflow-factory       # where you cloned it
```

Each check is a shell command with an assertion on its exit code or output. The course runner
`run-checks.mjs` executes them; you can also run any `run` command by hand. The checks assume Part C is
finished and no run is still in flight.
