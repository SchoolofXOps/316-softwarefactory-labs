# Module 13: every run in the recording

All on GitHub Actions, on 2026-12-03 (UTC), with no model. Lab values: `FACTORY_AUDIT_EVERY=2`, `FACTORY_DEMOTION_WINDOW=15m`.

| # | Run | Workflow, trigger | Pull request or ticket | Outcome | Minutes |
|---|---|---|---|---|---|
| 1 | 47074730039 | dependency-update, `package=opentelemetry-api version=1.45.3` | opened #115 | gates pass with the new version; provenance false; class at `patch`: `ready_for_human_merge` | 3.1 |
| 2 | 47075359000 | autonomy, `action=promote class=dependency-update tier=low level=merge` | opened #116 | one grant rewritten; a code owner approved it at its final commit and merged it at 09:23:15 | 0.3 |
| 3 | 47075568735 | dependency-update, `pr=115` | #115 | provenance from #116; `merge_without_human_review`; merged by the Actions bot at 09:25:53; not sampled | 2.4 |
| 4 | 47076278183 | dependency-update, `package=uvicorn version=0.55.0` | opened #117, opened #118 | gates pass; merged by the Actions bot at 09:30:48; merge number 2, 1 in 2: audit ticket #118 | 3.0 |
| 5 | 47076965762 | autonomy, push of the revert #119 (merged by a person at 09:31:58) | #117 | `demoted`: `merge->repair`, record posted at 09:32:12, 84 seconds after the autonomous merge | 0.2 |
| 6 | 47077086814 | dependency-update, `package=uvicorn version=0.55.0` | opened #121 | gates pass; demotion record read; class at `repair`: `ready_for_human_merge` | 2.9 |

Also on those pushes, none reaching a model: `autonomy` found no revert on every other push to `main`; `retro` skipped #116 and #119 (maintenance pull requests); `deliver` built and offered the revert commit (delivery pull request closed); the `scan` runs listed for the three pull requests the bot opened had zero jobs.
