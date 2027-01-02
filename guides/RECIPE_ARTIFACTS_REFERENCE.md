# File handoffs in Recipes

Select only what a later task or reader needs. A producer can emit many files. In [Adaptive5](../recipes/adaptive5/turn.yaml) the requested operation determines which files can leave the turn. [Work](../recipes/adaptive5/work.yaml) selects the relevant plan, brainstorm, evidence or result. [Review](../recipes/adaptive5/review.yaml) checks the selected files and summary together.

## Outbox to inbox

The [artifact example](../examples/authoring/recipes/artifact-handoff.yaml) writes `reports/result.txt` to its outbox. A later command explicitly binds the file under a shorter name.

```yaml
- id: read_payload
  op: command_execution
  artifacts:
    result.txt: '${{ sequence.write_payload.artifacts["reports/result.txt"] }}'
  inputs:
    working_directory: "{{ context.environment.op.inbox }}"
    run: cat result.txt
```

In a state machine use `states.<name>.artifacts` for a completed producer. If a later task needs a specific inner artifact across a [container boundary](NODE_SCOPE_SPEC.md), export its reference through the container's `outputs`. For a child job, use its explicit outputs and exported artifact references. On a failed task also check the [failure diagnostics](ops/OP_COMMAND_EXECUTION.md#execution-diagnostics).

## Value artifacts

For computed JSON or text, bind a value source directly instead of starting a
command just to write a file:

```yaml
artifacts:
  context.json:
    kind: value
    format: json
    value: ${{ inputs.flow }}
inputs:
  env:
    INBOX: ${{ context.environment.op.inbox }}
  run: cat "$INBOX/context.json"
```

`json` takes the native value and adds one newline; do not `json_stringify` it.
`text` takes a string and writes its exact UTF-8 bytes. The contents are data,
including literal template syntax and shell metacharacters. Environment values
should carry small scalars and paths, not serialized documents.

For a forwarded descriptor, supply `name` explicitly and pass it through the
existing `artifact` / `artifact_map` parameters or document maps. Inline helpers
may return these descriptors. Standalone jobs persist explicit
`outputs.artifact_refs` exports. The [review helper](REVIEW_V2.md) requires
stored documents in `request.documents`. Write a file to the outbox and forward
its stored reference when presenting it in a review. Temporary inbox files
are not automatically archived for later story downloads.

This requires c2j's [value-artifact capability](https://github.com/colony-2/c2j/blob/66cbded46995627f08c562092d98098f38404b4d/pkg/artifacts/guides/VALUES.md).
Large resolved invocations use the runtime's
attachment channel; ordinary job-input, declaration, and op-output limits remain.

For example, the owner receives the outstanding decision as `c2/decision.json` and human corrections as `c2/scope.json`. A [plan interview](../recipes/adaptive5/plan.yaml) delivers the readable Q&A as `plan/qa.md`.

## Submit and bind files

Use `c2j submit --artifact NAME=PATH` for each file. With no explicit name
the file’s basename becomes its key. The job receives those keys in
`context.artifacts`. Bind an individual file or a set into an operation’s
inbox. Use a trailing slash for a set and give each binding its own destination.

```yaml
artifacts:
  request.md: ${{ context.artifacts["brief"] }}
  submitted/: ${{ context.artifacts }}
  evidence/: ${{ sequence.verify.artifacts }}
```

Inspect the exported names before forwarding a whole set. Prefer individual
bindings when a reviewer needs only selected documents. See [document selection](../recipes/adaptive5/README.md#documents-and-screenshots)
for the current build.

## Choosing what persists

The [runnable handoff](../examples/authoring/recipes/artifact-handoff.yaml) writes a file, binds it into a later inbox and reads it back. For a map bound under `./`, each artifact's `name` determines its destination. If two platforms return `evidence.tar.gz`, use distinct public keys and stage the names with `jq(refs,'with_entries(.value.name=.key)')`. Keep the producer reference intact.

Use [object checkpoints](https://github.com/colony-2/c2j/blob/main/GUIDE-Op-Object-Checkpoints.md) for opaque session state and the [managed workspace](https://github.com/colony-2/c2j/blob/main/GUIDE-Execution-Tracking.md) for repository changes. Static material distributed with a recipe can use [recipe resources](https://github.com/colony-2/c2j/blob/main/README.md#recipe-resources) where supported. These are distinct from documents created during the job. Read [task context](authoring/context.md) for path selection.
