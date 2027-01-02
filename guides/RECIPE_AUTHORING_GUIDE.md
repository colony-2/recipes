# Authoring a recipe

Start with a concrete outcome and a [test statement](../RECIPE_TEST_STATEMENTS.md). Pick the smallest example that exercises the behavior. Use the [pinned c2j](../.c2j-version) and run from this checkout.

```sh
c2j self
c2j test run --directory examples/authoring/tests
c2j submit "Try the greeting" --advanced-recipe-file examples/authoring/recipes/hello-command.yaml --run --embed
```

The first example produces a greeting using a single command and a typed output. [Inspect the example](../examples/authoring/recipes/hello-command.yaml) and its [scenario](../examples/authoring/tests/hello-command.scenario.md). The last command runs a real local job. Use a disposable cell for operations with external effects.

## Compose the work

- Use a sequence for ordered steps. Use a state machine where outcomes choose the next action. See the [state switch](../examples/authoring/recipes/state-switch.yaml) and [scope rules](NODE_SCOPE_SPEC.md).
- Keep data transformations in [expressions](TEMPLATE_REFERENCE_CHEATSHEET.md). Use an [operation](ops/README.md) to observe an external fact or do work. Pass files as [artifacts](RECIPE_ARTIFACTS_REFERENCE.md) and use [process-visible paths](authoring/context.md).
- Use [includes](authoring/includes.md) for pieces of one job. For example, [Adaptive5](../recipes/adaptive5/adaptive5.yaml) includes [cell coordination](../recipes/adaptive5/cells.yaml), which starts separate jobs for agreed requests. Use [child groups](authoring/child-groups.md) for aggregate execution and [failure handling](authoring/failure-handling.md) for explicit recovery.
- Put a short, plain description of the activity in `desc`. A reader should recognize what is happening before opening the task. Keep progress in native state. Avoid adding a task just to announce a transition.
- Use [reviews](REVIEW_V2.md) for a decision. Keep the current message, speaker, documents, action and submitted text distinct. Use [results](RESULT_V1.md) for the final summary and deliverables.

Run the [native tests](NATIVE_RECIPE_TESTING.md) for the changed path. Include a failure or declined action and confirm the workflow does not repeat an external effect. Use [the c2j authoring reference](https://github.com/colony-2/c2j/tree/main/skills/c2j-recipes/references) for engine semantics.

## Execution timeouts

Recipes must not impose execution timeouts. This includes node, sequence and state
metadata, operation inputs, command flags, subprocess limits, watchdogs and embedded
elapsed-time eligibility, retry or rejection gates. Omit optional timeout inputs
according to the operation contract. Do not substitute zero, null or larger values.
Runtime-owned defaults may apply on omission, and authority bounds and cancellation
remain effective. Keep timestamps for provenance, ordinary retry counts and content
or size controls. Run `python3 recipe-tests/checks/recipe_timeout_policy.py .` to scan every shipped
workflow and executable example in the checkout. The native policy suite checks current source fixtures and deliberate violations.
The guard covers common spellings and clock comparisons. Review embedded code for
less direct time-based decisions too. Test-runner and CI safety limits are separate. Isolated regressions
may deliberately impose a timeout to test runtime failure handling.
