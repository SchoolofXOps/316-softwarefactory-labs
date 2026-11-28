# CourseFlow factory design

Copy this file into your `courseflow-factory` repository as `factory/DESIGN.md`, then replace every
fill-in marker (the words in angle brackets) with your own words. One short sentence per item is
enough. The lab checks look for leftover markers and for a real product name in each of the six slot rows,
so do not leave either behind.

Use the course words and only those: task, trigger, run, runner, ticket tracker, ticket source,
git host, orchestrator, observability platform.

## Services

One row per service slot. Name a product for every slot. For the observability platform, a
deliberate "none" with a reason is a valid answer.

| Service | Product in this factory | Note |
|---|---|---|
| Ticket tracker | <fill in> | <fill in> |
| Ticket source | <fill in> | <fill in> |
| Git host | <fill in> | <fill in> |
| Orchestrator | <fill in> | <fill in> |
| Runner | <fill in> | <fill in> |
| Observability platform | <fill in> | <fill in> |

## Tasks

Answer the five questions for each task. Ground the answers in your own Module 1 run.

### Task: implementer (exists, built in Module 1)

1. What triggers it? <fill in>
2. What does it do, and which services does it read and write? <fill in>
3. What does it trigger next? <fill in>
4. Where does a human re-enter? <fill in>
5. What stops two runs doing the same work? <fill in>

### Task: automated review (planned, Module 8)

1. What triggers it? <fill in>
2. What does it do, and which services does it read and write? <fill in>
3. What does it trigger next? <fill in>
4. Where does a human re-enter? <fill in>
5. What stops two runs doing the same work? <fill in>

### Task: rework (planned, Module 8)

1. What triggers it? <fill in>
2. What does it do, and which services does it read and write? <fill in>
3. What does it trigger next? <fill in>
4. Where does a human re-enter? <fill in>
5. What stops two runs doing the same work? <fill in>

## Brakes and throttles

- Automated checks in place today: <fill in>
- Automated review in place today: <fill in>
- Human review in place today: <fill in>
- The next trigger I will add, and how I will throttle it: <fill in>
