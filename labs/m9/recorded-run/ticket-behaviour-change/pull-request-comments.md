<!-- factory-review head=7de98108152a3390217f33755fbd9844e6e51758 -->
## Automated review: pass

Commit `7de98108152a`. Risk tier from the paths: **medium**. Run: https://github.com/<owner>/<repo>/actions/runs/<id>

Findings kept 0 of 0 proposed. Dropped by the checks: none. A finding is kept only if it quotes a line that is in the diff, in the file it names, under a rule from REVIEW.md.

Reviewer's summary: The change adds a read-only 'GET /api/workshops/seats-left' route. It is declared before the '{workshop_id}' route, reuses 'WORKSHOP_SQL', and writes nothing. 'docs/api.md' is updated, and new tests cover all four acceptance criteria. I found no violations of the rules in REVIEW.md.

The reviewer is a model. Its findings are advice to a person, not a decision.

---

<!-- factory-policy head=7de98108152a3390217f33755fbd9844e6e51758 -->
## Merge policy: ready for human merge

Commit `7de98108152a`, tier **medium**. Run: https://github.com/<owner>/<repo>/actions/runs/<id>

- note: draft: mark it ready for review before anyone merges it

The policy never merges. Merging is a person's act unless a later module switches the fourth outcome on.
