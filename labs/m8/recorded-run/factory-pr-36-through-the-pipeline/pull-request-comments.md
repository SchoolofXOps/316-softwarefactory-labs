<!-- factory-review head=5fc87ee4b2464c64d86abcf1a2bb39a67f18c0a9 -->
## Automated review: pass

Commit `5fc87ee4b246`. Risk tier from the paths: **medium**. Run: https://github.com/OWNER/REPO/actions/runs/<id>

Findings kept 0 of 0 proposed. Dropped by the checks: none. A finding is kept only if it quotes a line that is in the diff, in the file it names, under a rule from REVIEW.md.

Reviewer's summary: The change adds a read-only 'GET /api/workshops/seats-left' route. The route is declared before the '{workshop_id}' route, so the literal path isn't parsed as an id. It has tests for all four criteria and a line in 'docs/api.md'. I found nothing that breaks a rule in REVIEW.md.

The reviewer is a model. Its findings are advice to a person, not a decision.


---

<!-- factory-policy head=5fc87ee4b2464c64d86abcf1a2bb39a67f18c0a9 -->
## Merge policy: ready for human merge

Commit `5fc87ee4b246`, tier **medium**. Run: https://github.com/OWNER/REPO/actions/runs/<id>

- note: draft: mark it ready for review before anyone merges it

The policy never merges. Merging is a person's act unless a later module switches the fourth outcome on.

