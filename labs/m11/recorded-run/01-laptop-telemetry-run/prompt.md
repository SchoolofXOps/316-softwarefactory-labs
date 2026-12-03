Ticket: the API document does not say which routes exist.

Read app/main.py, then add a section `## Route list` at the end of docs/api.md with one line per
route in the form `- METHOD /path`. Change nothing else. Then run `uv run pytest -q tests` once and
report the result in one sentence.
