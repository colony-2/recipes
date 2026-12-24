# Creation helpers

[Cell creation](../README.md) uses these helpers through [its review workflow](../review.yaml).
The proposal agent uses the [creation response schema](../response-schema.yaml).

| Helper | Responsibility |
| --- | --- |
| `agent-turn.yaml` | Fresh/resumed creation agents, schemas, checkpoints and artifact collection. |
| `artifact-result.yaml` | Resolve declared file references against actual artifacts. |
| `artifact-annotations.yaml` | Collect descriptions and identity-bound source associations. |
| `artifact-namespace.yaml` | Namespace attachments while preserving immutable references. |
| `repair.yaml` | Correct invalid creation responses with preserved evidence. |
| `review.yaml` | Human clarification, proposal and repair forms. |
| `review-content.yaml` | Collect evidence and construct a current deterministic brief. |
| `review-presentation.yaml` | Packaged presentation policy for this helper. |
| `review-synthesis.yaml` | Optional model synthesis with validation and deterministic fallback. |

The renderer in [`render/op.yaml`](render/op.yaml) executes the producer program
bound by `review-content.yaml`. It returns typed presentation metadata through
the extension result protocol. Briefs, full evidence and provenance remain artifacts.
A command's stdout preview is not a complete structured result and must not be
parsed as one when it can exceed the preview limit.

Model synthesis remains disabled by the production caller. This was an explicit
choice in commit `1b9846a`, pending evaluation on the original reviews. The approved
“Remove recipe-imposed timeouts” bug fix supersedes its former deadline prerequisite
and all synthesis age cutoffs. Content-quality release gates remain. The opt-in
branch has native contract coverage with scripted model responses, which does not
establish model quality. Runtime defaults, authority bounds and cancellation still apply.
See [review brief behavior and the activation criteria](REVIEW_BRIEF_PRODUCTION.md).

See [annotation handling](REVIEW_ARTIFACT_ANNOTATIONS.md) for the presentation policy.

Tests retain native artifact resolution, review forms, repair, large evidence,
annotation lineage, registration and publication boundaries. See the
[creation tests](../../../recipe-tests/create-statements.md).
