# Recorded interview (non-interactive, turn by turn)

Request given to the agent: `request.md` (the one-line complaint). Driver: `factory/interview-turn.sh`
(one `claude -p` call per turn, `--resume <session id>` for the next one). Tools allowed to the agent:
`Read,Glob,Grep,Write(specs/*.md)`. The answers were written in advance from the decisions in the
reference spec, and given in reply to what the agent asked.

- `transcript.md`: every question and every answer, in order.
- `last-seat.generated.md`: the spec the agent wrote (it chose the file name `specs/last-seat-race.md`).
- 6 `claude -p` calls: 1 start, 3 answers to questions, 1 answer that made it write the spec, 1 answer that settled the two
  open questions it listed. The agent asked 4 questions and then said it had enough.

## Against the reference spec (`../../specs/last-seat.md`)

- Same structure: all template headings, Given-When-Then plus EARS, every criterion ends in `Check:`.
- It asked about retries, scope (API, UI, schema) and the known-bug test; the author's answers show up verbatim in
  the rules and non-goals. It did not ask about capacity above one seat, so there is no three-learners-two-seats criterion.
- It did not ask about the audit log. It left audit and busy-database handling under Open questions instead of guessing,
  and a final turn settled them. That is the behaviour the prompt asks for, and it is the main thing a human adds
  by being asked.
- It added things the reference lacks and that are worth keeping: an existing database file must keep working, a busy
  database gives no new status code, a 404 and 401 row in the failure table.
- Rough edges to edit by hand: 10 business rules of which three restate behaviour that exists today
  (404, 401, seats remaining), the criteria numbering restarts under an "Additional" heading, a sentence of the template
  was copied into the spec (since removed from the template), and one criterion ("Given the starter app ...") is worded
  for the reader of the interview, not for a future reader.
- Neither spec was edited after it was written; the lab should say so and tell the learner to read the generated one before committing.
