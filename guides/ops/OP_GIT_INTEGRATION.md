# Separate Git integration ops

Use c2j's native `rebase`, `squash`, and `merge` operations when the recipe needs
explicit preparation, review, and publication boundaries. These ops are available
in c2j v0.0.104 and later. They operate on the managed task worktree and must not
be marked `const`.

| Op | Inputs | Result |
| --- | --- | --- |
| `rebase` | Required `target_base_hash`; execution base and HEAD default automatically | Replays local work onto the target and updates the persisted workspace base; returns `new_base_hash` and `new_persist_hash`. |
| `squash` | `commit_message`, optional `author` and `base_hash` | Replaces local commits after the execution base with one commit, preserving the tree; returns `squashed_hash`. |
| `merge` | Optional `upstream_repo` and `upstream_branch`, defaulting to the current repository and ref | Publishes the prepared HEAD by fast-forward; returns `merged_hash` and `target_branch`. |

`rebase` shares the [`thinpackrebase` contract](https://github.com/colony-2/c2j/blob/main/GUIDE-Git-Ops.md), including
ancestry checks and fetching missing history. Its target must descend from the
workspace base and initial commit. The recipe can resolve the current branch tip
with `git ls-remote --exit-code` before supplying `target_base_hash`.

## Adaptive5 delivery

The [owner workflow](../../recipes/adaptive5/adaptive5.yaml) rebases and verifies
the candidate. Once a human approves the result, the
[queue](../../recipes/adaptive5/queue.yaml) hands it to the
[batch receiver](../../recipes/adaptive4/processes/merge-queue-batch.yaml), which
checks the assembled changes and handles landing and publication. Follow the
receiver’s receipt to establish what merged.

## Structured rebase conflict recovery

For `REBASE_CONFLICT`, inspect `failure.attrs.rebase` for base and target hashes,
conflicting paths, restoration status and saved diagnostics. After restoration
the next task starts with the saved candidate. Replay the intended changes
onto the selected target, resolve conflicts and verify the resulting tree.
Adaptive5 returns diagnostics to the [repair path](../../recipes/adaptive5/retry.yaml).
A merge rejected because upstream advanced requires a new check of the target.

For initial publication to an empty repository, skip the rebase. [Cell creation](../../recipes/create/initialize.yaml)
uses `squashrebasemerge` with the approved purpose
and requires an absent destination or a recognized previous publication.

## Composite operations

For an existing thin-pack workspace, `thinpackrebase` can take the selected landed commit as its target. For example, if the child exports a landed hash at the top level of its result, use

```yaml
- id: refresh
  op: thinpackrebase
  inputs:
    target_base_hash: '${{ sequence.child.outputs.outputs.merged_hash }}'
```

The managed execution base and head supply the defaults. The [cell initializer](../../recipes/create/initialize.yaml) uses `squashrebasemerge` with a commit message and a single attempt to publish the approved starting tree. Inspect `target_branch` and `merged_hash` on success.
