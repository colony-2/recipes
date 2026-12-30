# Recipes field guide

Start with the [cell’s purpose](../PURPOSE.md) and the recipe you are changing.
For a running job, inspect the revision it loaded. New builds use [Adaptive5](../recipes/adaptive5/README.md).

## Work on a job

| Task | Where to start |
| --- | --- |
| Understand the owner session, workspace, permissions and dependencies | [Working in C2](WORKING_IN_C2.md) |
| Follow the build or upgrade a running job | [Activity diagram](../recipes/adaptive5/README.md#build-process) · [Upgrades](../recipes/adaptive5/README.md#upgrading-a-running-job) |
| Verify a candidate or publish a merge | [Build hooks](BUILD_HOOKS_USER_GUIDE.md) · [Local hook permissions](GUIDE-Local-Recipe-Hooks.md) · [Go release](../recipes/go-release/README.md) |
| Register and initialize cells | [Cell creation](../recipes/create/README.md) · [Empty workspaces](GUIDE-Empty-Workspaces.md) |
| Request input or return an answer | [Ask](ASK_RECIPE.md) · [Structured reviews](REVIEW_V2.md) · [Final results](RESULT_V1.md) and [schema](result-v1.schema.json) |
| Find a decision, artifact or restart point | [Job inspection](JOB_INSPECTION_PLAYBOOK.md) |

## Write and test a recipe

| Task | Reference |
| --- | --- |
| Start a change | [Authoring](RECIPE_AUTHORING_GUIDE.md) · [Improving recipes](RECIPE_IMPROVEMENT_GUIDE.md) · [Runnable examples](../docs/content/examples/_index.md) |
| Pick an operation | [Operation catalog](ops/README.md) |
| Pass data between steps | [Node scope](NODE_SCOPE_SPEC.md) · [Templates and JSON](TEMPLATE_REFERENCE_CHEATSHEET.md) · [Artifacts](RECIPE_ARTIFACTS_REFERENCE.md) · [Path matching](GUIDE-Path-Matching.md) |
| Compose workflows | [Includes](../docs/content/authoring/includes.md) · [Child groups](../docs/content/authoring/child-groups.md) · [Failure handling](../docs/content/authoring/failure-handling.md) |
| Explain automated work | [Activity descriptions and proposed thread contract](RECIPE_THREAD_PRESENTATION.md) |
| Check a change | [Native testing and suite map](NATIVE_RECIPE_TESTING.md) · [Test expectations](../RECIPE_TEST_STATEMENTS.md) |

The [authoring reference](../docs/README.md) covers general c2j syntax and runtime behavior.
Keep recipe-specific guidance with its workflow and link to it here.

## Improve recipes from observed jobs

Use the [audit skill](../.agents/skills/audit-recipe-jobs/SKILL.md) and the
[self-improvement guide](self-improvement/README.md) for a bounded investigation.
[Collect evidence](self-improvement/AUDITING.md), [select and test fixes](self-improvement/IMPROVING.md)
and check [lessons from earlier changes](self-improvement/BACKGROUND.md).
Keep individual audits, reproductions and handoffs in job artifacts. Add lasting
lessons to the relevant guide. Older reports remain in Git history.
