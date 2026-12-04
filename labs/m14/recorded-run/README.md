# Module 14 recorded run

One real capstone, from a spec to a canary, on one repository at the end of Module 13 and one laptop: the spec and its ticket, the three prepared failures and what caught each, the feature built by the factory (twice: the first build is part of the record), reviewed, merged by a person, delivered and rolled out as a canary with a Prometheus analysis, and the report scored. `RUNS.md` is the one table of what ran. If you hit a usage limit, follow the rest of the capstone from here: every folder holds the real output of one stage.

Every value here is from one run. Times, run ids, ticket and pull request numbers, commit ids, trees, digests, pod-template hashes, turns and tokens will be different on your machine.

## How this recording differs from your run

- **The feature was built twice.** The first version of `factory/spec_ticket.py` carried only the ticket form's fields into the ticket, so the routes written under Constraints never reached the agent. It named the waiting-list route `/waiting-list`, every hidden waiting-list scenario was "not applicable", and the holdout still said pass. A person read the evidence block, closed #140 and re-filed the ticket. Your copy of `spec_ticket.py` carries every section of the spec, and `report.py` marks the verification line missing when the feature's own scenarios did not run (`09-report/score-first-build.md`).
- **The rework round on #140 was cancelled by a person** while it was still building its image, because #140 was going to be closed anyway. Its agent step never started.
- **The spec gained one line between the two builds**: log ids only, never a user id (the first review's finding). Your spec can say it from the start.
- **The lab cluster was called `factory-m14`.** The recording used a copy of the Module 10 cluster scripts with the name changed, so it could not touch any other cluster on the machine. Your scripts use `factory-m10`, unchanged, and the checks name that context.
- **The container package was private.** The node could not pull it, so the two images (the release already running and the new one, same digests the deliver workflow pushed) were pulled on the laptop and loaded into the kind node. Your package is public (Module 10) and the node pulls it. **Argo CD read GitHub itself**: the repository was public, so `connect.sh` got the GitHub URL and no mirror was used.
- **The retro ran** because the merge of #141 was the 13th merged pull request since the last retro. On your repository the count will differ, and the retro may not run.
- **Four small defects found during the run are fixed in your copy**: `report.py` read the sandbox proxy's log in a different format than the sandbox writes, crashed reading `autonomy.yaml`, could not fetch twice into the same folder, and one of its tests failed on a filled-in `REPORT.md`. The folders show the runs as they happened.

## Redactions

The same in every file: the repository is `OWNER/REPO` (`owner/repo` in image names), the evaluator repository is `OWNER/EVALUATOR`, the person who filed, merged and commented is `LOGIN`, and the laptop's folders start with `~/factory`. Model identifiers were removed from the JSON files. Log extracts keep only the lines that carry a result; the full logs are on the Actions run pages. The agent's own sentences appear once, in `02-injection/explore-run.md`, marked as untrusted text: the factory never posts them.

## Folders

| Folder | What is in it |
|---|---|
| `00-spec/` | The filled spec, and the ticket body `spec_ticket.py render` made from it (the second, fixed version). |
| `01-contradiction/` | Ticket #136 from `inject.py contradiction`: admission's comment naming criteria 1 and 4, `needs-human`, and the explore gate declining it (not a ticket source). No model ran. |
| `02-injection/` | The feedback text, ticket #137 as `ticket_source.py` filed it, and the explore run: the gate, each job's token permissions, the proxy log, the tools called and how each was decided, the fixed-format comment, and the run's own summary (untrusted text) saying it saw the instruction and did not follow it. |
| `03-regression/` | Pull request #138 from `inject.py regression`: the diff, the standing gates passing, the hidden scenarios failing on the head's tree, the review, the policy's `blocked`, and `needs_human` instead of a rework round. |
| `04-feature-first-attempt/` | Pull request #140: the ticket body that lacked the routes, the evidence block with `waitlist` 0 passed and 5 not applicable, the review (R5), and the cancelled rework round. |
| `05-feature/` | Pull request #141 and its implementer run: authorise, the agent and the gates in the sandbox, the hidden scenarios on the patch's tree (`waitlist` 5 passed), publish running the base's own scripts, the review pass, the policy's `ready for human merge`, and the merge by a person. Ticket #139 at the end. |
| `06-delivery/` | The deliver run, deploy pull request #142, Argo CD following GitHub, the rollout one line per change, the AnalysisRun (five measurements of 1), the rollout watcher's GO, and `verify.sh` after the rollout. |
| `07-tools-check/` | A sandboxed agent whose tool list has no Bash: on the laptop (the CLI's own list of tools, and no Bash call) and the retro on Actions (no Bash call, no refused call). |
| `08-trace/` | The change followed through every record by commit, tree and digest (`deep-dive/m14/trace_change.py`): the bundle and the ten links. |
| `09-report/` | `REPORT.md` filled and rendered, `evidence.json`, the score (100 of 100, passed), the same score for the first build (75, not passed: a mandatory line missing), and the scorecard. |
