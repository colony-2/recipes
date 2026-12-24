# Recipe documentation map

Read the guides relevant to the current question. This index is for discovery;
it is not a requirement to load every document into each agent session.
Start with [PURPOSE.md](../PURPOSE.md), the actual recipe, and
[general improvement guidance](RECIPE_IMPROVEMENT_GUIDE.md).

## Working in C2

The [Working in C2 guide](WORKING_IN_C2.md) covers workspace permissions,
missing tools, job inspection, cross-cell requests and deployment checks.
The [Adaptive5 workflow](../recipes/adaptive5/README.md) describes the activities
and their outcomes.

### Prompt for updating a project's local guidance

> Update this repository’s Markdown so an agent starting a job here can tell what
> this cell owns, how to check a change, and what another cell can rely on afterward.
> Check the actual hooks, scripts and CI before writing.
>
> Use root PURPOSE.md for stable responsibilities, including where work passes to another
> cell. Use AGENTS.md for the focused test command, the configured verify and publish
> hooks where present, and where a job records their results. Link to existing runbooks.
> If something is unknown, say what evidence is missing.
>
> Include one real handoff example if you can: what the caller observes, what it asks
> the owner to fix, where the owner reviews and lands the change, and what the caller
> retries. Keep the edits short and specific to this project. Preserve existing ownership
> and approvals. Limit the change to documentation and check the links and commands.

## Authoring and runtime contracts

| Need | Start here | Related references |
| --- | --- | --- |
| Understand the current build | [Adaptive5](../recipes/adaptive5/README.md), [build process](../ADAPTIVE_BUILD_PROCESS.md) | [Public build inputs](../build.yaml), [cell creation](../recipes/create/README.md) |
| Evolve the default build | [Adaptive5 workflow](../recipes/adaptive5/adaptive5.yaml) | [Owner instructions](../recipes/adaptive5/turn.yaml), [behavior tests](../recipe-tests/adaptive5/statements.md) |
| Record team preferences | [Owner guidance](../recipes/adaptive5/turn.yaml) | [Remember activity](../recipes/adaptive5/adaptive5.yaml) |
| Deliver a final answer and documents | [Job result contract](RESULT_V1.md) | [JSON Schema](result-v1.schema.json), [Cortex change request](FEATURE_REQUEST_CORTEX_JOB_RESULTS.md) |
| Configure AskMe | [Plan alignment](../recipes/adaptive5/README.md#what-the-owner-sees) | [Question generation](../recipes/adaptive5/plan.yaml) |
| Author or change a recipe | [Authoring guide](RECIPE_AUTHORING_GUIDE.md), [starter guide](RECIPE_STARTER_GUIDE.md) | [CLI guide](C2J_USER_GUIDE.md), [schema v2 migration](IMPLEMENTATION_RECIPE_SCHEMA_V2.md) |
| Wire state, sequences, and values | [Node scope](NODE_SCOPE_SPEC.md), [template cheatsheet](TEMPLATE_REFERENCE_CHEATSHEET.md) | [State machines](STATE_MACHINE_GUIDE.md), [sequences](SEQUENCE_GUIDE.md), [template resolution](template_resolution.md), [CEL functions](CEL_FUNCTIONS.md) |
| Move documents and evidence | [Artifact reference](RECIPE_ARTIFACTS_REFERENCE.md), [Adaptive5 document selection](../recipes/adaptive5/README.md#documents-and-screenshots) | [Artifact set bindings](C2J_ARTIFACT_SET_BINDINGS_USER_GUIDE.md), [submission artifacts](C2J_SUBMIT_ARTIFACTS_USER_GUIDE.md), [standard agent inbox](IMPLEMENTATION_STANDARD_AGENT_INBOX.md) |
| Use paths, context, and Git state | [Task execution context](TASK_EXECUTION_CONTEXT_REFERENCE.md), [Git state](GITSTATE_REFERENCE.md) | [Op-visible paths](OP_VISIBLE_PATHS_USER_GUIDE.md), [path matching](GUIDE-Path-Matching.md), [empty workspaces](GUIDE-Empty-Workspaces.md), [named cells](IMPLEMENTATION_NAMED_CELLS.md) |
| Add or change an operation | [Operation index](ops/README.md) | [Extension operations](ops/EXTENSION_OPS_GUIDE.md); select the operation-specific guide from the index |
| Handle execution failure | [Failure-handling guide](RECIPE_FAILURE_HANDLING_USER_GUIDE.md) | [Failure patterns](RECIPE_FAILURE_HANDLING_PATTERN.md), [operational-outcomes assessment](ASSESSMENT_OPERATIONAL_OUTCOMES.md) |
| Customize a cell's build | [Build hooks](BUILD_HOOKS_USER_GUIDE.md), [hook examples](../examples/build-hooks/README.md) | [Local hooks](GUIDE-Local-Recipe-Hooks.md), [hook validation](BUILD_HOOKS_VALIDATION.md) |
| Understand sessions and skills | [Codex operation](ops/OP_CODEX_EXEC.md) | [Session migration](CODEX_OBJECT_SESSION_MIGRATION.md), [instruction/skill design rationale](PROPOSAL_AGENT_INSTRUCTIONS_AND_SKILLS.md), [shared prompt includes](IMPLEMENTATION_SHARED_PROMPTS.md) |

The operation index covers command execution, Codex, other model calls, human
input, child recipes, Git integration, GitHub Actions, and sleep. Use existing
operations or workflows before introducing a script that reimplements them.

## Validation, reviews, and coordination

| Need | Start here | Related references |
| --- | --- | --- |
| Run meaningful regression tests | [Native testing](NATIVE_RECIPE_TESTING.md) | [Adaptive5 tests](../recipe-tests/adaptive5/statements.md) |
| Understand why previous tests missed bugs | [Testing-gap audit](AUDIT_REMAINING_RECIPE_TEST_GAPS.md), [gap-closure assessment](ASSESSMENT_RECIPE_TEST_GAP_CLOSURE.md) | [Testing plan](PLAN_RECIPE_TEST_GAP_CLOSURE.md); dated conclusions need comparison with current code |
| Change adaptive reviews | [Adaptive5 review](../recipes/adaptive5/review.yaml) | [Review contract](REVIEW_V2.md) |
| Change cell creation reviews | [Creation review briefs](REVIEW_BRIEF_PRODUCTION.md) | [Creation workflow](../recipes/create/README.md) and [review helpers](../recipes/create/helpers/README.md) |
| Consult cells and hand off execution | [Cell requests](../recipes/adaptive5/README.md#requests-to-other-cells) | [Negotiation](../recipes/adaptive5/discuss.yaml) |
| Ask people about manual publication or deployment | [Question recipe](ASK_RECIPE.md) | [Review v2 contract](REVIEW_V2.md), [question acceptance statements](../recipe-tests/ask-statements.md) |
| Inspect jobs and recover evidence | [Job inspection playbook](JOB_INSPECTION_PLAYBOOK.md) | [Intermediate-result recovery](PROPOSAL_CHILD_RECOVERY_WITH_INTERMEDIATE_RESULTS.md), [parent recovery assessment](ASSESSMENT_AGENT_AUTONOMY_AND_PARENT_RECOVERY.md), [remaining runtime requirements](REQUIREMENTS_C2J_PARENT_RECOVERY.md) |
| Audit jobs to select improvements | [Audit skill](../.agents/skills/audit-recipe-jobs/SKILL.md), [backgrounder index](self-improvement/README.md) | [Audit method](self-improvement/AUDITING.md), [findings to implementation](self-improvement/IMPROVING.md), [historical decisions](self-improvement/BACKGROUND.md) |
| Investigate packages or environment requirements | [Missing tools or permissions](WORKING_IN_C2.md#missing-tools-or-permissions) | [Environment requirements brainstorm](BRAINSTORM_ADAPTIVE_ENVIRONMENT_REQUIREMENTS.md); proposed suspension/provisioning flows are not automatically implemented |

## History, proposals, and external dependencies

For retired workflows, see the [original Adaptive recipes](https://github.com/colony-2/recipes/tree/6ff2b9707f85cfcc858ce57dbf9887a00ab6cef7/recipes/adaptive),
[Adaptive2 materials and sample runs](https://github.com/colony-2/recipes/tree/6ff2b9707f85cfcc858ce57dbf9887a00ab6cef7/guides/adaptive2)
and [earlier build diagrams](https://github.com/colony-2/recipes/blob/6ff2b9707f85cfcc858ce57dbf9887a00ab6cef7/BUILD_PROCESS.md) in Git history.

`AUDIT_*` records observations from a particular cohort and date. `PLAN_*` records
intended changes; `ASSESSMENT_*`, `IMPLEMENTATION_*`, and `FIX_*` describe what was
implemented and tested at that time. Read the linked assessment and current code
before assuming a plan was delivered or an old failure remains.

`PROPOSAL_*`, `REQUIREMENTS_*`, `FEATURE_*`, `FEATURE_REQUEST_*`, and `BUG_*` include
ideas and external runtime/operation needs. Their existence does not establish
current support or ownership. Match them to the relevant c2j/c2ops version and use
the installed CLI's `--help` for exact supported flags. Some reference guides retain
older CLI aliases and earlier terminology; source, declared schemas, the runtime
guide for the selected version, and tested behavior settle discrepancies.

For historical workflow changes, see [legacy removal](ASSESSMENT_LEGACY_WORKFLOW_REMOVAL.md),
[direct state](IMPLEMENTATION_DIRECT_RECIPE_STATE.md), and
[recipe readability](IMPLEMENTATION_RECIPE_READABILITY.md). Older kernel,
Superpowers, new-ticket, and goal-coordination proposals are historical context,
not alternative defaults to restore. The current [creation workflow](../recipes/create/README.md)
keeps its review helpers alongside the rest of the recipe.

Find additional topic-specific documents without loading the whole archive:

```sh
rg --files guides examples recipe-tests recipes
rg -n 'your topic' guides recipes examples
```

When changing a documented contract, update its guide and add the relevant link
here if it cannot already be found through an indexed guide. Keep substantial
instructions in one place; other documents should point to them.
