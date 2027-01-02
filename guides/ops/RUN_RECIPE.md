# Child jobs

Use a separate job for work that needs its own lifecycle or cell checkout. A discussion between two owners can still happen inside one job. Use [includes](../authoring/includes.md) to keep work together or [child groups](../authoring/child-groups.md) for aggregate execution.

## Choose an operation

| Op | Use When | Parent Failure Behavior |
| --- | --- | --- |
| `recipe.run_and_get_result` | Start one child, wait for it, and consume outputs. | Child failure fails the parent node. |
| `recipes.run` | Start one or more children and continue immediately with job IDs. | Start failures fail the parent node. Child completion is handled later. |
| `recipes.run_and_wait` | Start multiple children and wait for all terminal states, but do not need outputs. | Child failure fails the parent node. |
| `recipe.await_result` | Wait for one already-started child and consume outputs. | Child failure fails the parent node. |
| `recipe.await_result_soft` | Inspect or wait for one child and route on status as data. | Child failure is returned as structured output. |
| `recipe.get_result` | Fetch one child result that should already be available. | Missing or failed result fails the parent node. |

## Start and wait separately

[Adaptive5 cell coordination](../../recipes/adaptive5/cells.yaml) starts each agreed job, remembers the returned ID under the stable request ID and waits only for the required results. A request can be nonblocking at launch and become a prerequisite later. Reuse its recorded job ID. A new attempt after cancellation uses a new request ID. Only send a branch or revision available to the destination.

```yaml
- id: start
  op: recipes.run
  inputs:
    git_ref: main
    recipes:
    - cell_name: ${{ inputs.cell }}
      name: ${{ inputs.recipe }}
      title: ${{ inputs.title }}
      inputs:
        prompt: ${{ inputs.request }}
- id: wait
  op: recipe.await_result_soft
  inputs:
    target: {job: "${{ sequence.start.outputs.job_ids[0] }}"}
    wait: {'on': job, condition: complete}
    return_when: terminal
```

For a selector backed by Git, use the intended source revision. A private commit from a different cell is unsuitable. A child's title describes the work in lists. Pass it beside `inputs` for metadata and inside `inputs` only if the child declares that field.

## Inspect and consume

Use `return_when: current_status` to inspect an existing job before scheduling a wait. Check `terminal`, `status` and the returned `job_id`. An unknown ID can fail the lookup. An interrupted child may have a replacement. In a terminal soft wait, the parent can inspect `failure_message` or the child's own `outputs` and decide how to continue.

The enclosing operation's `sequence.wait.outputs.status` describes the job. Its `sequence.wait.outputs.outputs` holds the child's exported values when available. Check for withdrawal, delivery and publication in the relevant contract. A successful execution alone cannot establish that a downstream consumer can use the change.

The [wait scenarios](../../recipe-tests/adaptive5/wait.test.yaml) exercise external prerequisites. The [delivery suite](../../recipe-tests/adaptive5/delivery.test.yaml) exercises real parent and child jobs, their documents, merge and publication. See [c2j control flow](https://github.com/colony-2/c2j/blob/main/skills/c2j-recipes/references/control-flow.md) for engine semantics.
