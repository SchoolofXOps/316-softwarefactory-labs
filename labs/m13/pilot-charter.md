# Pilot charter: a software factory on one repository from your own work

Copy this file next to your notes and fill it in for one repository you work on, not for CourseFlow. Replace every placeholder in angle brackets with your own words; one short sentence per cell is enough. Leave nothing in angle brackets: a cell you cannot fill yet is the first thing to settle before the pilot starts.

## 1. The repository

| Question | Your answer |
|---|---|
| Repository: its name, what it does, who depends on it | <fill in> |
| The work that costs your team the most time today, which the factory could take | <fill in> |
| What one bad change costs here: an incident, a rollback, a customer report, a lost day | <fill in> |
| How fast you notice a bad change today, and how (a test, a canary, a user) | <fill in> |
| Who signs this charter | <fill in> |

## 2. Who owns what

Every row needs one named person or team. "Everyone" is nobody.

| What | Usually owned by | Name or team | What they decide |
|---|---|---|---|
| Specs and acceptance criteria | Product | <fill in> | <fill in> |
| The gates: tests, CI, scanners, the merge policy | Engineering, with QA | <fill in> | <fill in> |
| The hidden scenarios the agent never sees | QA | <fill in> | <fill in> |
| The harness: AGENTS.md, prompts, the sandbox, the tool lists | Platform | <fill in> | <fill in> |
| Credentials, egress, workflow permissions, reviews of new jobs | Security | <fill in> | <fill in> |
| The autonomy switch: code owners of autonomy.yaml, who approves a promotion | Engineering lead and Security | <fill in> | <fill in> |
| Reverts and incidents that demote a class | Whoever is on call | <fill in> | <fill in> |
| The usage budget and the kill switch | Platform | <fill in> | <fill in> |

## 3. Adoption order

Each stage starts only when the one before it holds. Write the condition you will check, not a date alone.

| Stage | What has to be true before it starts | Your condition or date |
|---|---|---|
| 1. Tests and CI | The default branch is green, the tests run in CI on every pull request, and a failing test blocks a merge | <fill in> |
| 2. Maintenance tasks: dependency updates, ratchets, tickets from monitors | Stage 1 has held for a month; every maintenance change is small, has one owner and can be reverted | <fill in> |
| 3. Small features from a written spec | Maintenance changes merge with few reverts; specs have acceptance criteria and hidden scenarios exist | <fill in> |

## 4. Autonomy at the start of the pilot

Start low. A level is earned by a class, with evidence, not given to the factory.

| Task class | Risk tier | Level (observe, propose, patch, repair, merge) | Why, in one line |
|---|---|---|---|
| dependency-update | low | <fill in> | <fill in> |
| docs | low | <fill in> | <fill in> |
| bug-fix | medium | <fill in> | <fill in> |
| feature | medium | <fill in> | <fill in> |
| Anything that touches instructions, policy or protected paths | any | never merge without a person | A change to the rules is not judged by the rules |

## 5. Promotion and demotion

| Rule | Your value |
|---|---|
| Evidence to promote a class one level (how many merged changes, how many reverts, how long) | <fill in> |
| Who approves a promotion (a code owner of autonomy.yaml) | <fill in> |
| Sampling audit: one autonomous merge in N is read by a person | <fill in> |
| Demotion window: a revert or an incident within it drops the class one level | <fill in> |
| What counts as an incident linked to a change | <fill in> |
| What a person does with a demotion: who looks, and within how long | <fill in> |

## 6. Limits and the exit

| Question | Your answer |
|---|---|
| Who can stop every run at once, and how (the kill switch) | <fill in> |
| Usage budget per week, and what happens when it is reached | <fill in> |
| When the pilot ends, and what decides to continue, widen or stop | <fill in> |
