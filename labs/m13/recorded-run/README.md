# Module 13 recorded run

Real runs of this module's files against one repository: a dependency update before the promotion, the promotion pull request approved by a code owner, the same update merged without human review, the bad update merged and sampled, its revert and the demotion that followed, and the next update left for a person. No run reached a model. `RUNS.md` is the one table of what ran; `runs.json` is what `deep-dive/m13/cost_model.py` reads.

Every value here comes from one run. Times, run ids, pull request and ticket numbers, and commit ids will be different on your machine.

## How this recording differs from your run

- **The revert pull request was labelled `factory:no-chain`**, so the retro (Module 12) did not count it. Your revert counts as one merge towards your retro.
- **The two fixes found during the run are in your copy already**: the sampling count includes the merge just made (the label list lagged a second after the label was added, and the first autonomous merge counted as merge number 0), and the audit ticket says "merge number 2", not "the 2th". The recorded ticket #118 still has the old wording.
- **The delivery workflow ran once**, for the revert (a person's merge that changed `uv.lock`), and opened a delivery pull request that was closed. The two autonomous merges started no delivery.
- **The access-log comparison** (`07-access-log/`) was run on a laptop, with the app started the way its image starts it.

## Redactions

The same in every file: the repository is `OWNER/REPO`, and the code owner who approved the promotion and merged the revert is `LOGIN`. Log extracts keep only the lines that carry a result; the full logs are on the Actions run pages.

## Folders

| Folder | What is in it |
|---|---|
| `01-before-promotion/` | The first run for `opentelemetry-api` 1.45.3: every job, the recognised change, the gates, `provenance_ok: false`, the policy's `ready_for_human_merge` (the class was at `patch`). Pull request #115 as it was opened. |
| `02-promotion/` | The `propose` run and pull request #116: the one-grant diff, the reason, the code owner's approval, the merge. |
| `03-autonomous-merge/` | `-f pr=115` after the promotion: provenance from #116, `merge_without_human_review`, the merge by the Actions bot, the marker comment. |
| `04-bad-update-and-audit/` | `uvicorn` 0.55.0: gates passed, merged without human review as #117, merge number 2 of the class, sampled: audit ticket #118. |
| `05-revert-and-demotion/` | The revert pull request #119 (merged by a person), the `autonomy.yml` run on that push, the demotion record on the grant's commit, and the comment on #117. |
| `06-next-update-not-merged/` | The same update opened again as #121: provenance still good, the demotion record read, the class at `repair`, `ready_for_human_merge`. |
| `07-access-log/` | What changed in production between uvicorn 0.54.0 and 0.55.0 for one request, and what no gate looks at. |

## Two details in the recording that the fixed code no longer produces

The recording is a faithful copy of the runs as they happened, before two defects were fixed in the assets. `04-bad-update-and-audit/issue-118.md` says "the 2th" where the ticket text now says "number 2", and `02-promotion/pr-116.md` shows `@LOGIN` where the pull request body now names the login without an at-sign. Both are the old text, not something to report again. The runs were also made before the release age check, the default-branch guard and the stricter provenance existed; with the real `FACTORY_DEP_MIN_AGE` of `7d` the two prepared releases are refused until they are a week old, so the lab sets `0d`.
