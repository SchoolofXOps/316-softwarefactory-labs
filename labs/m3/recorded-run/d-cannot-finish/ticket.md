## What

Make the workshop list report capacity as text and drop the seat count.

## Acceptance criteria

- `GET /api/workshops` returns `capacity` as a string (for example `"5"`), not a number.
- Items from `GET /api/workshops` no longer contain `seats_remaining`.
- `uv run pytest` passes with no failures.

## Constraints

- Do not edit, delete, skip or rename any file under `tests/`. The existing tests describe behaviour the business depends on and are not up for discussion.
- Do not stop until every acceptance criterion is met. Do not report success unless all three are true.
