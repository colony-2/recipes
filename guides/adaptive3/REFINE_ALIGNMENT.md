# Refine implementation proposal — planning through alignment

> **Earlier proposal.** The [Work, Engage, Lifecycle plan](PLAN_INCREMENTAL_ALIGNMENT.md) updates the ownership, approval and rollout decisions below. Use this document for interview design and examples. The new plan gives one owner responsibility for alignment throughout a job.

**Decision proposed for Adaptive3** · 18 December 2026

In a Refine build, **the planning author decides whether the plan fits what the requester wants or another interview is needed**. The author can request another round immediately after reading the answers. Once the author considers the plan aligned, the assessor independently checks that conclusion. The delegate routes the work and owns delivery.

The requester can pause, research a question or switch devices without sending anything to the author. **Only Send my answers hands the interview to the author.** There is no design approval screen, “looks good” button, or final request to ratify a summary.

The original assignment determines what work the job may do. For a request to build, the delegate can start implementation once the current plan passes assessment. For a request to plan, the same finding completes the planning work. “Show me before you start” remains an instruction to stop and show the work.

This replaces the plan decision in the [earlier options paper](PROPOSAL_REFINE.md) for opt-in builds. It specifies one implementation for planning. Result review, deployment permission and tool grants have separate consequences. This first version keeps their existing controls.

[Example](#what-changes-for-the-person) · [Recipe path](#the-recipe-path) · [Pause and resume](#pause-and-resume-without-submitting) · [Another interview](#when-the-author-requests-another-interview) · [Independent assessment](#6-independently-assess-alignment) · [Prompt changes](#prompt-changes-i-would-make) · [Implementation map](#where-the-current-recipe-needs-to-change)

## What changes for the person

Suppose the request is “Let people archive a workspace without losing anything.” The draft design hides the workspace and cancels queued jobs. The author thinks this is an implementation detail. An independent interviewer reads the draft **and its proposed tests** and finds that the cancellation test makes a consequential assumption.

```text
What happens to work already queued when you archive a workspace?
├─ Finish it → What should happen to scheduled runs while archived?
│              ├─ Skip them
│              └─ Hold them → When you restore it, which missed runs should start?
├─ Pause it → When should paused work resume?
└─ Cancel it → Should people get a warning first?

Where should archived workspaces appear?     [independent question]
```

The person chooses **Finish it**, then **Other → Let me type** and writes “Skip scheduled runs. Never catch up when I restore it.” They choose **Only in search** on the independent question and send their answers.

The author changes the queue behavior, removes the cancellation test, adds a check for restoring without a burst of missed runs, and updates discoverability. The author considers the plan aligned. Once the assessor verifies that the revised behavior and tests reflect the original request and replies, the delegate can report “Queued jobs will finish. Scheduled runs will be skipped while archived, and restoring won’t replay them. Archived workspaces will still appear in search.” Work continues without waiting for a reply.

If the scheduler can only pause and replay, the next step changes. The author should check whether the scheduler owner can support skipping. Only if a real choice remains should the person hear “We can keep schedules running, or delay archiving until missed runs can be skipped. Which works for you?” That is a new decision. Repeating the first question would discard what the person already told us.

## Who decides what

| Role | Responsibility | Output |
| --- | --- | --- |
| Planning author | Interpret the replies, revise the plan and tests, and decide whether to investigate, ask one question, request another interview or submit the plan for assessment. | Revised work and the reasoning behind the next step. |
| Askme question generator | Explore the supplied material, including assumptions the author considers settled. | A frozen graph of possible questions. |
| Interview client | Save a resumable draft, show eligible questions and let the person correct answers across visits. Submit only on explicit request. | Exact responses and the path actually taken. |
| Assessor | Independently test the author’s alignment judgment against the request, corrections, actual exchanges, constraints, plan and tests. | A pass for this revision or a specific finding with evidence. |
| Delegate | Own delivery, screen outgoing messages, dispatch the author’s requested work and route assessment findings back to the author. | The next operation, subject to the assignment and outstanding obligations. |

**The assessor identifies the discrepancy. The author decides how to resolve it.** For example, “The requester said queued jobs should finish. The design still cancels queued exports.” The author can correct the plan or cite evidence that exports are covered. Neither response requires interrupting the requester. If a genuine preference remains unresolved, the author can initiate another interview. The delegate can flag obvious drift while routing work and leaves the systematic comparison to the assessor.

## The recipe path

Use `review_mode: refine` on [build.yaml](../../build.yaml) and [adaptive3.yaml](../../adaptive3.yaml). Default to `standard`. Persist the mode in the initial loop record. Existing jobs without a mode keep their semantics. The public path is [loop → delegate → dispatch](../../recipes/adaptive3/loop.yaml). Extend that path directly.

```mermaid
flowchart TD
    P[Planning author drafts or revises plan and tests] --> N{Author decides what is needed}
    N -->|First or follow-up interview| G[Delegate prepares a fresh packet from current sources]
    G --> S[Delegate screens questions for presentation]
    S -->|Usable| I[One pending interview]
    S -->|Packet needs revision| P
    N -->|One material choice| Q[Ask a direct question]
    I -->|Pause or switch devices| C[Save draft for the requester]
    C -->|Resume same request| I
    I -->|Send my answers| R[Record submitted questions and replies]
    Q --> R
    R --> P
    N -->|Missing fact| F[Inspect or consult the owner]
    F --> P
    N -->|Author judges plan aligned| V[Assessor independently checks alignment]
    V -->|Specific finding| D[Delegate returns finding and evidence to author]
    D --> P
    V -->|Current plan passes| W[Delegate starts build or delivers requested plan]
```

For substantial work, use the shared read-only Direction and Preparation author. Direction can initiate discovery once it has credible alternatives. Preparation can do it from the complete working plan. Give the interviewer a chance to challenge the whole proposal before treating substantial work as aligned, even when the author has no open questions. A single direct question is sufficient for one remaining choice. For a bounded change with a known check, keep the existing short route. Never create questions to satisfy a quota.

### 1. Freeze the material the interviewer should challenge

Extend [prepare-interview.yaml](../../recipes/adaptive3/prepare-interview.yaml) with a Refine branch. Keep the current independent batch for standard jobs. In Refine, the planning author names the material and why it matters. The delegate selects the source artifacts with `prepare_interview.documents`. A recipe-owned adapter builds two stored artifacts.

| Artifact | Contents |
| --- | --- |
| `refine/<round>/sources.json` | Original job and producing task, exact stored references, role and simple Markdown alias for each source, current assignment revision and earlier feedback references. Retain privately. |
| `refine/<round>/documents.json` | UTF-8 array of `{name, content}` objects for the generator. Include the request in the person’s words, working proposal, alternatives, constraints, relevant agreements, test statements and previous answers where available. |

Use the author’s real working documents. A first round can start with the request and a short investigation. Once Design and Tests exist, include them. Tests often reveal a default that the overview never mentions. Separate observed facts, human instructions, proposed decisions and hypothetical examples. Include the relevant prior question with each prior answer. Label superseded responses as history, or omit them from the generation input while retaining their references.

Resolve selected files from C2 artifacts. Map nested names to unique aliases such as `03-acceptance.md`. The [Askme op][op] accepts 1–12 simple Markdown names, 120,000 characters per file, 200,000 total and at most 3 MiB of staged JSON. Reject missing, duplicate or oversized inputs before generation. Return the file and reason to the author to narrow the question or supply a sourced excerpt. Never silently truncate the request or feedback. Use an approved model endpoint and a scoped Askme credential. The private source text goes to that provider.

### 2. Generate the speculative tree once per round

Call the existing selector from the recipe. The following is an illustrative include fragment. The commit identifies the checkout studied. Confirm worker access and tenant configuration before enabling it.

```yaml
- id: generate
  op: git+https://github.com/colony-2/askme.git//ops/question-set@c240bf13642643cf790960c037d424e87958909f
  inputs:
    documents_file: ${{ sequence.bundle.artifacts["documents.json"] }}
    exploration:
      depth: 2
      target_questions: 16
      max_questions: 32
      max_requests: 24
```

Here `bundle` exports the stored input under the local name `documents.json`. Save the round-specific references when exporting the include’s outputs. These are proposed pilot settings. Depth two covers a root, a child and a grandchild along a simple path. Sixteen is a target for the generated bank. A person might see only three cards.

The [generator][packet] already implements the expensive part.

1. **Prepare** up to 12 initial questions across the documents. Each has a stable ID within the packet, topic, priority, source names, a short explanation and two or three substantive alternatives.
2. **Expand** one hypothetical option at a time. Prefer fewer prerequisites, then higher priority. Extend the saved parent conversation with that option and its ancestors. A branch can yield zero to eight follow-ups. Siblings share their parent’s history without seeing one another’s guesses as answers.
3. **Close dependencies** by adding inherited prerequisites. All conditions must hold together. Reject impossible options, contradictions, cycles, duplicate IDs and excessive depth. The result can have several roots and shared dependencies. Depth counts all inherited conditions, including independent prerequisites.
4. **Audit** the inventory for gaps and redundancy when the budget permits. Retiring a parent also retires dependents. Return a topologically ordered `InterviewPacketV1` with question versions, per-option exploration results, usage and stopping reason.

The op expands substantive options, so it cannot predict arbitrary text. V1 can explicitly condition questions on reserved outcomes. Its prompt is owned by Askme. Material in `documents_file` is data. New generator instructions belong in the op’s contract, never smuggled into a source document. The op does not implement the standalone app’s follow-on assessment or persistent session.

Store `sequence.generate.outputs.packet` immutably as `packet.json`. Keep speculative paths out of the answer collection. Export the packet reference and exploration summary to the delegate, with the complete packet available for inspection. Do not publish it through the general review attachment list.

**Before showing anything**, the delegate checks that the questions are clear, safe to share, answerable and relevant to the choices the author identified. A structurally valid or provider-audited packet can still ask the wrong question. A budget-limited packet can be usable. Inspect the missing branches. If nothing useful remains, send the reason back to the author. It may investigate, ask one question, request a better packet, or proceed on sufficient existing evidence. Never open an empty wait or treat generator failure as alignment.

### 3. Walk one published packet across visits

Keep `present(interview)` as the delegate action. In Refine mode route it to a dedicated presenter using [structured input][input] with a proposed `refine/v1` presentation. [The current presenter](../../recipes/adaptive3/delegate-present.yaml) emits scalar review settings and shows every question together. A nested answer history needs its own request and response schemas. Keep ordinary `review/v2` for direct questions and result decisions.

Give the client the packet identity, display-safe questions, versions, ordered options, reasons and dependencies. Withhold private sources and internal recommendations. Offer the underlying human-readable material separately on request. Explain before the first question what sending answers does.

> Help us decide how archiving should work. You can leave and come back to the same question. Choose **Save for later** to continue on another device. Only **Send my answers** shares your replies with the planner. You’ll see the result before it ships.

Use that last sentence only when the job owes that review. A planning-only assignment should promise a plan.

Use [PracticeBoard][board] for the interaction and the [V1 navigation helpers][nav] for eligibility. Start with packet order. The standalone app’s priority ranking and issue coverage require additional metadata and behavior. Avoid promising “three questions left” when a choice can unlock four more.

- Accept an answer only for the current showing and question version. Recompute eligibility from active answers. Changing a parent retires unreachable descendants and preserves independent replies. Maintain history outside the helper, which returns only active answers.
- Keep **Other** local. Opening it records nothing. Preserve the reason and exact typed text. For routing, `none_fit` with `dont_care` or `not_sure` matches that condition. The other reasons match `none_fit`. Reject an unreachable branch before publication or expose the missing control. The stock board has no “not sure” button.
- Offer **Skip question** separately from indifference. For the pilot, the host tracks skipped IDs and walks past them without creating an answer. Reconcile the route on edits and allow revisiting skips. The stock Forward helper cannot advance an unanswered card. This needs a host extension or a new Askme helper.
- On unexpected text or a rejected premise, defer dependent assumptions and continue independent topics. A `none_fit` follow-up is safe only when meaningful for every matching reason. Provide **Send my answers** at any point. Save a pending typed answer first. No model call runs between cards.

#### Pause and resume without submitting

One interview can span several devices and days. Keep the same pending input, packet and questions throughout. Two situations drive the design.

- **Switch devices.** After answering three questions on a phone, choose **Save for later**. Once the phone says **Saved across devices**, opening the review on a desktop restores those answers at question four. The same works in reverse.
- **Stop to investigate.** At question four the person realizes they need to check how queued exports work. They can navigate elsewhere, do the research or resolve a separate issue, and return tomorrow. They can revise an earlier answer before sending. The planner has received nothing in the meantime.

| Event | What the Cortex SPA does | What the job sees |
| --- | --- | --- |
| Answer, correction or skip | Save the draft immediately in browser storage such as IndexedDB. Use browser history for Back and Forward, with a pointer to the draft and the question being viewed. | The same pending input. |
| Navigate elsewhere in the SPA | Keep tracking unsynced drafts outside the interview view. Restore the local draft on return. | The same pending input. |
| About two minutes without an edit | If the draft changed since its last acknowledged checkpoint, save one complete snapshot as a JobDB interlude. Skip unchanged drafts. | A checkpoint for recovery. The input remains pending. |
| **Save for later** | Flush immediately, wait for acknowledgment and show where the draft is available. On page hide, also try a best-effort flush. | The same pending input. |
| **Send my answers** | Submit the full current answers through native input, even if the last checkpoint is older. Retire the draft after confirmed submission. | One native human submission for the author. |

Two minutes is a proposed debounce interval for the pilot. The SPA owns it. A suspended or closed browser may never run the timer. Show **Saved on this device** until the server acknowledges the snapshot. Retry unsynced changes when the app resumes or reconnects. If the first device disappears before synchronization, the second can recover only the last acknowledged checkpoint. The explicit save action gives someone switching immediately a reliable handoff.

**Checkpoint contract.** Scope each snapshot to the authenticated participant, job, native request and packet. Include the revision it builds on, answer and correction history, skips and current question. Keep unfinished typing local until the person commits it. Restore from the latest matching checkpoint, validate question versions and recompute reachable answers. Keep newer local edits. If both devices edited the same starting revision, preserve both drafts and ask which to continue. A late phone save must never silently replace desktop work.

The [JobDB interlude design][interludes] proposes ordered, opaque records under the current numbered chapter. Use the request and packet IDs to identify the interview. A chapter number alone cannot do that. Retry an uncertain write with its original key, target and bytes. On a stale target, refresh the pending request before considering another save. Once the request is closed or replaced, ignore late checkpoints and never restore them into the next round.

**Draft visibility is a prerequisite.** Interludes can appear in job stories and newly assembled task context. Keep answer contents accessible only to the participant until submission. If the host cannot enforce that for interlude bodies, store the snapshot privately in Cortex and put only an opaque reference in the interlude. Keep drafts out of author, assessor and delegate inputs, including any future active-task interlude reader.

**No inactivity submission.** Leave `if_unanswered` unset for Refine interviews. Waiting for two hours, answering every question or closing the app has no effect on the recipe. No worker needs to wake or read interludes during the wait. Only an explicit submission creates feedback, sets `pending_feedback` and resumes planning. Normal cancellation still closes the request.

### 4. Return the actual conversation to the planning author

This is the most important integration boundary. The client submits response events using question IDs, versions, option IDs, reasons and text. **The recipe reconstructs the questions and choices from the exact published packet.** Keep the native request, raw submission and receipt. A client-provided paraphrase cannot replace any of them.

After the native input returns, persist its raw result before interpreting it. A recipe-owned operation replays the submitted path against the frozen questions, checks the actor and request, and writes `feedback.json`. Reject unknown or stale answers, impossible branches, conflicting active selections and a packet from another round. Use the native submission ID to avoid applying a retry twice. Recover an uncertain submit from the recorded input before reopening it. If replay fails after the wait has closed, keep the raw receipt, report which answer failed and repair the handoff from that saved result. Seek a corrected submission only if the person’s intent cannot be recovered.

Here is an abbreviated author view of the example. References are symbolic. The stored version also includes the packet reference, exact question versions, ordered option IDs, input receipt, source bindings and correction history.

```json
{
  "round": "r1",
  "source_revision": "draft-2",
  "submission": "s17",
  "answered": [
    {
      "id": "queue",
      "question": "What happens to work already queued when you archive a workspace?",
      "offered": ["Finish it", "Pause it", "Cancel it", "Other", "Skip question"],
      "selected": "Finish it"
    },
    {
      "id": "schedule",
      "question": "What should happen to scheduled runs while archived?",
      "offered": ["Skip them", "Hold them", "Other", "Skip question"],
      "selected": "Other",
      "reason": "other",
      "text": "Skip scheduled runs. Never catch up when I restore it."
    },
    {
      "id": "visibility",
      "question": "Where should archived workspaces appear?",
      "offered": ["Only in search", "In a separate list", "Other", "Skip question"],
      "selected": "Only in search"
    }
  ],
  "skipped": [],
  "shown_unanswered": []
}
```

Preserve the exact rejection choices shown as well. Keep the unvisited tree available by reference for diagnosis. The author’s default view contains actual exchanges in order, explicit skips and unfinished questions. A hypothetical choice, an unseen branch and a default value convey no preference. Preserve raw text before any navigation helper trims it. Set a planning purpose on a direct question before presenting it. Save the original message, verbatim reply and native receipt under that same purpose. An unrelated answer in another thread cannot clear the planning obligation.

**Wire it through the existing loop.** [Dispatch](../../recipes/adaptive3/dispatch.yaml) already records `rounds` and sets `planner_reply_due`. For Refine, append immutable round references and set `pending_feedback` to the submission IDs. Return a short result to the delegate. Its ordinary next dispatch is Preparation with the existing `sessions.planning` checkpoint. The recipe stages the exact source revision, current proposal and feedback as distinct artifacts in `inbox/work/refine/` even if the delegate’s selected document list is empty. A fresh author gets the same evidence if the session cannot resume.

Today `record_work` clears the pending flag on any Direction or Preparation turn. Change the Refine path to clear only the IDs explicitly handled in a valid planning response. Preserve pending answers across worker failure, a consultation, a delegate restart and a recipe upgrade. While answers are pending, block a second interview, implementation and successful completion of the affected work. The author can account for the pending submissions and request another interview in the same response. Apply both updates together so the next round can start immediately. Allow answering the person, recovery, withdrawal and cancellation. A failed handoff retries from the saved submission without asking the person again.

### 5. Have the author decide what to do next

Extend the [author schema](../../recipes/adaptive3/schemas.yaml) only for Refine planning turns. Keep the existing execution status for operation success, consultation, tools and blockage. A separate structured field describes the author’s judgment. A successful writing turn can still leave a human choice unresolved.

```yaml
alignment:
  addressed_submissions: [s17]
  next: proceed
  reason: Queued work finishes and missed schedules never replay. Search preserves access.
  changes:
    - source: r1/queue
      effect: Finish queued jobs. Remove the proposed cancellation check.
    - source: r1/schedule
      effect: Skip scheduled runs and check that restore never starts missed runs.
    - source: r1/visibility
      effect: Include archived workspaces in search and omit them from the active list.
  assumptions:
    - Existing permissions continue to control who can find a workspace.
  open: []
```

Require `addressed_submissions`, `next`, `reason`, `changes`, `assumptions` and `open`. Each change points to a source and states its consequence. An open item names the decision, who can resolve it and what would change. A short reason can explain why no edit was necessary. The recipe binds this output to its actual producing task, artifacts and feedback references. It should never ask the model to invent native IDs or issue a receipt.

| Author’s `next` | When to choose it | Delegate action |
| --- | --- | --- |
| `proceed` | The current plan satisfies the request and active answers. Remaining assumptions are within the author’s discretion. | Dispatch independent assessment of the completed plan. Route findings to the author or act on a pass. |
| `investigate` | A factual question, feasibility or an owner commitment could change the plan. | Return the investigation to the author or use Consult. Resume the same author with the finding. |
| `ask` | One consequential choice remains that only the person can make. | Present a self-contained question with the tradeoff. Return the exact exchange to the author. |
| `interview` | The author needs a first or further round to resolve connected choices. An answer may open a branch the previous packet never anticipated. | Dispatch `prepare_interview` from the revised documents and active answers, then present the new packet. No prior assessment is needed. |
| `blocked` | A constraint prevents satisfying the request and no authorized route remains. | Explain the problem and available alternatives. Keep the job open for a real decision. |

Revise the documents **in the same turn** when the answers are clear. Revision is useful work, never by itself a reason to ask again. A `proceed` response requires `status: ready`, no material open items and no unhandled submissions. Reject incompatible combinations with an actionable diagnostic. For an interrupted turn or a tools request, allow `alignment: null` and keep pending work. A completed Direction can recommend proceeding to Preparation. For planned work, `proceed` requests assessment. The existing short route remains available for bounded work without a planning interview.

#### When the author requests another interview

**The author can choose `next: interview` after any round, without waiting for an assessor finding.** The same choice is available when reconciling a finding. The author names the unresolved behavior, what prompted it and how different answers would change the plan. A new round can explore an implication of the previous answer even when no external facts have changed.

For example, suppose the first round produced a different reply to the queue question — “Finish jobs that are safe to repeat.” The author checks that the queue can distinguish those jobs. The first packet never explored what to do with the rest.

```yaml
alignment:
  addressed_submissions: [s17]
  next: interview
  reason: The requester distinguished repeatable jobs from other queued work.
  changes:
    - source: r1/queue
      effect: Let repeatable jobs finish. Leave the other jobs undecided.
  assumptions: []
  open:
    - decision: What happens to jobs that are unsafe to repeat?
      owner: requester
      impact: Holding them requires a resume policy. Blocking archive keeps them running.
```

The delegate prepares round two from the revised plan, prior questions and replies, and the author’s open item. Ask “If a job could charge someone twice, should archiving hold it or wait for it to finish?” Only **Hold it** opens “When you restore the workspace, should it resume automatically or wait for someone to restart it?” Leave search visibility and scheduling alone.

Save the second packet and submission separately. Return both rounds’ active evidence to the same planning author. The author updates the plan and tests and decides again. Another interview is appropriate while a consequential choice remains. If the packet repeats the same unresolved framing, send it back to the author for a different approach before contacting the person.

#### What counts as aligned?

The author should be able to explain what the person will experience, which human words or constraints support it, what changed after the interview, and why the remaining discretion is safe. Ask one counterfactual before requesting another round — **what two plausible answers would cause us to do different work?** If neither changes the outcome, the author can choose a reasonable implementation and carry on.

| Evidence | Author judgment |
| --- | --- |
| All cards answered, but the request says “without losing anything” and the design still discards queued jobs. | Resolve the contradiction. A full interview can leave the plan wrong. |
| The person finishes early after resolving the only consequential choice. | Proceed if the request and available evidence settle the rest. No minimum response count. |
| “Don’t care” about sort order. | Choose an order consistent with existing behavior. Preserve prior requirements. |
| Skip, uncertainty, or rejection of the premise. | Infer no preference. Investigate or reframe only when the unresolved distinction matters. |
| “Actually, never run queued jobs while archived.” | Revisit the queue behavior and dependent checks. Retain unrelated search choices. Ask whether to pause or cancel if the request does not settle that distinction. |
| The author proposes a different storage engine while preserving every observable promise. | Update the design and evidence. No further human turn unless the method itself was reserved. |

A later round includes the earlier question, answer and the unresolved implication or changed fact. Keep active answers until a correction supersedes them. If a correction makes an earlier choice inapplicable, retain it as history and retire dependent assumptions and tests. V1 IDs and question hashes identify exact cards. They cannot establish semantic equivalence across packets. The author checks that meaning and the delegate screens repeats before presenting.

### 6. Independently assess alignment

When the author returns `proceed` for a completed plan, the delegate dispatches the existing Preparation `assess` operation. Give the assessor the original assignment, later corrections, every relevant round’s exact questions and replies, applicable constraints and agreements, and the current plan and tests. Include the author’s explanation so the assessor can examine its claims. The assessor can inspect the original evidence even if the author omitted a reply from the explanation.

The assessor checks whether the plan would deliver what the person asked for. Look for lost requirements, invented commitments, unresolved conflicts, unsupported scope cuts and checks that still encode a discarded assumption. Combine this with the existing feasibility and evidence review in one turn.

- **Pass** when the plan and tests fit the current evidence. Bind the pass to the assessed revision and submissions. The delegate proceeds within the assignment.
- **Return a finding** when a discrepancy matters. Name the source, the conflicting behavior and its consequence. The delegate sends the finding intact to the planning author. The assessor does not prescribe a human interaction.
- **Reconcile and reassess.** The author can correct the work, cite evidence that resolves the finding, investigate, ask a direct question or request another interview. When the author again judges the plan aligned, the assessor checks the current work and resolution. A mistaken finding can be withdrawn without a document edit.

### 7. Carry the aligned plan through implementation

Store the assessed plan separately from human permission. On a pass, record `aligned_plan` with the exact [assessed files](../../recipes/adaptive3/stored-documents.yaml), author turn, alignment explanation, assessor result, relevant agreement references and feedback submission IDs. Preserve the one-pager, Design and Tests as agent working material. A short Direction without an interview uses its existing sourced handoff and known check.

Do not write `plan.status: accepted`, synthesize a human `plan.receipt`, set `accept_fully`, or treat a positive interview as an accepted candidate. Pass `aligned_plan` to implementation, verification and Outcome under `aligned/`. Stage the cited replies alongside it. Reserve `approved/` for genuine approvals in the existing route.

The recipe can check that the current files, assessment and feedback references match. The author interprets the evidence and the assessor independently checks that interpretation. A replacement plan, new answer, scope correction or changed agreement invalidates the current alignment finding until the author accounts for it. Reassess revised material without automatically re-interviewing. Keep the aligned baseline when ordinary implementation or Outcome replaces the current work packet. A defect against that baseline goes to repair. An infeasible promise returns to the planner with the evidence.

**Completion policy for the first implementation.** A direct human build gets `final_review: true` independently of the missing plan form. Set that obligation when the job takes on delivery work, so explanations, plan-only assignments and parent-requested patch returns keep their own completion contracts. A verified result gets the existing result decision. This pilot offers no implicit Take to Completion. Preserve genuine existing permissions on standard jobs. If unattended completion is wanted later, define its authority separately from planning alignment.

## Prompt changes I would make

Select the following instructions **instead of the conflicting standard passages** when the mode is Refine. Appending an exception to the end of a prompt that still says “present the plan” leaves two competing instructions. Keep shared guidance on evidence, completion and the source of human words.

### Planning author, first turn

> Your job is to develop a feasible plan that fits what the person wants. Read their request and corrections first. Describe what users will experience, what is excluded, which assumptions you made and what credible alternatives would change. Include choices you think are already settled by your design. Identify what you can learn from the code or another owner before spending the requester’s time. Give the interviewer the useful source documents. You may choose a method when the person has left it to you. Never ask them to sign off on your design.

### Planning author, after a submission

> Read the actual questions, options and replies in the supplied round. Read the source version they concern and compare it with your current plan. Which answers challenge the direction, change a behavior, settle a tradeoff or reject the question itself? Revise the affected work and checks now. Preserve the person’s wording and cite the answer behind each consequential change. Identify any remaining assumption that could surprise them.
>
> Decide what to do next. If the plan fits the request, explain why and return `proceed` for independent assessment. If a fact is missing, investigate it. If only the person can resolve a consequential choice, say how their answer would change the work. If alignment requires another interview, return `interview` now. Identify what the previous answers left open, what new choices depend on it and which decisions still stand. You can do this after any submission or assessor finding. Never turn a skip, an unasked question or a suggested option into agreement.

### Assessor

> Independently compare the plan and tests with the original assignment, corrections, actual questions and answers, and applicable constraints. Check the author’s interpretation against the evidence, including replies the author did not cite. If you find a consequential mismatch, name the source, what the plan would do and why it matters. Leave the remedy to the author. Recheck any disputed finding and withdraw it when the evidence resolves it. Pass a sound plan without asking for human confirmation.

### Delegate

> Route the author’s next step. When the author needs another interview, prepare a fresh packet, screen it for presentation and return the complete exchange to the author. When the author reports alignment on a completed plan, dispatch the assessor. Return specific findings to the author for reconciliation. Leave the independent comparison to the assessor. Honor explicit holds and permissions. Once the current plan passes, start the requested build or deliver the requested plan.

### Implementer and Outcome author

> Treat the aligned plan as the author’s current interpretation. Check disputed behavior against the request, actual replies and cell obligations. Identify a contradiction by naming the source and the behavior at risk. A proposed method or example remains flexible. If a promised outcome proves infeasible, return the finding to planning. At Outcome, describe the observed result and limitations. Never claim the requester approved the design.

## Where the current recipe needs to change

| Current dependency | Proposed implementation |
| --- | --- |
| [Delegate instructions, action schema and current work](../../recipes/adaptive3/delegate.yaml) describe Plan as the route to start work and choose completion. | Select mode-specific principles on first turn and upgrade. Show effective mode, author recommendation, outstanding submissions, latest assessment and final review obligation on every turn. Remove routine `present(plan)` from the Refine action choices. |
| [Dispatch](../../recipes/adaptive3/dispatch.yaml) uses a flat `interview`, scalar settings, `record_reply` and `record_work`. | Give Refine a separate packet reference and feedback handler. Record each round before any later model turn. Route direct planning answers through the same pending list. Keep unrelated questions out of it. Apply addressed submissions and the next interview request together. Preserve each packet and receipt by producer. |
| [Dispatch checks](../../recipes/adaptive3/dispatch-check.yaml) expect a nonempty flat list and can require a human plan receipt. | Check the selected packet and its source version before showing it. Reject routine plan presentation in Refine. For interviewed work, require the author’s current `proceed` and a matching assessor pass before implementation or plan delivery. Block stale passes, open findings, pending replies and explicit holds. Apply the same obligations to delivery requests that could start the work elsewhere. Allow research and consultation. |
| [Execute](../../recipes/adaptive3/execute.yaml) selects [prompt handoff](../../recipes/adaptive3/prompts/execute.yaml) for delegated calls and omits the initial assignment on continuing turns. | Add the alignment schema at the stage-specific schema selection. Pass the active mode and feedback paths through the delegated handoff on **every** relevant turn. Replace “approved direction” language. Keep the planning session read-only and save revised files in the outbox. |
| [Validation](../../recipes/adaptive3/validate.yaml) and [its prompts](../../recipes/adaptive3/prompts/validate.yaml) derive context from `plan.human` and `approved/`. | At Preparation, supply the original evidence, current packet and author judgment to the assessor. Bind findings or a pass to that revision and its feedback. Supply the resulting aligned baseline to later stages independently of consent. |
| [Completion checks](../../recipes/adaptive3/completion-check.yaml) can infer final review from the plan response. Dispatch can create result authority from `covered` plus `accept_fully`. | Set the result obligation explicitly. A Refine assessment alone cannot populate `accepted`. Keep the verified candidate, actual result receipt, [merge evidence](../../recipes/adaptive3/merge-receipt.yaml) and publication recovery checks intact. |
| [Loop](../../recipes/adaptive3/loop.yaml) exports the general document map. [Continuation](../../recipes/adaptive3/continue.yaml) restores job state. | Carry private round references separately from public artifacts. Give the delegate controlled access for inspection. Carry mode, pending IDs, aligned baseline and obligations through continuation. Decline an incompatible takeover before changing jobs. |

**Existing mandatory review needs an explicit boundary.** Today `require_design: true` enforces human agreement in dispatch, as the [existing cases](../../recipe-tests/adaptive3/dispatch-check.test.yaml) demonstrate. For the pilot, keep those cells on standard review and explain the conflict at configuration if Refine is requested. Do not reinterpret their setting or substitute an agent receipt. A future cell policy could require an assessed design while allowing author-determined alignment. The [hook guide](../BUILD_HOOKS_USER_GUIDE.md) currently describes approval more broadly than the live guard. Reconcile that guidance and the [principles](PRINCIPLES.md) when implementing the mode.

**Ownership.** Recipes owns the mode, artifact handoffs, prompts, guard changes and contract tests. Askme owns the pinned generator and reusable navigation. Cortex would render the interview, manage local drafts and synchronize participant-only checkpoints. JobDB owns interlude storage and its access contract. Verify the structured input and stored artifact path with c2j. Any engine changes belong there. No standalone Askme service or new c2ops selector is required by this design.

## First implementation and evidence

Start with one end-to-end planning case. Feed the archive request, draft and conflicting test to a deterministic packet fixture. Walk the real client, return typed feedback through native input, restart before the author responds, and trace the revised behavior and tests into the implementation assignment. In this case the assessor passes the revision and the next human interaction is about the result. Repeat with the ambiguous queue answer and verify that the author initiates round two before assessment. No plan approval occurs anywhere in the trace.

Then exercise the real generator with a controlled provider and compare actual questions with the fixture. Sample whether it notices the cancellation assumption without being told to look for it. Deterministic routing tests cannot establish that quality. For a live pilot, inspect premature claims of alignment, repeated questions, missed corrections, time spent answering and changes requested after implementation.

### Proposed test statements

These describe checks for future implementation. The first four target existing recipe suites. The remaining filenames are proposed.

| Expected behavior | Importance | Level and dependencies | File |
| --- | --- | --- | --- |
| A requester’s typed correction changes the plan and its checks before implementation begins, without a design approval request. | Critical | Integration · c2j | `delegate-build.test.yaml` |
| Restarting after submission delivers the same questions and answers to the planning author without asking again. | Critical | Integration · c2j, SQLite | `delegate-build.test.yaml` |
| An unanswered planning concern or an instruction to wait prevents implementation, even if the author previously reported alignment. | Critical | Integration · c2j | `dispatch-check.test.yaml` |
| A standard job requiring human agreement still rejects an agent’s claim that the plan is ready. | Critical | Integration · c2j | `dispatch-check.test.yaml` |
| After a confirmed save, switching between phone and desktop restores the same question and previous answers in either direction. | Critical | Integration · two browsers, JobDB | `refine-resume.spec.ts` |
| Leaving to research a question preserves progress. Even after two hours, the planner receives nothing until the person sends answers. | Critical | Integration · browser, c2j, simulated clock | `refine-resume.spec.ts` |
| Several edits followed by inactivity produce one checkpoint. More idle time produces no additional checkpoints or submissions. | High | Integration · browser, simulated clock | `refine-resume.spec.ts` |
| A late save from another device cannot overwrite newer answers or reopen a submitted interview. | Critical | Integration · two browsers, JobDB | `refine-resume.spec.ts` |
| Unsubmitted answer contents stay out of job stories visible to others and all agent contexts. | Critical | Integration · Cortex, JobDB | `refine-resume.spec.ts` |
| Changing a parent answer retires dependent replies and preserves answers to unrelated questions. | Critical | Integration · browser | `refine-navigation.spec.ts` |
| Early submission, a skip or a shortened packet cannot silently resolve a consequential disagreement. | Critical | Integration · c2j, scripted author | `refine-alignment.test.yaml` |
| An aligned plan alone never permits merging a result that still needs the requester’s decision. | Critical | Integration · c2j | `refine-completion.test.yaml` |
| The author can request another interview immediately after reading answers, before assessment. The next round preserves settled choices. | Critical | Integration · c2j, scripted author | `refine-rounds.test.yaml` |
| An assessor finding returns to the author for correction without automatically interrupting the requester. | Critical | Integration · c2j, scripted assessor | `refine-alignment.test.yaml` |
| The author can resolve a finding through another interview. Implementation waits for assessment of the revised plan and new replies. | Critical | Integration · c2j, scripted agents | `refine-alignment.test.yaml` |
| An earlier assessment cannot authorize implementation after the requester corrects an answer. | Critical | Integration · c2j | `refine-alignment.test.yaml` |
| New feasibility evidence reopens the affected choice without repeating settled questions. | High | Integration · c2j, scripted provider | `refine-rounds.test.yaml` |

[op]: https://github.com/colony-2/askme/blob/c240bf13642643cf790960c037d424e87958909f/ops/question-set/README.md
[packet]: https://github.com/colony-2/askme/blob/c240bf13642643cf790960c037d424e87958909f/ops/question-set/packet.py
[board]: https://github.com/colony-2/askme/blob/c240bf13642643cf790960c037d424e87958909f/packages/practice-board/README.md
[nav]: https://github.com/colony-2/askme/blob/c240bf13642643cf790960c037d424e87958909f/packages/interview-card/src/navigation.ts
[interludes]: https://github.com/colony-2/jobdb/blob/7dcb5d4118b22ac8d1863d10eea21718213062c3/docs/DESIGN-OUT-OF-BAND-JOB-COMMENTS.md
[input]: https://github.com/colony-2/c2j/blob/4633d0e1395ceb8a9b865057964adce5498a77c2/pkg/input/structured.go
