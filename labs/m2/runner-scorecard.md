# Deep Dive worksheet: score two runner options for CourseFlow

Copy this file into your `courseflow-factory` repository as `runner-scorecard-m2.md`.
Replace every fill-in marker (the words in angle brackets) with a short answer. Use numbers from your
own runs for the rows that ask for them, and the vendor's own documentation page for the rest.

Option A is a CI runner: the agent runs as a step in a GitHub Actions job, as in your lab.
Option B is a microVM API: your orchestrator creates an isolated machine per run through an SDK call.

## Deciding questions

| Question | Option A: CI runner | Option B: microVM API |
|---|---|---|
| Who owns the agent loop? | <fill in> | <fill in> |
| Who owns the machine? | <fill in> | <fill in> |
| How does the orchestrator start a run? | <fill in> | <fill in> |
| Longest run CourseFlow has had, and the limit documented for this option | <fill in> | <fill in> |
| Most runs in flight at once so far, and the concurrency cap documented for this option | <fill in> | <fill in> |
| How cost is counted (per minute, per second, per seat) | <fill in> | <fill in> |
| How the machine is thrown away after the run | <fill in> | <fill in> |
| What the run can reach on the network | <fill in> | <fill in> |
| Which other slots the product also fills | <fill in> | <fill in> |

## Where the state lives

List what CourseFlow's runs leave behind and where it is kept, for either option.

- The ticket and its comments are kept in: <fill in>
- The code and the pull request are kept in: <fill in>
- The record of which runs happened is kept in: <fill in>
- What is lost when the runner is thrown away: <fill in>

## Verdict

- The option I would use for the implementer task, and the one question that decided it: <fill in>
- What would make me change my mind: <fill in>
