---
type: template
owner: orchestrator
summary: Record session evidence and one pilot entry.
---
# Close a session

Record the following under Sessions in today's note.

- Task and outcome
- Files, links, or revisions
- Checks run and their results
- Remaining gates and next owner

Add one entry under Pilot.

```text
- PILOT HH:MM [Agent] job=<job-or-none> boot_files=<n> boot_kb=<n> hit=<1|0> misses=<n> note=<short text>
```

Measure boot size from the files opened before work began. Set hit to 1 when those notes supplied the needed fact without an extra lookup. Keep the entry free of secrets and personal identifiers.
