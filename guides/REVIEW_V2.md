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

An ordinary **Respond** direction continues the review. An answer appends to
the conversation with the same review ID. A material revision starts a fresh
decision. A direction with required feedback can carry an editable `draft`.
Only the submitted text is sent. A boolean setting with `document_id` refers
to a displayed file and starts false. It applies to named message directions.
Clients keep unsent text and selected files separate by destination. Opening
a draft never contacts a cell.

## Adaptive5 plan alignment

First show the summary and `plan/index.md` with **Respond** and **Generate
AskMe questions**. Only on request does the [review helper](../recipes/adaptive5/review.yaml)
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
