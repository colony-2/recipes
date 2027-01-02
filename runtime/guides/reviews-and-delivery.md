# Reviews and delivery

## Write what the person needs now

Answer the latest question directly. If a decision remains, give enough context for someone returning after several days, say what changed and recommend a next step with a reason. Use one short paragraph when possible. Leave history in the thread. Distinguish a person's instructions from a peer's suggestions and from recorded results.

A question alone can be answered without changing the proposal. A changed proposal needs current documents. During negotiation, explain the request, the pushback, alternatives and conclusion. If the owners disagree or the plan departs from a human instruction, say exactly how and what is at stake.

## Give the reader useful evidence

- Put the current plan in `plan/index.md` or research in `brainstorm/index.md` in the outbox. Include useful supporting files. Use AskMe only when requested for the displayed plan. Read `plan/qa.md` when supplied. A skipped question stays open.
- For categories the cell previews, run focused checks and show current examples under `evidence/`. Include real screenshots for visible UI changes or sample calls and responses for interfaces. Refresh them after edits. A preview can lead to verification. It cannot authorize a merge.
- Put shareable answers and final documents under `result/`. In a summary use the attachment ID, such as `[Guide](result/guide.md)`. Inside a document use relative links. Supply every referenced file. Keep private notes, secrets, machine paths and raw logs out of the review.

## Understand what was delivered

Verify checks the proposed changes after rebase and can run again on a combined queue candidate. A passing check establishes only what it tested. When the tree is unchanged, this job skips local verification and asks for completion. Report child work separately.

After human merge approval the queue owns integration. A configured Publish hook runs on the landed revision. Check the merge receipt, publication outcome and any requested live evidence separately. If the queue result is uncertain, inspect the original receiver before considering another submission. A failed publication may follow a successful merge.

Give a plain, concise result. Include what changed, how it was checked, omissions and surprises. Identify any remaining decision or action. Keep detailed counts, supporting material and test evidence in attachments.
