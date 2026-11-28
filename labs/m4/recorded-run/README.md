# Recorded runs for Module 4

Real output saved from one run of the Module 4 lab, for anyone who cannot run the agent. Read the folder
that matches the lab step. The saved files hide the model name, session ids and local paths.

| Lab step | Folder |
|---|---|
| Part A, the interview | `interview/` (its own README lists what the agent asked and what it missed) |
| Part B, the tests | `tests/` |
| Part B, the labels and comments | `admission/` |
| Run a, the one-line complaint | `a1-one-liner/`, `a2-one-liner/` |
| Run b, the spec | `b1-spec/`, `b2-spec/`, `b3-pointer/` |
| Run c, the spec with the reproduce script allowed | `b4-spec-reproduce-allowed/` |

## Issue numbers differ from the lab page

In `admission/`, the held last-seat ticket is issue 9 and the complaint that was rewritten is issue 10. On the
lab page they are 11 and 12. GitHub numbers issues and pull requests in one sequence for each repository, so the
number depends on what your repository already holds. Read the files by their role, not by the number: `issue-9-*`
is the ticket held for risk tier high, `issue-10-*` is the ticket that was rewritten until it passed.

## Why the label flips in `issue-10-timeline.tsv`

Issue 10 starts as the one-line complaint and is held (`needs-human`). It was then edited three times on purpose,
to show the label follow the text:

1. 09:29:03 edited into a complete ticket: `factory:ready`.
2. 09:29:40 edited again with one acceptance criterion removed, so only two were left: `needs-human`.
3. 09:30:08 edited back to three criteria: `factory:ready`.

The `question` label at the end was added and removed by hand, as the control that shows a label added by a person
starts the implementer workflow and its guard job skips it (the last line of `runs.tsv`).

## The held-complaint comment

There is one admission comment on the issue, and the workflow rewrites it on every edit, so the file
`issue-10-comment.md` holds only its last text (ready). The earlier texts are kept in GitHub's edit history of that
comment. They were read back with a read-only query and saved:

- `issue-10-comment-held-complaint.md`: the comment while the issue was still the one-line complaint.
- `issue-10-comment-held-two-criteria.md`: the comment after the edit that left two criteria.

The query, for any comment of yours (replace the owner, the repository and the issue number):

```
gh api graphql -f query='query{repository(owner:"OWNER",name:"REPO"){issue(number:10){comments(first:5){nodes{userContentEdits(first:10){nodes{createdAt diff}}}}}}}'
```

You will see the edits of each comment, newest first, with the full text of each version in `diff`.

## What these runs do not cover

- Runs `a1` and `a2` were made on a repository that did not hold the spec file. The lab does the same on purpose:
  it removes the spec on a throwaway branch before run a, because an agent that finds the spec reads it.
- Runs `b1`, `b2`, `b3` and `b4` were made with the spec committed.
- The browser form, where you submit the ticket form once and read the body GitHub builds from it, has no
  recorded file. If you are on the recorded path you can skip that step. Parts of the lab after it do not depend on it.
- Two real runs of the same ticket differ. Turns, agent time and test file names in these folders are not the
  numbers on the lab page. On the recorded path these folders are your source.

## Counts you can check

How many commands each spec run had refused, and how many of those named the reproduce script:

```
for r in b1-spec b2-spec b3-pointer; do printf '%s ' $r; jq -c '[(.permission_denials|length), ([.permission_denials[]|select(.tool_input.command|test("reproduce_last_seat"))]|length)]' $r/result.json; done
```

Run it from this folder. The first number is every refused command, the second is how many named the script.
