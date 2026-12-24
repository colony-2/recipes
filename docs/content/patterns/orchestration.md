---
title: "Primary Orchestration"
weight: 71
---

A primary job records progress and coordinates delivery. In Adaptive5, the
owner returns the result of a discrete activity and the workflow follows the
corresponding transition. A simple request can go straight to implementation.
A larger request can go through planning and alignment first.

Keep related activities in the same job when they share a workspace or
session. Start a child when work needs independent ownership, delivery or
recovery. Link a blocking request to the actual child result. For example,
an API provider owns its merge and the consumer checks the published version.

The fragments below illustrate reusable patterns. Names such as
`ticket-spec-review` stand for recipes provided by the consuming project.

Use `include` for same-job reusable phases:

```yaml
- id: design
  include: ./ticket-design.yaml
  inputs:
    prompt: "{{ inputs.prompt }}"
```

Use `child_group` for durable parallel reviews:

```yaml
- id: reviews
  child_group:
    mode: run_and_get_result
    children:
      - key: spec
        recipe: ticket-spec-review
        required: true
      - key: quality
        recipe: ticket-quality-review
        required: true
    aggregate:
      shape: review_pack
```

Use `rule_gate` to convert policy into routeable data instead of failing early:

```yaml
- id: gate
  op: nix:github:colony-2/c2ops/published#rule_gate
  inputs:
    rules:
      - id: review_passed
        type: assert
        value: '${{ sequence.reviews.outputs.ok }}'
        message: Required reviews must pass.
```
