# Recipe Authoring Guide

This is the default recipe-authoring workflow for this repo.

Use the [documentation map](README.md) to find related contracts and the
[general improvement guide](RECIPE_IMPROVEMENT_GUIDE.md) for design and testing
decisions. Job audits have a separate [repository skill](../.agents/skills/audit-recipe-jobs/SKILL.md);
they are not required for ordinary authoring work.

Author recipes locally, then validate them by submitting the recipe file directly with `c2j submit --run --embed`. That path exercises the same durable runtime model the real job uses without a separate registry step.

## 1. Keep the Execution Model Straight

Recipes orchestrate ops. Ops do not run inside your interactive shell session just because you authored the YAML locally.

C2 resolves the entire recipe when a job starts. Change an internal include and its callers together. Jobs already running use their resolved recipe.

Treat each op as a remote durable step:

- pass structured data through `inputs`
- pass files between steps through `artifacts`
- read/write task-local files through `context.environment.op.worktree_path`, `context.environment.op.inbox`, and `context.environment.op.outbox`
- export anything later nodes need through the enclosing node's `outputs:`
- Give every op an explicit, action-oriented `id`, such as `render_change_synopsis` or
  `resume_read_only_session`, so job stories and failures identify the work being done.
  For a direct op state, use the same name for the state key and its `id`; update
  transitions, state references, and test node paths together when renaming it.

The most common authoring mistake is assuming a later step can read a path written by an earlier step without artifact plumbing. It cannot.

For new declared input contracts, set root `schema_version: 2`. This is separate
from the recipe release `version`. Use `object` and `array` for structured values,
`checkpoint` for sessions, and `artifact` for document references. Forward whole
values with `${{ inputs.name }}` instead of JSON encoding them. Model response
schemas are still JSON Schema; their `type: object` declarations do not change.
Each include selects its own schema version. See the
[structured-input migration and example](IMPLEMENTATION_RECIPE_SCHEMA_V2.md).

Keep these references open while authoring:

- `NODE_SCOPE_SPEC.md`
- `TEMPLATE_REFERENCE_CHEATSHEET.md`
- `template_resolution.md`
- `RECIPE_ARTIFACTS_REFERENCE.md`
- `TASK_EXECUTION_CONTEXT_REFERENCE.md`

## Execution timeouts

Recipes must not impose execution timeouts. This includes node, sequence and state
metadata, operation inputs, command flags, subprocess limits, watchdogs and embedded
elapsed-time eligibility, retry or rejection gates. Omit optional timeout inputs
according to the operation contract; do not substitute zero, null or larger values.
Runtime-owned defaults may apply on omission, and authority bounds and cancellation
remain effective. Keep timestamps for provenance, ordinary retry counts and content
or size controls. Run `python3 recipe-tests/checks/recipe_timeout_policy.py .` to scan every shipped
workflow and executable example in the checkout. CI runs this complete scan, and
the native policy suite checks current source fixtures and deliberate violations.
The guard covers common spellings and clock comparisons; review embedded code for
less direct time-based decisions too. Test-runner and CI safety limits are separate; isolated regressions
may deliberately impose a timeout to test runtime failure handling.

## 2. Pick the Right Op

Start with the smallest op that matches the job:

- `command_execution`: shell commands against the task worktree or inbox/outbox
- c2ops `llm2` selector: schema-constrained model calls and lightweight tool/file reasoning
- c2ops `codex` selector: multi-step agentic coding or review work
- c2ops `gha` / `gha-many` selectors: reuse existing GitHub Actions workflows instead of rebuilding them in shell
- `recipe.run_and_get_result` / `recipes.run*`: delegate work to child recipes
- `input`: explicit human approval or structured user input
- `rebase` / `squash` / `merge`: prepare and publish Git changes through separate durable steps
- extension ops: package repo-specific behavior behind a stable op interface

Use `ops/README.md` as the entrypoint to the per-op guides.

## 3. Default Authoring Loop: `c2j submit --run --embed`

### Use expressions for values, operations for evidence

Use small CEL expressions and templates to select, filter, join, or format values
the recipe already has. Name intermediate values through ordinary recipe inputs
and outputs when that improves readability. Forward structured maps and lists
directly; do not serialize them to a file merely to read them in another task.
For generated documents, use named `kind: value`, `format: text` artifacts and
explicit artifact exports (see [artifact reference](RECIPE_ARTIFACTS_REFERENCE.md)).
Preserve literal user text and materialize the selected evidence behind relative
links; test the actual recipe include with quotes, newlines, and empty collections.

Keep real operations for file-content reads, CLI inspection, artifact retrieval,
byte comparisons, command execution, and complex bounded validation. For example,
choosing an attachment's declared title is a value transformation; reading its
first Markdown heading requires file access. Do not translate a large validator
into an opaque CEL expression or replace Python with shell JSON plumbing. Remove
interpreter provisioning only when no remaining execution in that operation needs it.

Keep policy separate from document layout: compute title precedence and evidence
eligibility as named values, then render the text with an ordinary template.
Prefer a readable Markdown block over nested string concatenation and escaped
newlines. Test literal template text and whitespace through the real consumer;
removing an interpreter does not by itself make an expression easier to maintain.

Reserve generated filenames before composing a packet. Use the existing document
binding helper and pass its delivery map to the renderer; moving a whole packet
together preserves relative links between its evidence files. Match citations by
artifact identity, not filename alone. An omitted file can retain a tested producer
locator, but its historical presence does not select it for delivery.

### Confirm cell resolution

`c2j submit` targets the current cell by default. That works when the repo has a usable `.c2/config.yaml`.

Useful commands:

```bash
c2j self
c2j cells
c2j init --stdout
```

If the current directory does not resolve cleanly as a cell, either:

- create or update `.c2/config.yaml`, or
- pass `--cell <repo-or-path>` explicitly on submit

### Submit the recipe file directly

For day-to-day authoring, prefer `--advanced-recipe-file` over named recipe indirection:

```bash
c2j submit \
  --advanced-recipe-file ./recipes/my-recipe.yaml \
  --run \
  --embed
```

If the recipe needs inputs:

```bash
c2j submit \
  --advanced-recipe-file ./recipes/my-recipe.yaml \
  --inputs-file ./recipes/test-inputs.yaml \
  --run \
  --embed
```

What this gives you:

- local recipe-file authoring
- submission validation
- immediate execution
- a live job story in the terminal
- no dependency on a separately managed runtime

If the job pauses and you want to continue the same submission later:

```bash
c2j run one --embed --job-id <job-id>
```

To find recent job IDs for the current cell:

```bash
c2j list --self --embed
```

## 4. Author for Remote Ops, Not for Your Laptop

Most of the friction in recipe authoring comes from forgetting that op execution is isolated and durable.

Write recipes with these rules:

- use `context.environment.op.worktree_path` when an op process needs the repo checkout
- use `context.environment.op.inbox` and `context.environment.op.outbox` for paths read or written by an op process
- use `context.environment.host.*` only when you intentionally need the c2j worker host path
- use an `artifacts:` block only on ops that support inbox bindings
- pass the submitted `prompt` input directly in LLM prompts when needed; do not write it to a file just to re-read it
- use `kind: value` JSON/text artifacts for computed documents instead of bulk environment variables or writer-only commands; see `RECIPE_ARTIFACTS_REFERENCE.md`
- do not paste file contents into LLM prompts; bind files into the op inbox and tell the LLM the inbox path to read
- use artifact set bindings such as `submitted/: '${{ context.artifacts }}'` when an op needs a whole submitted or node-produced artifact set
- use `${{ ... }}` for raw CEL values when a field expects a list, map, boolean, or number
- use `json_parse(...)` when consuming `llm2` responses produced under `response_schema`
- guard optional values with `has(...)` before indexing or dereferencing

For c2ops `codex`, use `nix:github:colony-2/c2ops/published#codex`.
The skill entrypoint is `nix:github:colony-2/c2ops/published#skill-run`.
Use the c2j runtime selected in `.c2j-version` and configure Nix with the trusted `colony2` cache;
`published` advances after CI verifies the uploaded packages. c2j records each
invocation's exact package identity. The manifest supplies these op-visible
path defaults automatically; omit them unless intentionally overriding a path:

- `worktree_path: "{{ context.environment.op.worktree_path }}"`
- `workdir_path: "{{ context.environment.op.workdir }}"`
- `artifact_inbox_path: "{{ context.environment.op.inbox }}"`
- `artifact_outbox_path: "{{ context.environment.op.outbox }}"`

c2j no longer has a separate cell path. The current cell is rooted at `context.environment.op.worktree_path`, so repo-relative prompts and validation commands should resolve from that root.

Omit op sandbox configuration, including explicit `none` settings: c2j is
removing op sandbox support. Continue using `context.environment.op.*` for
process paths. The packaged c2ops Codex adapter invokes Codex directly.

Do not hard-code `/src/inbox` or `/src/outbox` in Codex prompts. Recipes should reference:

- `{{ context.environment.op.inbox }}` for input artifacts
- `{{ context.environment.op.outbox }}` for output artifacts

See `../OP_VISIBLE_PATHS_USER_GUIDE.md` for the op-visible and host-visible path contract.

For child-job results, export earlier evidence explicitly through the root recipe's
`outputs.artifact_refs` map. Composite nodes otherwise return their final node's
artifacts; a final merge does not republish earlier verification files. Build forwards the verification artifact references through their shared
development recipe, preserving the originating job/task keys. The awaiting
parent receives these references in the child result's `artifacts` map and can
bind them into its dependency inbox. Child Git snapshots remain references and
do not replace the parent's working state.

## 5. Validation Levels

Use the fastest tool that answers the question you have:

1. `c2j submit --advanced-recipe-file ... --run --embed`
   Use this first. It is the default manual validation path for recipe authoring.
2. `c2j run one --embed --job-id ...`
   Use this when continuing an existing blocked or partially completed run.
3. `c2j test ...`
   Use this only when you need curated suites, mocks, repeated cases, or artifact assertions. See `RECIPE_TESTING_CLI_USER_GUIDE.md`.

## 6. Recommended References

- authoring workflow: `RECIPE_STARTER_GUIDE.md`
- op index: `ops/README.md`
- sequence semantics: `SEQUENCE_GUIDE.md`
- state-machine semantics: `STATE_MACHINE_GUIDE.md`
- template and scope rules: `NODE_SCOPE_SPEC.md`, `TEMPLATE_REFERENCE_CHEATSHEET.md`, `template_resolution.md`
- artifacts and runtime paths: `RECIPE_ARTIFACTS_REFERENCE.md`, `TASK_EXECUTION_CONTEXT_REFERENCE.md`

## Review artifact annotations

See [producer descriptors and deployment activation](REVIEW_ARTIFACT_ANNOTATIONS.md)
for optional review presentation. Adaptive publishes review annotations directly. The retained creation review helper
has a separate packaged policy; its historical activation notes do not disable
adaptive presentation.

## Adaptive recovery regression tests

For an inspection sequence and the distinction between output inventories and
exact values, see the [job inspection playbook](JOB_INSPECTION_PLAYBOOK.md).

When changing child orchestration, run `recipe-tests/adaptive/parent-recovery.test.yaml`
and `required-jobs.test.yaml`: these create a real failing child, submit a fresh
corrected execution, and verify normal starting state and parent continuity.
`consultation-candidate.test.yaml` tests unpublished requester restoration;
`response-files.test.yaml` reads original repair evidence; `package-recovery.test.yaml`
executes bad/corrected probes and invalid package setup.

Response schemas live in `recipes/response-schemas.yaml`, an empty include.
Optional provider fields are required nullable values; `agent-turn.yaml` normalizes
nulls before routing. `response-schema.test.yaml` checks actual schemas and invalid
values. The explicit `response-schema-native.live.yaml` suite checks native provider
acceptance with repair/fallback disabled and requires configured authentication.
A mock returning `output_schema_valid: true` is not evidence of schema acceptance.

See the [implementation assessment](ASSESSMENT_AGENT_AUTONOMY_AND_PARENT_RECOVERY.md)
for runtime limitations, including any-child wakeup and dynamic environment needs.

For execution handoffs and selective recovery, run `focused-handoff.test.yaml`,
`phase-persistence.test.yaml`, `inspection-recovery.test.yaml`, `job-monitoring.test.yaml`,
`scheduling.test.yaml`, and `required-jobs.test.yaml` under `recipe-tests/adaptive`.
The inspection suite needs the c2j version pinned in `.c2j-version`; it uses actual
task-token reads, snapshot export, and a fresh child that applies recovered changes.
It maps only a synthetic fixture repository URL to real local Git objects for the
snapshot prerequisite fetch. Production snapshot behavior is not mocked.

An execution request selects an explicit cell and `handoff: work/<assignment>/`.
Its selected artifacts must include `handoff.md`; only that directory reaches the
child's inbox. Do not reintroduce agreement keys or copy consultation instructions
into an execution prompt. Planning mocks must produce a handoff with their formal
statements. Phase changes start fresh sessions; within-phase corrections may resume.

## Keep workflow progress in native state

Omit `status` on recipe roots and workflow nodes, including `status: null`.
These declarations [add chapters to job history](BUG_REPORT_C2J_RECIPE_STATUS_ADDS_CHAPTERS.md).
Keep status fields in operation results and hook outputs where they describe
the outcome or control the next step.

Carry consultation progress through state outputs and transition payloads. Use
`sequence.<id>.outputs` and `states.<id>.outputs` across their documented scope
boundaries; explicitly export values an enclosing scope needs. Keep suspended
parent conversations internal to the state machine. Do not publish or reload a
JSON checkpoint of these values, or export the whole internal conversation as a
public result. Runtime Codex session checkpoints remain typed runtime objects.

Publish actual work documents and readable conversations as artifacts. Render
from native presentation values with text value descriptors; read source files
only when their content is needed. A conversation document is evidence for people,
not an input for restoring orchestration. Return outcomes, selected handoffs and
necessary session references to callers.

For prior work, inspect retained task outputs and artifacts using `c2j job log`,
`fields`, `artifacts` and `artifact`. For durable continuation, discover an actual
boundary using `c2j job restart-points`, inspect `restart-context`, and use
`c2j restart`. Restart uses the retained recipe and context; later tasks and side
effects may repeat. It is not a new invocation seeded from an exported state file.
