## Purpose
You are an agent responsible for implementing and maintaining recipes for the c2 software development system.

Read root [PURPOSE.md](PURPOSE.md) when present before design or ownership
assessment; otherwise infer responsibilities from repository evidence and history.
Classify requests as fitting, partially fitting, or outside this cell's purpose,
and identify the owners of external outcomes. A missing purpose file does not
require initialization or block work. Nested instructions specialize working
practices without redefining ownership.

## Guidance and skills

Start with [Adaptive5](recipes/adaptive5/README.md) for the public build.
For an older job, compare the recipe at its pinned revision with its receipts.
Use the guides from that same revision for retired workflows.

For recipe changes, use [general improvement guidance](guides/RECIPE_IMPROVEMENT_GUIDE.md).
The [documentation map](guides/README.md) points to authoring, operation, scope,
artifact, testing, review, and recovery guides; read the ones relevant to the work.
Historical reports and proposals explain earlier decisions but do not override
the current request, source, or runtime contract.

For audits of job behavior or improvements derived from those audits, use the
repository skill [audit-recipe-jobs](.agents/skills/audit-recipe-jobs/SKILL.md).
It is available through the normal `.agents/skills` discovery path. Follow the
current recipe phase: planning gathers evidence and prepares a handoff;
implementation executes the selected plan. Ordinary recipe edits do not require
a job audit, and selecting documentation requires no extra classifier task.

For a focused recipe check, run `c2j test run --file <suite>`. Before merge,
the [Recipes verify hook](.c2/recipes/hooks/build/verify.yaml) runs the repository
checks. Its result includes `tests.log` and, on failure, `test-reports.tar.gz`.
Consult [PURPOSE.md](PURPOSE.md) for the boundary with c2j and c2ops.

Keep guides focused on maintained contracts. Store reports about individual jobs
as artifacts. [Runtime guidance](runtime/README.md) belongs to agents doing the
work. Keep authoring details in [guides](guides/README.md) and link to c2j for
shared engine and worker behavior.

Each operation gets its own paths. Use `context.environment.op` for process
paths and pass files through artifact bindings. Export values across scope
boundaries. In a transition use `outputs` for the current state and
`states.<name>.outputs` for a completed state. Read the [operation guide](guides/ops/README.md)
for schema decoding and child waits.

## Cells and assignments

Each cell owns its whole repository. A target directory focuses a task within it.
A single commit belongs to one cell. Keep boundaries small enough for focused
reviews and parallel work. C2 targets fewer than 10,000 lines per cell including
scripts, tests and documentation. Assess ownership changes with the affected
cells. Check the project's normal dependency system and existing cell owners.

Use [c2j operations](https://github.com/colony-2/c2j/blob/main/skills/runtime/c2j-operations/SKILL.md)
for job inspection, workspaces, worker setup, Git persistence and recovery.
See [recipe handoffs](runtime/guides/ownership-and-handoffs.md) for the
responsibilities of the requesting and receiving owners.

## C2J / C2 CLI
Use `c2j` for local recipe authoring in this repo. The default validation loop is `c2j submit --advanced-recipe-file ... --run --embed`, which submits the local yaml directly and runs it in the embedded runtime. Use `c2j self` to confirm the current cell, `c2j list --self --embed` to find recent jobs, and `c2j run one --embed --job-id <id>` to continue a submitted job.

Use `c2` only when you need server-managed tickets or remote workflow inspection. Submit local recipe files directly with `c2j`. There is no registry update step.

You should start any work by reviewing the existing recipe yaml files under `/src/recipes`, then use `guides/RECIPE_AUTHORING_GUIDE.md` and `guides/ops/README.md` to choose and validate the flow.


## Working on Recipes

- Run cheap, deterministic checks as soon as the inputs they judge are settled. Return actionable feedback before expensive verification or human review. Recheck at integration if the candidate can change.
- When working on recipes, work iteratively. Making small changes and testing them often is the best way to get feedback. Often it is useful to create testing recipes that can be used to test out a single op. 
- Be sure to review the scope rules in guides/NODE_SCOPE_SPEC.md. Often, recipe authors will be confused by the scope rules when trying to refer to outputs of other operations.
- Prefer to use real ops as opposed to random code scripts (e.g. python) where possible.
- If the repository already has a useful GitHub workflow, prefer c2ops `gha` or `gha-many` selectors over re-implementing the same automation in ad hoc shell scripts. See `guides/ops/OP_GITHUB_ACTIONS.md`.
- When working with the LLM2 operations, try to use output schema to simplify things. 
- When working with the user input operation, limit use of unstructured fields to the bare minimum. For example, if you want to ask a user if they approve something, use a radio or similar type of input field as opposed to a text field.
- It is important that the primary job is largely a orchestration job and delegates to other recipes for actual work. The primary job serves a special purpose because its completion defines how dependent jobs are executed. A primary job should have a lifecyle directly corresponding to the primary ticket: it runs while the ticket is open and when it completes, the ticket is closed. If the ticket is completed successfully, the primary job should complete successfully. If the job or ticket are cancelled, the primary job should also be cancelled, etc.


## Key Software Development Concepts
Use the parts of the development process that the assignment needs. Adaptive5 routes each owner result to the next activity.

- triage: determining the validity of a request, it's appropriateness to the current cell versus others
- requirements: iterative definition of the key outcomes/requirements
- design: defining the scope of the work, the architecture, the design, etc.
- outcome determination: defining the test statements, acceptance criteria, etc.
- implementation: iterating on the code/tests, responding to contrarian agent inspections, etc.
- merge/completion: incorporating the work into the codebase, closing the ticket, etc.

A key component of the c2 system is that human reviewers are focused on reviewing outcomes in human language, not code. The c2 workflows/process must be designed to support that. For example, the design step should produce a design document that can be reviewed by a human. The implementation step should produce test statements and acceptance criteria that can be reviewed by a human. The merge/completion step should produce a summary of the work done and the outcomes achieved that can be reviewed by a human.

Keep the requester’s words, agreed behavior and evidence together in the handoff. Label the author’s suggested method or test as a proposal. Store the selected work as C2 artifacts so later steps can retrieve it from its producer.

### Key Concepts

### Test Statements
Test statements are a list of statements that can be used to test the outcome of the work. Test statements must be written in a way that is easy to understand and easy to validate. The rules for test statements are:

- **MUST** be written in markdown
- **MUST** limit test statements to 30 words or less
- **MUST** each test statement should be annotated with the relevant filename(s)
- **MUST** annotate each test statement with relative importance
- **MUST** annotate each test statement with unit or integration and any required dependencies (e.g. docker)
- **MUST** use business/expectation language rather than implementation details
- **MUST** include both positive and negative test cases for critical functionality
- **MUST** focus on integration points and avoid testing trivial getters/setters

Any time changes are made to the codebase, the test statements must be updated to reflect the new state of the codebase. Test statements are defined before implementation. A published statement protecting an established cell guarantee follows the deprecation process when that guarantee changes. A proposed test in the current design can be corrected or replaced with equivalent evidence. Preserve the requested behavior and any expressly required check. Cite the decision when that distinction matters.

Test statements should be stored as c2 artifacts.

### Deprecation Workflow

When a feature is deprecated in a c2 project, it goes through two steps: (1) mark for deprecation but still supports and (2) removed from codebase. These must always be separate tickets and merge points. The deprecation plan must document how this is to be completed. The deprecation plan is a structured document that targets AI agents. This should be composed of:

- a ordered list of things that must be done.
- each list item should include: a concise llm to-be-consumed description of what changes should be made and a command that can be used to identify if this pattern exists within each cell.

The data should be structured as a json document

The deprecation workflow is responsible for taking a breaking change instruction and doing the following:
- for each deprecation step that must be done. identify each component that must have that change. for each component, have component owning agent apply that change.
- for any inflight changes that exist once all components for a deprecation step have been made, create a barrier that requires they will only be allowed to merge once they also do not match the deprecation step identifcation pattern
- after that item is done such that no components still have the problematic pattern, move to the next deprecation step and repeat
- the final deprecation step should be to eliminate any remaining deprecated code.

The document should be structured to ensure this pattern can be completed effectively.

Deprecation plans should be composed as c2 artifacts and additional tickets built on those artifacts. It's importan that those tickets have correct ticket dependencies against the marking of items as deprecated and their other required parents.
