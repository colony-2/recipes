# Composing one job

In the runnable [parent](../../examples/authoring/recipes/include-parent.yaml), the relative path selects the [child](../../examples/authoring/recipes/include-child.yaml) beside the including file. The caller passes the child's declared inputs and can read only its exported outputs. In a transition immediately after the include, use `outputs`. See the [paired scenario](../../examples/authoring/tests/include-parent.scenario.md).

| Need | Example | Resolution |
| --- | --- | --- |
| Shared logic in the same job | [Owner work](../../recipes/adaptive5/work.yaml) includes `./turn.yaml` | Ordinary includes are expanded with the recipe. |
| Continue at a selected revision | [Checkpoint](../../recipes/adaptive5/checkpoint.yaml) | A late-bound include checks the selected immutable commit before transferring execution. Its declared output contract constrains the continuation. |
| Delegate a local build policy | [Verify and Publish](../BUILD_HOOKS_USER_GUIDE.md) | `cell://` resolves against the active cell. An absent optional hook follows the caller's fallback. |
| Separately scheduled work | [Child operations](../ops/RUN_RECIPE.md) | A separate job has its own identity, result and lifecycle. |

See the engine's [include contract](https://github.com/colony-2/c2j/blob/main/GUIDE-Includes.md) and [hook and permission rules](https://github.com/colony-2/c2j/blob/main/GUIDE-Local-Recipe-Hooks.md). An absent or read-only hook alone does not guarantee that a floating checkout stays on the same revision.
