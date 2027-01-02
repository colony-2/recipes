# Structured reviews

[Adaptive5](../recipes/adaptive5/review.yaml) and the standalone question
recipe use Cortex `review/v2` forms. This presentation format is independent
of recipe YAML `schema_version: 2`.

Use `recipes/review-v2.yaml` with a `request` containing `title`, `question`,
`documents`, `directions`, `feedback`, `conversation` and optional `settings`,
`review_id` and document metadata. It returns the complete native input `form`.
The helper validates declarations before opening input and generates closed
request/response JSON schemas. Do not add native `kind`, ordinary `fields`, legacy
`feedback_required`, or a global upload permission.

Each direction declares `id`, `label`, `feedback_mode` (`forbidden`, `optional`,
`required`), `allow_attachments` and `continues_review`. Required
contributions need meaningful text or a permitted resolved new
upload; earlier files and settings do not satisfy that requirement. Native responses
always contain `direction`, `feedback`, `attachments` and sparse `settings`.
Preserve the complete native response and receipt, including exact human text.

Settings declare scalar schemas and explicit applicable directions. Optional reset
requires both a valid `default` and `reset_label`. False, zero, null and strings
remain distinct. Unknown, inapplicable or incorrectly typed edits fail.

`recipes/review-v2/op.yaml` is a local source extension backed by the stdlib-only
`recipes/review-v2.py`. Structured operation output avoids command stdout truncation
on larger schemas. With normal Git recipe selectors, the relative operation is
resolved from the recipe source repository/ref. Inline test fixtures must provide
those source files explicitly. No new runtime service is required.

## Written replies and cell discussions

An ordinary **Respond** direction continues the review. The answer becomes
the current `question`. Keep the exchange in history with the same review ID
and increment the revision. When the final agent message equals the question,
display it once. The proposal and delivery summary have independent lifetimes. A material revision starts a fresh
decision. A direction with required feedback can carry an editable `draft`.
Only the submitted text is sent. Keep edits separate by direction ID, even
when two actions address the same cell. An intentionally emptied draft stays
empty. Opening an editor never contacts a cell.

Adaptive5 uses editable drafts for **Proceed to implementation**, **Start
work** and **Start root creation review**. Discussions
open blank. Each draft is a suggestion. A missing or empty required reply
cannot silently select the suggestion. Actions that only direct the framework
can forbid feedback.

Cell negotiations open a review after agreement or at the round limit.
The target's summary is the question and the agreed plan is the primary
document. Internal negotiation turns stay in the job story. An unresolved
disagreement permits discussion without launch. A clarification identifies
the responding owner as `sender_cell`. Both roles can belong to root, so use
direction IDs to distinguish them.

In an Adaptive5 cell discussion, `request.sender_cell` identifies the cell
presenting the summary. Each message direction declares
`recipient_cell` and `document_ids`. Show those documents as included with
the message. The recipe sends the current discussion files automatically.
Older forms may offer individual file settings with `document_id`.

History records `sender_cell` on agent turns and `recipient_cell` on human
turns. The authenticated submitter stays in `receipt.actor`. Routing comes
from the displayed direction. The response cannot override it. Historical
attachments keep their producer keys and use per-turn names so a revision
can reuse the original path.

The **Update workflow** direction changes the running recipe while keeping
the substantive decision open. It has no message recipient and forbids
feedback. See [upgrade behavior](../recipes/adaptive5/README.md#upgrading-a-running-job).

## Adaptive5 plan alignment

Show the summary and `plan/index.md` with **Respond**, **Proceed to
implementation**, **Generate AskMe questions** and **Update workflow**. Proceed takes the current
plan straight to the owner for implementation and testing. Merge remains a
separate decision. Only on request does the [review helper](../recipes/adaptive5/review.yaml)
map AskMe options and dependencies to form settings on the same documents.
Cortex recognizes the interview by a single `send` direction (labelled **Submit**)
with optional feedback and no uploads or continuation. Each question pairs
`qN` with `otherN`, both applying to `send`. Keep `question_dependencies` for
every question, including empty lists for unconditional questions. This lets
Cortex show the questions first and keep the plan available as supporting material.
The native receipt identifies the submission. The [plan workflow](../recipes/adaptive5/plan.yaml)
passes the active answers and comment to the owner. Empty or failed generation
returns to the plan.

See the [contract vectors](../recipe-tests/review-v2/contract-vectors.json)
and the [native form cases](../recipe-tests/review-v2/native.test.yaml).
