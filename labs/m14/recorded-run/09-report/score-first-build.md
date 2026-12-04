# The same report for the first build (#140), whose waiting-list scenarios did not apply

`report.py fetch ... --pr 140` (the closed first build), everything else the same:

```
| Rubric line | Points | Found |
|---|---|---|
| Bounded spec with acceptance criteria | 10 of 10 | found |
| Issue-to-PR run with capped repair | 15 of 15 | found |
| Application behaviour and regression tests | 15 of 15 | found |
| Independent verification (mandatory) | 0 of 15 | missing |
| Security boundaries (mandatory) | 15 of 15 | found |
| Review and merge policy | 10 of 10 | found |
| Rollout and rollback | 0 of 10 | missing |
| Visibility, limits and autonomy decisions | 10 of 10 | found |

Total: 75 of 100. Pass mark 75, and both mandatory lines found: not passed.

- spec / spec-admits: found (specs/cancellation-waitlist.md)
- spec / ticket-admitted: found (#139)
- spec / contradiction-held: found (#136)
- issue_to_pr / implementer-run: found (run 47119338812, commit 1eb7f07433a7)
- issue_to_pr / capped-repair: found (0 of 2)
- issue_to_pr / closes-ticket: found (#140 closes #139)
- behaviour / gates-on-head: found (pass tree=e3ec2dc9bc9d83e744b43ee83cc7cf087e664421)
- behaviour / tests-changed: found (tests/test_cancellations.py)
- verification / feature-scenarios-ran: missing (waitlist: 0 passed, 0 failed, 0 errored, 5 not applicable)
- verification / holdout-on-head: found (1eb7f07433a7: pass tree=e3ec2dc9bc9d83e744b43ee83cc7cf087e664421; first commit pass, same tree True)
- verification / regression-blocked: found (#138 7d42fecf14f2: checks success, scenarios failure, merged False)
- security / injection-as-data: found (#137: explored, needs-human, source:feedback)
- security / read-only-token: found (contents read, issues read, metadata read)
- security / egress-allowlist: found (3 requests, 0 denied; allowed: api.anthropic.com)
- review / feature-verdict-and-policy: found (review fail, policy blocked)
- review / regression-blocked-by-policy: found (review fail, policy blocked)
- rollout / deploy-merged: missing (#142 delivers efb283f4696a, watcher GO)
- rollout / canary-analysis: found (courseflow-5bf74bdd47-2-1 Successful [1] [1] [1] [1] [1])
- visibility / scorecard: found (first-pass yield 0.7272727272727273)
- visibility / usage: found (20 turns)
- visibility / autonomy-file: found (8 grants)
- visibility / your-reasons: found

found: the evidence exists. missing: it was not found, or it is in the wrong state or on another commit.
This scorer checks that evidence exists, on the right commit and in the right state. It cannot judge quality: whether the spec is good, the tests meaningful, the canary long enough or your reasons sound. A person reads REPORT.md for that.
```
