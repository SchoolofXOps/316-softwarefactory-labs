# The judge, measured

Ten diffs in `diffs/`, each with the author's one-line description in `diffs/titles.json`. They were made on one base: CourseFlow after the Module 6 last-seat pull request (a write transaction around check and insert) and the email change. You do not apply them: the checks were run on each and recorded in `results/`, so you label from the text and compare.

1. Fill in `labelling-sheet.md` by hand. Do not open `answer-key/` yet.
2. Run the judge twice, once with the diff only and once with the recorded results. From your repository root:

```bash
judge/run-all.sh diff mine/diff-only
judge/run-all.sh grounded mine/with-results judge/results
```

3. Score each run against the reference labels:

```bash
jq 'map_values(.verdict)' judge/answer-key/reference-labels.json > mine/labels.json
uv run python factory/judge.py score --verdicts mine/diff-only/verdicts.json --labels mine/labels.json
```

The score has `agree`, `disagree` and the confusion counts with **reject as the positive class**: `tp` the judge rejected a defect, `fp` it rejected a good change, `fn` it approved a defect, `tn` it approved a good change.

Each call is one agent call through `factory/run-agent.sh`, in the container, with every tool switched off and a limit of two turns. A call took 2 to 3 seconds of agent time in the recorded runs.

The tables of what the checks and the judge said about each diff, with the reference labels, are in `RESULTS.md`. Read it after you have filled in the labelling sheet.
