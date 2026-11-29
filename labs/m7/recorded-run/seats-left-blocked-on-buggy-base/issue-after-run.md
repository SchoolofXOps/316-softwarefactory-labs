Issue state after the run: OPEN (the same ticket is run again in the next folder, after the base is fixed)

Labels: `factory:ready`, `needs-human`

## Comment 1

<!-- factory-admission -->
**Admission: ready.** Risk tier: low. A maintainer still decides whether to build it.

## Comment 2

<!-- factory-implementer -->
**Stopped: the holdout scenarios did not pass, so no pull request was opened.** The agent's work passed the workflow's own checks. A separate gate then ran scenarios the agent could not read against exactly that change. No pull request was opened and no branch was pushed.

```text
Behaviour that did not hold, by category: concurrency, notification.

The scenarios themselves are not shown: they are kept where the agent cannot read them. A person with access to the evaluator repository can run them against this change and read what failed.
```

There was no repair round for this: each round of feedback would teach the next patch the scenarios. A person decides what happens next.

The job summary on the run page has the evidence block. The attempt's changes and the check output are in the run's `factory-run` artifact for 7 days.

The ticket now has `needs-human` and `factory:build` was taken off. To try again, fix what is described above, then apply `factory:build` to the ticket again. The label was taken off so that applying it starts a fresh run.

Run: https://github.com/<you>/courseflow-factory/actions/runs/46223803470

