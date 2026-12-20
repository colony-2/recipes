# Returning a final job result

Give the requester a readable answer when the job ends, even if there are no files. Put the outcome first. Say what happened, how it was checked and what still falls short. Use Markdown for commands and lists. A short answer can be a single sentence. Keep a research report or detailed evidence in attached documents.

Use [review](REVIEW_V2.md) while the requester can still affect the work. The final result has no input, choices or acknowledgement. A failed or cancelled job that never reaches its final activity may have only the runtime diagnostic.

## Recipe output

Expose `result` at the root of the terminal recipe output. See the [JSON Schema](result-v1.schema.json) for its shape and the [Cortex request](FEATURE_REQUEST_CORTEX_JOB_RESULTS.md) for complete examples and reader behavior.

- `type` is `result/v1`.
- `summary` is nonblank Markdown. It should make sense without opening any attachments or earlier reviews.
- `documents` is an ordered array, possibly empty. Each entry names a unique `document_id` in the same output's top-level `artifact_refs`. Optional `title` and `description` are plain text. Use the alias as the fallback title.

Keep the existing top-level `summary` identical for older readers. Keep delivery receipts and artifact bindings at their usual locations. The document list selects what to show with the answer. Other exports remain available for inspection. Exclude private material from the exports themselves. [Artifact reference](RECIPE_ARTIFACTS_REFERENCE.md)

## Using the helper

Any producer can construct the output directly. The [pure include](../recipes/adaptive4/result-v1.yaml) is also available. This example assumes an earlier `report` node returned a summary and an artifact map.

```yaml
sequence:
# ... earlier entries including report ...
- id: present
  include: ./recipes/adaptive4/result-v1.yaml
  inputs:
    summary: ${{ sequence.report.outputs.summary }}
    artifact_refs: ${{ sequence.report.outputs.artifact_refs }}
    document_ids: [review/options.md]
    document_details:
    - {document_id: review/options.md, title: Installation options}
# At the root
outputs:
  result: ${{ sequence.present.outputs.result }}
  summary: ${{ sequence.present.outputs.summary }}
  artifact_refs: ${{ sequence.present.outputs.artifact_refs }}
```

For a text answer, supply only `summary`. The helper rejects blank text, keeps the first occurrence of each selected alias and omits unresolved aliases. Check that every required deliverable exists before completion. The producer knows which files are essential.

## Adaptive4

The owner writes the recap in the instruction for [Finish](../recipes/adaptive4/activities/finish.yaml) and lists any supporting documents in reading order. A blank recap returns to the owner for correction. With no explicit selection, Finish uses the current primary report and described supporting documents under `review/`. It checks that each reference still matches the current packet before using its title. An explicitly requested patch accompanies the answer. Withdrawal preserves the source of the decision and skips automatic report selection.

This final activity needs no extra model call. An outer recipe such as [build](../build.yaml) must forward the result and artifact references together. The [native tests](../recipe-tests/adaptive4/result.test.yaml) exercise the public entrypoint.
