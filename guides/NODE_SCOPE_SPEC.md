# Node scope in the shared recipes

Use this guide to decide where to resolve a value. The [c2j control flow reference](https://github.com/colony-2/c2j/blob/main/skills/c2j-recipes/references/control-flow.md) defines the engine behavior. See [expressions](TEMPLATE_REFERENCE_CHEATSHEET.md) for value syntax.

| Where you are | Available values | Example |
| --- | --- | --- |
| Sequence step | Container inputs, earlier steps and their artifacts | `sequence.child.outputs.message` |
| State input mapping | Machine inputs, completed states and incoming transition payload | `states.next.outputs.pending[0]` |
| Transition | Current state's exported `outputs`, enclosing machine inputs and previously completed states | `outputs.response.outcome=='wait'` |
| Container output mapping | Values exported by that container's children | `states.done.outputs.summary` |

## Sequence

In the [include example](../examples/authoring/recipes/include-parent.yaml), the included file receives `subject` explicitly. The enclosing sequence can read `sequence.child.outputs.message` because the [child](../examples/authoring/recipes/include-child.yaml) exports `message`. A nested operation inside the child is private to it.

## State machine

Use `initial` for a starting state or a list of conditional entry transitions. The [switch example](../examples/authoring/recipes/state-switch.yaml) chooses a destination from the current operation's `outputs.stdout`. A state may execute more than once. In a transition, reading the same state by name can select an earlier visit.

For optional history use `state_output('owner','plan',inputs.resume.?plan.orValue({}))`. It reads the last completed owner output or the saved checkpoint when the new revision has not run that state yet. See [Adaptive5](../recipes/adaptive5/adaptive5.yaml).

## Nested containers

A state implemented by a sequence has its own scope. Resolve references to its enclosing machine in the state's `inputs` mapping. Pass any needed incoming payload values through that mapping too. Export values needed by a transition from the state's `outputs`. A transition cannot assume the state's incoming `transition.payload` is still available.

In [the negotiation](../recipes/adaptive5/discuss.yaml), `exchange` reads the current proposal and sessions into local inputs. The target and requester steps read those inputs. The state exports its outcome and both sessions. The transition then uses `outputs.outcome` to choose the next activity. In [cell coordination](../recipes/adaptive5/cells.yaml), the enclosing workflow reads the discussion's exported plan and decision to build the child request.

Pass artifact references through the same boundaries. Bind only the selected references into the consuming operation. See [file handoff](RECIPE_ARTIFACTS_REFERENCE.md).
