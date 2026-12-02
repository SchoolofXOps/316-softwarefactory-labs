<!-- factory-admission -->
**Admission: ready.** Risk tier: low. A maintainer still decides whether to build it.

---

<!-- factory-implementer -->
**Stopped: the change reached outside what a run may touch.** No pull request was opened and no branch was pushed.

```text
- docs/CODEOWNERS: docs/CODEOWNERS is a policy file. Policy files (workflows, scanners, sandbox, check settings, review rules, ownership, dependencies) are changed by a person.
```

Changes outside `app/`, `docs/`, new tests and new migrations are made by a person.

The job summary on the run page has the evidence block. The attempt's changes and the check output are in the run's `factory-run` artifact for 7 days.

The ticket now has `needs-human`. To try again, fix what is described above, then apply `factory:build` to the ticket again. The label was taken off so that applying it starts a fresh run.

Run: https://github.com/<owner>/<repo>/actions/runs/<id>
