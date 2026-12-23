# Adaptive4

[Adaptive4](../../adaptive4.yaml) remains available explicitly and for older build controls. [Build](../../build.yaml) defaults to [Adaptive5](../adaptive5/README.md). One owner follows the job through its requested outcome. An activity is a piece of work the owner can select. It can be one task, an exchange between cells, or a process with no model call.

## Follow a job

A typical change starts with a read-only choice. The owner requests `implement` and receives a writable task. It returns the result and chooses `review` together. C2 records both before starting review. Review prepares and verifies the candidate, returns a short read-only reporting task to the owner and checks the report. A failed verification goes directly back to the owner with diagnostics. The owner chooses what to do about the new evidence.

For an authorized change the next activity can be `integrate`. The queue owns assembly, rechecking, landing and publication. The owner reads the receipts and chooses `check_delivery` if the requested outcome needs fresh consumer evidence.

For a human request, plan one useful exchange and optionally a second on the outcome. Send a standalone answer through Finish. If feedback could change the work, include the answer in Align while you can act on it. A person who sees a new prerequisite may want the old workflow restored. Unattended jobs, parent tasks and explicit requests to skip discussion can proceed directly within their authority.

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
| [blocked](activities/blocked.yaml) | Tell the reader exactly what is blocked, who can resolve it and how to resume. The assignment stays open unless the requester narrows the goal. |
| [align](activities/align.yaml) | An introduction, selected work, questions and feedback from one exchange |
| [ask](activities/ask.yaml) | A specific blocker or required decision and the native reply |
| [consult](activities/consult.yaml), [negotiate](activities/negotiate.yaml) | Another cell’s evidence, refusal, counterproposal or agreed assignment |
| [delegate](activities/delegate.yaml), [wait](activities/wait.yaml) | A child job reference, then the collected outcome when needed |
| [integrate](activities/integrate.yaml), [check_delivery](activities/check-delivery.yaml) | Merge and publication receipts, then separate consumer evidence |
| [configure](activities/configure.yaml), [packages](activities/packages.yaml) | Updated configuration or the proposal and result of a tool probe |
| [recover_publication](activities/recover-publication.yaml), [upgrade](activities/upgrade.yaml) | An earlier landing with its authorization or a revision handoff |
| [finish](activities/finish.yaml), [withdraw](activities/withdraw.yaml) | The final account, selected evidence and any sourced withdrawal |

Give a delegated job a short title describing the outcome. For a new same-cell assignment, put that title on the first line of the request. To rejoin a child, select its saved thread. Two assignments can share a title.

## How a choice reaches C2

The owner writes the objective or answer in `instruction` and selects `next_step.activity` with its parameters. Work reports put the same choice in `then`. C2 records the result and checks the proposed activity against the updated job before dispatch. It never guesses the action from the prose.

Keep `activity` first in **every** variant, including when properties are alphabetized. For example, an owner choosing `finish` sees `activity`, `job`, then `return_patch`. The [selection evaluations](../../guides/adaptive4/BEHAVIOR_EVALUATIONS.md#next-activity-selection) explain why this order matters.

Revisit requires an answered AskMe card. Publication recovery requires an earlier job. Collect outstanding child results before finishing. An accepted local change still needs delivery unless the requested result is a verified patch.

A withdrawal requires a human Withdraw decision for this job. When the latest reply explicitly asks to stop the whole assignment, quoting it in `withdrawal_quote` opens a fixed confirmation. Continue and Redirect return control to the owner. Child cancellations stay with the child's evidence.

The same checks apply to saved choices. Two consecutive rejections start a fresh owner session with the job's evidence and human replies. Owner selection errors stay internal. Exhausting the job allowance opens progress review so the requester can continue, redirect or withdraw.

## Upgrading a running job

An Adaptive4 sender checks [the receiver](continue.yaml) at the selected commit before handing over the same job. A compatible job moves to [Adaptive5](../adaptive5/README.md#upgrading-a-running-job) with a fresh owner and its saved assignment, decisions, files and child job IDs. Earlier senders using the Adaptive3 address retain their Adaptive4 receiver. A failed preflight keeps the sender in control.

The running sender still defines the public output fields. A successful upgrade means the workflow changed. To confirm delivery, inspect the resulting answer, child results and any required merge and publication receipts. See the [December recovery audit](../../guides/audits/2026-12-21/recipe-upgrades/audit.md).

For an immutable caller, use its own progress review to request a workflow upgrade, then select the offered revision. Confirm that the new owner actually takes the next useful action. If the caller cannot reach the receiver, identify any existing recovery by job ID before starting work elsewhere. Give one recovery owner the assignment, corrections, open decisions, exact receipts and remaining scope. Keep the designated release owner. Have the coordinator use `wait` with the recovery ID and `replacement` naming the predecessor, scope and release owner.

## Cross-cell delivery

Agree on evidence, a merge or publication. For a hold, record the source, affected cell, restricted effect and clearing condition. Resolve conflicting terms with that cell before delegation. Preserve saved job IDs. Collect the provider's merge and any required publisher receipt. The consumer runs `check_delivery` against the landed revision from a clean checkout. A bundle or a diagnostic cannot fulfill a code dependency. A replacement supplies scoped evidence and cannot transfer authority.

## Team preferences

Use [cell memory](../../guides/adaptive4/CELL_MEMORY.md) for recurring preferences such as comparing alternatives before a substantial design or attaching the full document to a short alignment exchange. One clear contributor statement can be enough. After an implementation change, choose `remember` before `review` when a new default belongs in `AGENTS.md`. Review checks the combined change. A preference never authorizes delivery.

## Write for the person reading the thread

Give `ask` and `align` a short `subject` naming the outcome or open choice. Write the introduction in `instruction`. Explain what changed for the requester, who still needs to do what, and how their response will affect the work. Keep test logs and resolved failures in supporting files.

Select the report's primary file to open it as the overview. If you leave it out, put the intended overview first. File titles, descriptions, roles and ordering follow the selected versions. A prepared plan keeps its assessed overview and documents.

When release testing is outstanding, continue the checks. Use `align` if a person can shape the next step. For a changed result, `ask` with `decision: deliver` offers merge and configured publication. State those effects in the introduction and resolve release holds first.

## From research to delivery

Use `research` to explore options for a person to read. Keep the full report even when the next activity is implementation. If the direction is open, return the report and an `align` instruction together. For example, the following next activity gives the reader enough context to respond without opening the report.

```yaml
next_step:
  activity: align
  subject: How should we speed up exports?
  introduction: Writes dominate our sample. Streaming saves memory, but batching should speed up exports without changing the format. I recommend batching first.
  questions:
  - question: Where should we take this next?
    choices: [Explore other options, Benchmark both approaches, Build the batched exporter]
instruction: Explore whether latency or peak memory matters more.
documents: [review/research.md]
handoff: null
```

The reader can choose, skip, write an alternative or comment. The owner receives the answer and chooses the next activity. A request for more evidence can lead to another research task. A clear direction can lead straight to implementation. An explicit findings-only assignment can finish with the report.

[AskMe](../../guides/adaptive4/ASKME.md) runs inside Align. Give it an introduction and select reader-facing sources. Questions in the example are a fallback. Use an empty list for open comments if generation fails. Cortex follows the generated branches locally. Changing an earlier answer removes replies on branches the reader left. The owner receives one submission with the applicable answers and comment.

## Decisions and feedback

Use `align` for human review of scope, design and outcomes. Keep task instructions private. Use `introduction` for the reader in Align and `message` in Ask. When the job needs a specific decision, select `ask` and name the intended effect in `decision`. C2 chooses the corresponding form.

| Decision | What the reader can do |
| --- | --- |
| `clarify` | Supply a missing fact or resolve a blocker. Selecting files gives them a document review. |
| `start_work` | Decide whether to proceed with a prepared plan and whether to see the result. |
| `use_tools` | Decide whether to use the proposed packages. |
| `deliver` | Request revision, decline the proposal or accept the reviewed result. On a change, acceptance explicitly authorizes merge and configured publication. |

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
