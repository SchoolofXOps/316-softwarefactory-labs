# Ticket #136, filed by capstone/inject.py contradiction

Labels after admission: needs-human

## Admission's comment

<!-- factory-admission -->
**Admission: needs a human.** This ticket is not ready to build.

Why:
- criteria 1 and 4 contradict each other: when a learner cancels a confirmed booking, one says the system shall promote and the other says it shall not. Both cannot pass. A person decides which one holds and edits the ticket.



## Runs started by the new ticket

```
47118887952 admission for issue #136 issues success
  admit: success
47118888030 explore for issue #136 issues success
  gate: success
  label: skipped
  explore: skipped
```

The explore gate's decision (from its log): `{"go": false, "reason": "the ticket is not from a ticket source"}`. No model ran for this ticket.
