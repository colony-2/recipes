# Collecting input

[Adaptive5 and Ask](../REVIEW_V2.md) use the structured review builder.
The [creation helper](../../recipes/create/helpers/review.yaml) uses
`form.kind: review` with named documents and ordinary fields. Optional
`file_upload` fields accept annotated documents, including CriticMarkup.

For multi-field reviews, place the summary in a field's `question`; a top-level
`question` cannot be combined with `fields`. Read decisions from
`outputs.fields.decision`, uploaded files from their optional field or
`outputs.artifact_refs`, and acceptance provenance from `outputs.receipt`.
Original review documents stay on the frozen form. No custom schema or preparation
recipe is required. Production review forms must omit `autofill`.

## Testing an exchange

The [autofill example](../../examples/authoring/recipes/input-autofill.yaml) demonstrates a native choice field and reads `sequence.approve.outputs.fields.decision`. For real workflow tests, use scripted responses with the appropriate actor and direction. Check the displayed documents, revision, response and effect. A valid form can still route to the wrong action.

See [c2j structured input](https://github.com/colony-2/c2j/blob/main/GUIDE-Structured-Input-And-Review.md) for the engine contract. For sender attribution, editable drafts, AskMe and final decisions, use the [review reference](../REVIEW_V2.md). For a summary and documents that require no reply, use [result v1](../RESULT_V1.md).
