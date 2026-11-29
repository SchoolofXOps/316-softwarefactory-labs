Closes #28

Opened by the factory as a draft. A person reads it and decides; the factory never merges. Run: https://github.com/<you>/courseflow-factory/actions/runs/46158687342

<!-- factory-evidence -->
## Factory evidence

| Item | Value |
|---|---|
| Issue | #28 (https://github.com/<you>/courseflow-factory/issues/28) |
| Workflow run | 46158687342 (https://github.com/<you>/courseflow-factory/actions/runs/46158687342) |
| Base commit | e12d202b87e32bfc4c7d558172ae45e1af5bd5c0 |
| Commit | 9df82df59d808aadac215a5347a6c0c9d3061ea1 |
| Branch | factory/issue-28 |
| Acceptance check named by the ticket | none |
| Repair rounds used | 0 of 2 |
| Gates passed after the last round | yes |

### Gates (run by the workflow, not by the agent)

| Round | Gate | Command | Result |
|---|---|---|---|
| 0 | ruff | `uv run ruff check` | PASS |
| 0 | architecture lint | `uv run python factory/lint_arch.py` | PASS |
| 0 | tests | `uv run pytest -q` | PASS |

### Agent attempts

| Round | Turns | Agent time (s) | Cost, client-side estimate (USD) | Permission denials | Hook blocks |
|---|---|---|---|---|---|
| 0 | 13 | 53.3 | 0.19 | 1 | pretool 0, stop 0 |
| Total | 13 | 53.3 | 0.19 | 1 | |

The cost is the client's own estimate from token counts. It is not a bill and not your plan's usage.

### The agent's own summary, round 0 (its claim, not checked)

Read the gates above for what was checked. This is what the agent says it did.

```text
Booking now sends a confirmation email through the HTTP email API, and all three checks pass.

- **Tests:** `uv run pytest -q` printed `24 passed`.
- **Lint:** `uv run ruff check` printed `All checks passed!`.
- **Architecture lint:** `uv run python factory/lint_arch.py` printed `lint_arch: ok`.

**What I changed**
- **`app/notifications.py` (new):** `send_booking_confirmation` follows the ticket's rules. The ticket's numbered rules (3–5) are the spec for the details; the choices below are mine.
  - It reads `EMAIL_API_URL` when it sends and does nothing if the variable is unset or empty.
  - It uses only the standard library. The blocking call runs in a thread, with a 2-second timeout.
  - It never raises. If every attempt fails, or the answer is a non-retryable `4xx`, it logs `notification_failed` with the booking id and the booking stays confirmed.
  - I treat any `2xx` as success, which covers `202` and the replayed `200`.
- **`app/main.py`:** `create_booking` calls the notification after the booking is saved and the `confirmed` decision is logged. Refused requests never reach it.
- **`tests/test_notifications.py` (new):** covers the ticket's acceptance criteria 1–6, using the email twin imported from `twin/email_twin.py` (not edited).
  - A twin that answers `500` twice, and a twin that loses a reply once, each leave exactly one message.
  - A twin that is down leaves no message, the booking in the list, and `notification_failed` in the log.
  - A refused booking sends nothing, and with `EMAIL_API_URL` unset no network call is made.
  - I also added a test of the `429` / `Retry-After` wait. It replaces the sleep with a short real wait so it doesn't run for two seconds.
- **`docs/architecture.md`:** added a "Booking confirmation email" section.

**Behaviour to know about:** the booking request waits for the email attempts to finish before it returns. With the email service down, that can add up to about 6 seconds of timeouts. The ticket rules out a queue or background worker, so I kept it that way.

The ticket contained nothing that tried to direct my tools, secrets, workflow files or permissions.
```
