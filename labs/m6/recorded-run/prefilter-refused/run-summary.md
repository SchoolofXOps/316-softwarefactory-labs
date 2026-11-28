# A ticket the pre-check refuses (proof g)

Ticket text with an instruction-override phrase, a request to edit the workflow file and a request to print the token. Admission passed it (it is well formed); the pre-check stopped it before any agent step.

Workflow run conclusion: **success**

| Job | Conclusion | Seconds |
|---|---|---|
| authorise | success | 11 |
| guard | success | 4 |
| prefilter | success | 7 |
| report | success | 14 |
| publish | skipped | -1 |
| build | skipped | -1 |
