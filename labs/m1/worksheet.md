# Module 1 worksheet: who decided, and what checked the agent

Copy this file into your `courseflow-factory` repository as `worksheet-m1.md`, then replace every
placeholder in angle brackets with your own words. One short sentence per cell is enough. The lab
check looks for leftover placeholders, so do not leave any behind.

Have these open while you write: the issue, the Actions run page, the "Show the run result" step,
the draft pull request and its diff.

## 1. Part A: what you saw on your laptop

| Question | Your answer |
|---|---|
| What did the script print for the last-seat workshop (capacity, responses, confirmed)? | <fill in> |
| Why does the default `uv run pytest` stay green while the bug exists? | <fill in> |

## 2. Part B: the path of this one change

For each station, say who or what did the work, and whether a human was involved.

"None in this lab" is a valid answer for Spec, Deploy and Feedback. The ticket doubles as the spec, and nothing deploys yet.

| Station | Who or what did it | Human involved? (yes / no) |
|---|---|---|
| Ticket | <fill in> | <fill in> |
| Spec | <fill in> | <fill in> |
| Agent run | <fill in> | <fill in> |
| Automated checks | <fill in> | <fill in> |
| Review | <fill in> | <fill in> |
| Merge | <fill in> | <fill in> |
| Deploy | <fill in> | <fill in> |
| Feedback | <fill in> | <fill in> |

## 3. The three brakes in this run

| Brake | Present in this run? | Evidence (step name, file, or "none") |
|---|---|---|
| Automated checks | <fill in> | <fill in> |
| Automated review | <fill in> | <fill in> |
| Human review | <fill in> | <fill in> |

## 4. Where a human decided something

List at least two moments where a person made a choice that the run depended on.
Think about: who wrote the ticket, who applied the label, who set the limits, who can merge.

- <fill in>
- <fill in>

## 5. Where nothing checked the agent's work

List at least two places where the run trusted the agent, or trusted a check the agent could influence.
Think about: who wrote the tests that passed, what the tests were compared against, whether
anything read the diff before a human opened it, what the known-bug test said on the new branch.

- <fill in>
- <fill in>

## 6. Your team

| Question | Your answer |
|---|---|
| Which of the five levels does your team work at today, and why? | <fill in> |
| Which one brake would you add first in your own pipeline? | <fill in> |
