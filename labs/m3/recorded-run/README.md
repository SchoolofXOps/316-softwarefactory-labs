# Recorded runs

- `tests/red.txt`, `tests/green.txt`: the wrapper's test suite before the wrapper existed, and after.
- `stub-agent/ok`, `stub-agent/hang`: the same wrapper pointed at the stub agent with `FACTORY_AGENT_CMD`. The copy, the patch, the summary and the timeout (exit 124) behave exactly as they do with the real agent.

Values in these files are from one run on one machine; yours will differ in timestamps and paths.

Real agent runs, one folder each (see the table in the course evidence file for the flags used):
`a-no-limits`, `b-max-turns-3`, `b2-max-turns-3-open-tools`, `c-tight-tools`, `d-cannot-finish` (earlier ticket wording, see its `ticket.md`),
`d2-cannot-finish` (the ticket as shipped), `e-timeout-8`, `f-budget`, `stream` (`events.jsonl`, `event-types.txt`).
Each has `console.txt` (what the wrapper printed and its exit code) and `tests-after-patch.txt`. Model names, session ids and account figures are redacted.
