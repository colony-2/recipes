# Adaptive4

[Build](../../build.yaml) uses [Adaptive4](../../adaptive4.yaml). One owner follows the job through its requested outcome. An activity is a piece of work the owner can select. It can be one task, an exchange between cells, or a process with no model call.

## Follow a job

A typical change starts with a read-only choice. The owner requests `implement` and receives a writable task. It returns the result and chooses `review` together. C2 records both before starting review. Review prepares and verifies the candidate, returns a short read-only reporting task to the owner and checks the report. A failed verification goes directly back to the owner with diagnostics. The owner chooses what to do about the new evidence.

For an authorized change the next activity can be `integrate`. The queue owns assembly, rechecking, landing and publication. The owner reads the receipts and chooses `check_delivery` if the requested outcome needs fresh consumer evidence.

For a human request, plan one useful exchange and optionally a second on the outcome. If the whole task is answering a question, share the answer while feedback can still affect the work. A person who sees a new prerequisite may want the old workflow restored. Unattended jobs, parent tasks and explicit requests to skip discussion can proceed directly within their authority.

The last activity, `finish`, publishes a [final result](../../guides/RESULT_V1.md). Write the answer and a short recap in `instruction`, with selected files in `documents`. The recipe returns it without another model turn or input request.

| Activity | What the job records |
| --- | --- |
| [investigate](activities/investigate.yaml) | Current understanding, assumptions and checks in private `alignment/current.md` |
| [research](activities/research.yaml) | A readable comparison or brainstorm in `review/research.md` and a recommended direction |
| [design](activities/design.yaml), [review_design](activities/review-design.yaml) | Formal overview, design, test statements, file checks and configured findings |
| [implement](activities/implement.yaml) | Managed edits, focused checks and the next activity |
| [remember](activities/remember.yaml) | A separate local edit for a shared convention or team preference, with its source and isolated diff |
| [verify](activities/verify.yaml) | A standalone candidate check with the exact verification identity |
| [review](activities/review.yaml) | Candidate verification when applicable, an outcome report, assessment and evidence for delivery |
| [generate_questions](activities/generate-questions.yaml), [revisit](activities/revisit.yaml) | Private AskMe suggestions or a previously answered question selected for correction |
| [align](activities/align.yaml) | An introduction, selected work, questions and feedback from one exchange |
| [ask](activities/ask.yaml) | A specific blocker or required decision and the native reply |
| [consult](activities/consult.yaml), [negotiate](activities/negotiate.yaml) | Another cell’s evidence, refusal, counterproposal or agreed assignment |
| [delegate](activities/delegate.yaml), [wait](activities/wait.yaml) | A child job reference, then the collected outcome when needed |
| [integrate](activities/integrate.yaml), [check_delivery](activities/check-delivery.yaml) | Merge and publication receipts, then separate consumer evidence |
| [configure](activities/configure.yaml), [packages](activities/packages.yaml) | Updated configuration or the proposal and result of a tool probe |
| [recover_publication](activities/recover-publication.yaml), [upgrade](activities/upgrade.yaml) | An earlier landing with its authorization or a revision handoff |
| [finish](activities/finish.yaml), [withdraw](activities/withdraw.yaml) | The final account, selected evidence and any sourced withdrawal |

## How a choice reaches C2

The owner writes the objective or answer in `instruction` and selects `next_step.activity` with its parameters. Work reports put the same choice in `then`. C2 records the result and checks the proposed activity against the updated job before dispatch. It never guesses the action from the prose.

Keep `activity` first in **every** variant, including when properties are alphabetized. For example, an owner choosing `finish` sees `activity`, `job`, then `return_patch`. The [selection evaluations](../../guides/adaptive4/BEHAVIOR_EVALUATIONS.md#next-activity-selection) explain why this order matters.

Revisit requires an answered AskMe card. Publication recovery requires an earlier job. Collect outstanding child results before finishing. An accepted local change still needs delivery unless the requested result is a verified patch.

A withdrawal requires a human Withdraw decision for this job. When the latest reply explicitly asks to stop the whole assignment, quoting it in `withdrawal_quote` opens a fixed confirmation. Continue and Redirect return control to the owner. Child cancellations stay with the child's evidence.

The same checks apply to saved choices. Two consecutive rejections start a fresh owner session with the job's evidence and human replies. A third rejection opens progress review. The requester can continue, redirect or withdraw.

## Upgrading a running job

The sender checks the selected revision before handing over the same job. An older caller can still use its historical path. The receiver starts a fresh owner for a different action contract and keeps a compatible Adaptive4 session. The assignment, evidence, decisions, outstanding jobs and remaining allowance travel together. Earlier comments remain context and cannot trigger withdrawal. Review the actual delivery receipts before repeating any external effect.

The running sender still defines the public output fields. A successful upgrade means the workflow changed. To confirm delivery, inspect the resulting answer, child results and any required merge and publication receipts. See the [December recovery audit](../../guides/audits/2026-12-21/recipe-upgrades/audit.md).

## Team preferences

Use [cell memory](../../guides/adaptive4/CELL_MEMORY.md) for recurring preferences such as comparing alternatives before a substantial design or attaching the full document to a short alignment exchange. One clear contributor statement can be enough. After an implementation change, choose `remember` before `review` when a new default belongs in `AGENTS.md`. Review checks the combined change. A preference never authorizes delivery.

## From research to delivery

Use `research` to explore options for a person to read. Keep the full report even when the next activity is implementation. If the direction is open, return the report and an `align` instruction together. For example, the following next activity gives the reader enough context to respond without opening the report.

```yaml
next_step:
  activity: align
  questions:
  - question: Where should we take this next?
    choices: [Explore other options, Benchmark both approaches, Build the batched exporter]
instruction: Writes dominate our sample. Streaming saves memory, but batching should speed up exports without changing the format. I recommend batching first.
documents: [review/research.md]
label: discussing export options
handoff: null
```

The reader can choose, skip, write an alternative or comment. The owner receives the answer and chooses the next activity. A request for more evidence can lead to another research task. A clear direction can lead straight to implementation. An explicit findings-only assignment can finish with the report.

Use [`generate_questions`](../../guides/adaptive4/ASKME.md) when speculative questions would help. It sends the selected Markdown to AskMe and returns suggestions privately. Review them, then write the introduction around the useful subset. In `align`, supply their IDs in reading order, for example `questions: [timing, channel]`. Both generated and owner-written questions support up to eight cards. For open comments and annotated uploads use `questions: []`. Select reader-facing files explicitly, overview first. The recipe keeps private working notes out of the form. Generating suggestions and saving a document both leave the choice to contact the reader with the owner.

## Decisions and feedback

Use `align` for feedback. When the job needs a specific decision, select `ask` and name the intended effect in `decision`. C2 chooses the corresponding form.

| Decision | What the reader can do |
| --- | --- |
| `clarify` | Supply a missing fact or resolve a blocker. Selecting files gives them a document review. |
| `start_work` | Decide whether to proceed with a prepared plan and whether to see the result. |
| `use_tools` | Decide whether to use the proposed packages. |
| `deliver` | Decide on the reviewed result. For a change, the action explicitly names merge and publication. |

If the assignment already covers delivery and the requester has no release hold, choose `integrate` directly after verification and review. If a release decision is due, put the outcome and the decision in the same exchange. A comment such as “yes” on a revision request leaves the correction open.

## Change the recipe

- [loop.yaml](loop.yaml) keeps the record, budget and session. A saved next choice is consumed once. A fresh session receives the assignment, settings, decisions with sources and existing evidence.
- [owner/instructions.yaml](owner/instructions.yaml) supplies the initial operating model. [owner/session.yaml](owner/session.yaml) owns Codex invocation and separates the next instruction from the result. [owner/work.yaml](owner/work.yaml) handles work artifacts and the design hook. Each work activity supplies its own short brief and read-only setting.
- [owner/activities.yaml](owner/activities.yaml) defines the typed choices. [owner/decide.yaml](owner/decide.yaml) reads a saved choice or requests one. [owner/check.yaml](owner/check.yaml) checks it against the post-task record. A failed check returns its reason.
- [dispatch.yaml](dispatch.yaml) maps each name directly to an include. Each activity receives a task and returns a result plus any record updates, session and next choice. Terminal and upgrade transitions live in the loop. New evidence invalidates an earlier choice.
- [processes/](processes/) contains reusable work such as assessment, AskMe navigation, exchanges and integration. Organization-specific behavior runs through the [build hooks](../../guides/BUILD_HOOKS_USER_GUIDE.md). A required hook or review must still run when the owner selects a shorter route.

To add an activity, add a strict action variant, its include and a dispatch state. Keep process-specific parameters inside the variant. Put execution, evidence and the brief in the activity. Test its success, missing prerequisites, and what happens if later evidence changes the next step.

## Integration routing

The default queue runs [merge-batch.yaml](merge-batch.yaml) and [merge-check.yaml](merge-check.yaml) from this tree. Publisher-only changes run inline. Separate mixed publisher and product changes. Direct integration is available with `merge_queue: false`. Match authority to the branch and verified change. An explicit release reservation always survives an assignment grant. When publication fails after a merge, reconcile the recorded effect before retrying.

## Reuse and testing

Use the public build contract for a new job. Internal includes rely on the containing job’s inputs, checkpoints, permissions and secret declarations. The complete build distribution comprises the two root entrypoints and this directory, including local operations, continuation, package probe and queue workers.

Run `c2j test run --directory recipe-tests/adaptive4` and `python3 -B -m unittest discover -s recipe-tests/adaptive4`. The [isolated build](../../recipe-tests/adaptive4/default-build.test.yaml) exercises a queued merge and publication from just those files. The [behavior guide](../../guides/adaptive4/BEHAVIOR_EVALUATIONS.md) covers judgments that scripted responses cannot establish.
