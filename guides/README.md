# Maintaining Recipes

For work inside a job, start with [the owner guide](../runtime/README.md). For code changes here, start with [authoring](RECIPE_AUTHORING_GUIDE.md) and [how to improve a recipe](RECIPE_IMPROVEMENT_GUIDE.md).

## Find the workflow

| Subject | Maintained reference |
| --- | --- |
| Public build, activities and workflow upgrades | [Adaptive5](../recipes/adaptive5/README.md) |
| Registering and initializing a cell | [Creation](../recipes/create/README.md) |
| Standalone questions | [Ask](ASK_RECIPE.md) |
| Candidate checks, publication and releases | [Build hooks](BUILD_HOOKS_USER_GUIDE.md) · [Hook examples](../examples/build-hooks/README.md) · [Go release](../recipes/go-release/README.md) |
| Human exchanges and final delivery | [Review v2](REVIEW_V2.md) · [Result v1](RESULT_V1.md) · [Result schema](result-v1.schema.json) |

## Change and test a workflow

| Task | Reference |
| --- | --- |
| Choose an operation | [Operation guides](ops/README.md) · [Machine-readable catalog](ops/op-catalog.yaml) |
| Compose steps | [Includes and hooks](authoring/includes.md) · [Child groups](authoring/child-groups.md) · [Failure handling](authoring/failure-handling.md) |
| Pass values and files | [Node scope](NODE_SCOPE_SPEC.md) · [Expressions](TEMPLATE_REFERENCE_CHEATSHEET.md) · [Task paths](authoring/context.md) · [Artifacts](RECIPE_ARTIFACTS_REFERENCE.md) |
| Exercise the change | [Examples](../examples/authoring/README.md) · [Native tests](NATIVE_RECIPE_TESTING.md) · [Test statements](../RECIPE_TEST_STATEMENTS.md) |
| Investigate and improve behavior | [Job debugging](../runtime/skills/recipe-job-debugging/SKILL.md) · [Audit skill](../.agents/skills/audit-recipe-jobs/SKILL.md) · [Self-improvement](self-improvement/README.md) |

The [c2j authoring references](https://github.com/colony-2/c2j/tree/main/skills/c2j-recipes/references) describe the engine. For jobs on retired workflows, read the recipe and guidance at the recorded revision.
