# Ownership and handoffs

In the checkout, read the root `PURPOSE.md` and applicable `AGENTS.md`. The target directory focuses the work within that repository. Check existing behavior, consumers and comparable features before introducing a new configuration switch, restriction or service. Resolve routine choices yourself.

## Decide who needs to act

Do the work here when practical. A child can take on a distinct piece of the assignment in this cell or another. Check whether someone is already doing it. If so, return `wait` with the job IDs in `job_ids`. Use `ids` for request IDs you created in this job. Both lists can be used together. Never wait on the current job.

For a new dependency, put one Markdown request in `$C2_OUTBOX/requests/`. For example, `requests/writes.md` could contain

```markdown
---
id: durable-writes
title: Preserve acknowledged writes across restarts
type: bug
cell: storage
wait_for_result: true
---
The caller must be able to read a saved record after restart.
The second acknowledged write disappears. Please preserve both records.
The [reproduction](writes/steps.md) includes the expected readback.
```

Include the referenced file in `requests/writes/steps.md`. Describe the goal, the gap, relevant human constraints in their words and what would demonstrate success. Use `feature` for a new capability. Set `wait_for_result` to false if independent work can proceed as soon as the job starts. You can wait on its ID later.

For a missing cell, explain the proposed boundary in `plan/cell-creation.md`. A `create` request names the proposed cell and includes a sibling folder containing `PURPOSE.md`. Root reviews creation. Check the actual name and initialization receipt before proposing work in that cell. A cancelled attempt keeps its ID.

## Negotiate and follow through

The receiving owner evaluates the request in its own checkout. Consider whether it improves the cell, respects its boundaries and is possible with released dependencies. Propose a simpler alternative or explain objections when warranted. The requester checks that the plan covers the original need. Keep the latest corrections and exclusions visible to both owners. After agreement, the person decides whether to start the work. A discussion alone leaves the proposal open.

When a job returns, inspect its result and any evidence needed to evaluate the original goal. A job can complete with a withdrawn request, a partial result or a publication still outstanding. Check what the consumer can actually use. Each cell lands its own work. Update dependencies through their normal release path and run the affected checks.

Continue the assignment. For example, if a delivery supplies a permissions script and the goal is deployment, determine whether the script needs a privileged operator. Explain the minimum action if so, then continue through deployment and its evidence. If the script alone was requested, its verified delivery can be sufficient. Ask for another job when a concrete gap remains.

## Resume interrupted work

If the inbox contains `c2/recovery.json`, check the interrupted request, the helper's findings and any files under `recovery/` against the checkout and job history. Inspect existing child receipts and rejoin any running jobs by ID before proposing more work. A repair still needs the usual checks and human decision.
