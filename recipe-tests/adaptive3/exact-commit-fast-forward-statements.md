# Verification at the merge queue

| Expectation | Filename | Priority | Level / dependencies |
|---|---|---|---|
| An applied submission whose commit equals the proposed tip lands without a receiver hook, including old submissions with absent or unreadable verification logs. | `merge-queue-fast-forward.test.yaml`, `integration-routing.test.yaml` | Critical | Integration / c2j, Git |
| Rebased, repaired and combined tips with a different commit run the configured hook on that exact tip. A failing check prevents that tip from landing. | `merge-queue-fast-forward.test.yaml`, `merge-queue-selection.test.yaml` | Critical | Integration / c2j, Git |
| Empty baseline diagnostics still run. A rejected source cannot justify skipping a check. | `merge-queue-caller.test.yaml`, `test_merge_queue.py` | Critical | Integration / c2j, Git and unit / Python |
| Duplicate or previously landed entries preserve the pending change's identity. A competing branch update forces assembly against the new tip. | `merge-queue-fast-forward.test.yaml` | High | Integration / c2j, Git |
| Publication uses the confirmed landed commit. A caller can retrieve its original Verify output from its producer. | `merge-queue-caller.test.yaml`, `integration-routing.test.yaml` | High | Integration / c2j, Git |
