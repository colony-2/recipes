# Structured adaptive3 reviews

Adaptive3 emits Cortex `review/v2` forms for Preparation, explanation, Outcome,
merge, package and Backstop decisions. This presentation format is independent
of recipe YAML `schema_version: 2`.

Producers also return the complete [document details](adaptive3/DOCUMENT_DETAILS.md)
required by adaptive3. The ordinary validation cycle checks exact attachment IDs,
titles, purposes, roles, reading order and the primary document. Checked metadata
and the overview travel inside `request`, including discussion and routing
clarifications. Questions keep the current documents. The producer validates
revised documents before presenting them again.

Use `recipes/review-v2.yaml` with a `request` containing `title`, `question`,
`documents`, `directions`, `feedback`, `conversation` and optional `settings`,
`review_id` and document metadata. It returns the complete native input `form`.
The helper validates declarations before opening input and generates closed
request/response JSON schemas. Do not add native `kind`, ordinary `fields`, legacy
`feedback_required`, or a global upload permission.

The [dispatch recovery review](../recipes/adaptive3/progress-review.yaml) has three fixed directions and no uploads or settings. It declares the frozen request and response schemas directly so the native input remains available during a worker package outage. Its [native cases](../recipe-tests/adaptive3/progress-review.test.yaml) exercise the same human receipt contract.

Each direction declares `id`, `label`, `feedback_mode` (`forbidden`, `optional`,
`required`), `allow_attachments` and `continues_review`. Adaptive3 approvals allow
an optional text comment. It stays with the approval and its revision. Required
contributions need meaningful text or a permitted resolved new
upload; earlier files and settings do not satisfy that requirement. Native responses
always contain `direction`, `feedback`, `attachments` and sparse `settings`.
Preserve the complete native response and receipt, including exact human text.

Settings declare scalar schemas and explicit applicable directions. Optional reset
requires both a valid `default` and `reset_label`. False, zero, null and strings
remain distinct. Unknown, inapplicable or incorrectly typed edits fail. Adaptive3
currently uses only `return_to` for valid correction destinations. Apply it once,
then present Auto again. The generic helper supports other fixture settings without
adding model/reasoning controls or configuration propagation to adaptive3.

`recipes/review-v2/op.yaml` is a local source extension backed by the stdlib-only
`recipes/review-v2.py`. Structured operation output avoids command stdout truncation
on larger schemas. With normal Git recipe selectors, the relative operation is
resolved from the recipe source repository/ref. Inline test fixtures must provide
those source files explicitly. No new runtime service is required.

### Following a review across revisions

A plan keeps its `review_id` for the life of the job, including a return to
planning after implementation. An outcome, a package proposal and a Backstop
decision each have their own thread.

| What the reviewer sees | `review_id` | `revision` | Native `request_id` |
| --- | --- | --- | --- |
| Plan presented | A | 1 | First request |
| Answer to a question about the plan | A | 1 | Second request |
| Revised plan presented | A | 2 | Third request |
| Outcome presented | B | 1 | Fourth request |

The review heading shows the title supplied by the author. When the plan changes,
the next message tells the person what changed and what they need to decide.
The numeric `revision` is internal to the thread. Each request carries the exact
document references shown, and the approval receipt identifies that request.

Each presentation is one native request, and each human submission has its own receipt. Read them in job order. Adaptive3 leaves the review/v2 `conversation` array empty. A clarification becomes the next form’s question with the same document revision. Carry relevant uploaded notes by their stored references.

When calling `adaptive3/review.yaml` again, pass its previous `threads` output
to the next call's `threads` input. The `decision` key selects the thread. A new
package request or a separate escalation starts with an empty thread.

Choose **Revise** to ask a question or request an edit. You can write a message,
attach a commented document, or do both. The receiving agent reads the comments,
answers questions in the thread and routes requested edits to the author.
The optional **Return to** setting applies once to a requested edit. The agent
asks about conflicting destinations and sends scope changes to Direction. An
edit to a package proposal returns it for approval before tools run.

At plan review, **Review before Complete** starts work and brings the result
back for your approval. **Take to Completion** lets the job finish or merge once
independent review confirms that the result meets the approved plan. Either choice accepts
an optional comment. The author and reviewer receive your words with the approval.
For example, choose **Review before Complete** and add “Show me the empty state.”

New jobs require compatible published Cortex reader support. Existing frozen legacy
forms retain their reader behavior. Backstop no longer offers model, reasoning or
settings-reconsideration actions; launch-time settings remain available. Custom
adaptive3 includes must consume structured results and preserve correction routing.

See [native and consumer checks](../recipe-tests/adaptive3/README.md), the shared
[contract vectors](../recipe-tests/review-v2/contract-vectors.json) and
[acceptance statements](../recipe-tests/review-v2/statements.md).
