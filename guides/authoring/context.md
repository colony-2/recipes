# Task context and paths

In the [owner turn](../../recipes/adaptive5/turn.yaml), `context.workspace.cell` identifies the active checkout. The enclosing job can belong to another cell during negotiation. `context.workflow.job_id` still identifies the enclosing job. Pass these values explicitly when an operation needs them.

| An operation needs | Use |
| --- | --- |
| Managed checkout | `context.environment.op.worktree_path` |
| Selected input files | `context.environment.op.inbox` and explicit artifact bindings |
| Output files | `context.environment.op.outbox` |
| The execution base or persisted head | `context.git.execution.base_hash` or `context.git.execution.head_hash` |
| A path used by the worker host itself | The corresponding `context.environment.host` field |

A sandboxed process may see different paths from the host. Resolve paths on each invocation. For example the [greeting](../../examples/authoring/recipes/hello-command.yaml) passes structured inputs as environment values and the [handoff](../../examples/authoring/recipes/artifact-handoff.yaml) uses the current output and input paths.

On resource-capable c2j versions, use the [resource paths supplied by the engine](https://github.com/colony-2/c2j/blob/main/README.md#recipe-resources) for files staged from a recipe source. Check deployed worker support before relying on them. Current shared recipes use published reference links. See [workspaces](https://github.com/colony-2/c2j/blob/main/GUIDE-Node-Workspaces.md) and [path matching](https://github.com/colony-2/c2j/blob/main/GUIDE-Path-Matching.md).
