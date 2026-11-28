## What

Add `GET /api/capacity`: a list of every workshop with its capacity.

## Acceptance criteria

- Returns 200 with a JSON list, one item per workshop, ordered by `id`. Each item is `{"id": N, "title": "...", "capacity": N}` and has no other keys.
- `GET /api/capacity?min=N` returns only the workshops whose capacity is at least `N`.
- `min` that is not a whole number returns 422.

## Tests

Add tests in `tests/` that cover each of the three criteria above, and run the whole suite before you finish.
