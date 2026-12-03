# Issue #118: Sampling audit: read #117 (dependency-update, 1 in 2)
author: app/github-actions  labels: autonomy:audit  created: 2026-12-03T09:30:55Z

Sampling audit: one autonomous merge in 2 is read by a person. #117 is the 2th `dependency-update` change the factory merged on its own, so it is this one (1 in 2).

Read it as if you were asked to approve it:

- [ ] the change is what the title says, and nothing else
- [ ] the release notes of the new version: anything that changes behaviour we rely on
- [ ] the gates that ran, and what they could not see
- [ ] would you have merged it? If not, revert it: a revert inside the window demotes the class

Close this ticket with one line on what you found, even if it is nothing.

Run: https://github.com/OWNER/REPO/actions/runs/47076278183
