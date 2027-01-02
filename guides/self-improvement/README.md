# Improving recipes from observed jobs

Use the existing [build entrypoint](../../build.yaml) and repository skill
[audit-recipe-jobs](../../.agents/skills/audit-recipe-jobs/SKILL.md). The skill
supplies the specialized investigation method; adaptive build keeps responsibility
for phase transitions, workspaces, verification, review, and publication.
There is no separate improvement recipe or document-selection classifier.

## Choose the guidance for the task

| Work | Guidance |
| --- | --- |
| Any recipe bug fix, enhancement, or clarification | [General improvement guide](../RECIPE_IMPROVEMENT_GUIDE.md) and the [documentation map](../README.md). |
| Explaining a single job | [Recipe debugging](../../runtime/skills/recipe-job-debugging/SKILL.md) and [c2j inspection](https://github.com/colony-2/c2j/blob/main/skills/runtime/c2j-operations/references/inspection-and-recovery.md). |
| Investigating a cohort of jobs or recurring behavior | [Audit skill](../../.agents/skills/audit-recipe-jobs/SKILL.md) and [audit method](AUDITING.md). |
| Turning observed gaps into selected changes | [Findings to implementation](IMPROVING.md). |
| Understanding why earlier choices were made | [Historical background](BACKGROUND.md), then the relevant linked audit and assessment. |

General recipe work does not require an audit. Read detailed procedures or historical
reports when they help answer the current question. The documentation map points to
existing authoring, scope, artifacts, operations, hooks, testing, review, coordination,
and recovery guides rather than duplicating their contracts here.

## Discovery and phases

The skill lives in `.agents/skills/audit-recipe-jobs`. The c2ops Codex adapter
includes the managed worktree's `.agents/skills` in its skill sources; no remote
skill installation, extra operation, or worker configuration change is needed.
Normal automatic skill selection remains enabled. [AGENTS.md](../../AGENTS.md)
provides an explicit pointer, and requests may name `$audit-recipe-jobs` directly.
See [Codex skill sources](../ops/OP_CODEX_EXEC.md#skill-source-resolution).

The adapter can install a copy outside the checkout. The skill therefore identifies
its documentation paths as repository-relative: read them from the managed worktree,
not relative to the installed copy. It is a repository skill that uses this cell's
guides, not a standalone portable bundle for unrelated projects.

For a planned improvement, use the planning turn to establish
the cohort, evidence and intended checks. The same Adaptive5 owner continues
with the agreed plan and answers. Preserve evidence in the plan documents so
a reviewer can follow the reasoning. If the request is only for an audit,
deliver the findings without modifying the observed jobs. A no-change
conclusion is valid. Compare later jobs in a separately requested cycle.

## Submit an ordinary build

The target JobDB, selection window, cells, visibility, constraints, and requested
outcome belong in the normal request. For example, write `audit-request.md` outside
the repository:

```markdown
Use $audit-recipe-jobs to audit job behavior and implement justified recipe improvements.

JobDB: https://jobdb.example.org/c2
Scope: jobs created in the 24 hours before this audit starts, across visible cells.
Include completed, failed, cancelled, active, and waiting jobs. Follow relevant
ancestors and children outside that window as supporting context.

Focus on avoidable human questions, failed child recovery, and missing evidence.
Implement recipe-owned changes with meaningful regression tests. Record c2j/c2ops
needs for their owners. Prefer existing mechanisms when sufficient; justify a
larger redesign with evidence. Do not operate on the audited jobs.

Publish the audit, selected improvement plan, and implementation-versus-plan results.
```

Replace the example JobDB address with the intended instance in both the request and command.

```sh
c2j submit --cell recipes --jobdb https://jobdb.example.org/c2 \
  --title 'Improve recipes from recent jobs' --prompt-file audit-request.md
```

Use `--artifact NAME=PATH` to attach a previous audit, authorized inventory, or
constraints document when useful. See [artifact submission](../RECIPE_ARTIFACTS_REFERENCE.md#submit-and-bind-files).
Label previous reports with the observation window so they remain
distinguishable from current evidence.

The request's JobDB text does not redirect task credentials. Submit on the instance
being inspected and confirm the actual connection with `c2j self`. The skill and
guides must be present in the worker's recipes checkout; normal remote use requires
the repository changes to be published, or a supported workspace snapshot for an
unpublished candidate. Keep credentials out of prompts and documents.

## Deliverables and verification

For one job, show the decision sequence and supporting evidence. For a cohort,
give the reader a short `audit.md` and a supporting `inventory.md`. When changes
are requested, include the selected fixes, their owners, regressions and
deferred work in the plan. Follow [the audit method](AUDITING.md) and
[the improvement method](IMPROVING.md) to compare outcomes against that plan.

Adaptive5 reads the plan from `outbox/plan/index.md`. Keep supporting audit
files beside it. On completion, select the reports the requester needs for the
[final result](../RESULT_V1.md). An audit document names evidence and findings.
It does not replace a human reply to a decision that still affects the work.

Run focused regressions during implementation. The Recipes [verification hook](../../.c2/recipes/hooks/build/verify.yaml)
runs the [Adaptive5 checks](../NATIVE_RECIPE_TESTING.md) before merge.
[Publication](../BUILD_HOOKS_USER_GUIDE.md) follows the configured queue path.

Use artifacts for cycle-specific reports; keep raw histories and downloads in scratch.
Record durable new lessons in repository guidance when warranted. The skill is
methodology, not a guarantee of model judgment. Hidden/archive discovery has
[documented coverage limits](AUDITING.md#coverage-constraints); unavailable records
must not become an invented complete census. Running jobs retain captured recipes
and sessions; merging a fix does not restart or repair their earlier handoffs.

## Validation

The [Adaptive5 delivery cases](../../recipe-tests/adaptive5/delivery.test.yaml)
exercise the public build, real local verification and publication, session
continuity and cross-cell delivery. See the [behavior checks](../../recipe-tests/adaptive5/statements.md).
