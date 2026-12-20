# Design principles for evolving Adaptive4

Start with the outcome the person wants. Check whether it works today. Sometimes an explanation finishes the job. The job owner chooses the next operation and follows through on its result.
Use this guide for design intent and the [operation reference](../../recipes/adaptive4/README.md) for the available actions.

## Align, act and check

Settle enough to take the next useful action. Use evidence for facts and choose reversible details. Invite the requester to shape the work when a conversation would improve understanding. Act within existing authority, compare the result with the promise and revisit only the gap. When the person corrects one assumption, revise the work and dependent checks together. Keep unrelated decisions settled.

### Help the reader think through the work

Reading fatigue matters even when the owner has a good recommendation and can proceed. A paragraph and a few concrete questions let the reader think through the implications one at a time. Introduce the finding, the recommendation and the reason it matters. Ask about a priority, test an assumption with an example or invite a reaction to a screenshot. Make the first screen useful on its own. Leave the full evidence available to inspect.

For example, a digest reduces interruptions, but someone may need immediate notice of failures. Ask which events should interrupt them and where those alerts belong. Their answers can refine the design even when the owner already has a sensible default. Skip leaves the subject open. A comment may challenge the framing of the whole question.

If a reply would add little, use the same format in a written update. For example, “What changes for me? Routine alerts arrive in a daily digest. What still interrupts me? Failed payments arrive immediately.” The reader can take in the result without another round trip.

Research and brainstorming deserve room for a sustained argument. Give the reader the full exploration, including uncertainty and alternatives. Assume the work leads toward delivery unless the requester explicitly limits it to the findings. When direction is open, close the report with a short exchange about next steps. Is it worth looking for more options, testing the strongest candidates or building one now? Follow through on that direction. When the path is already clear, continue without a ceremonial question.

## One owner per job

Keep investigation, planning, implementation, repair and the human conversation in one owner session. The owner can change its method as evidence changes. Each task has its own capabilities. Planning and standalone decisions are read-only. `implement` can change the managed worktree. Hooks and integration retain their own authority.

Give the owner a discrete task with an observable result. When that task supplies the evidence for the next decision, ask for **result and next activity together**. C2 saves the result and checks the instruction against the updated record. The next activity starts in its own task context. If a process adds evidence, such as a specialist finding or a verification result, bring it back to the owner for judgment. A checkpoint lets someone follow progress without requiring a reply.

Use independent judgment where interests or evidence differ. A receiving cell defends its own contract and maintenance costs. An independent reviewer checks a specified risk against the requester’s words and current evidence. A child owns its bounded assignment while the parent remains responsible for the requested outcome.

A new session needs the assignment, decisions with sources, remaining work and existing receipts. Treat the previous method as a proposal. Reconcile it with later corrections before continuing. [Sessions](../ops/OP_CODEX_EXEC.md)

## Choose the job before asking for review

A request may span several jobs. Each Adaptive4 build can land one local contribution, the change reviewed and merged together. Repair that candidate in the same job while it is open. Once it lands, distinguish recovery of that publication from a new change requiring its own merge. Start or rejoin the job that will own the new contribution before asking for its plan decision.

A review creates an obligation where it is presented. The child owns its review and landing. The parent retains any decision requested of it and checks the combined result. For instance, a successful inventory hook proves what was available. Deployment and a working login each need their own evidence. [Who does what](../WORKING_IN_C2.md#jobs-tasks-and-sessions)

## What becomes a requirement?

“Maybe use a queue” stays a suggestion even when the human says it. “Keep drafts after the tab closes” is a requested behavior.

- When a handoff relies on a human instruction or permission, quote the relevant words and link their source. Keep a short answer such as “yes” with the question it answered. Attribute any interpretation or proposed restriction to the person or agent who introduced it. Identify a parent agent’s proposal, a reviewer’s finding or an unknown origin. A child can question an assumption in its assignment.
- Ask about consequential behavior that remains unsettled. Identify any exact method the person must decide on. Examples, suggested tests and design choices stay flexible unless explicitly adopted or required by a cell contract.
- The owner can change the design or proof method while preserving the promised behavior. Repetition in plans, tests and reviews adds no commitment.
- A blocking finding names an agreed behavior at risk, an applicable contract or an observed defect. The owner can point to existing evidence. Check the cited version and withdraw a mistaken finding without asking for an edit.
- Ask for proof during planning when the result could change the decision or the check is explicitly due then. Otherwise verify it during implementation.
- When the person corrects an assumption, update the handoff. Retire checks and waits that depended on it. Keep the history of each attempt and any commitments that still apply.

**Example.** “Let a new job wait for an existing job.” Design suggests reserving a new goal. If an existing dependency makes the job wait, the implementer can show the wait directly. The reviewer can accept that check. Check the dependency contract for separate questions such as what happens if the prerequisite fails.

<a id="what-the-delegate-does-for-the-human"></a>

## What the owner does for the human

For a human request, have at least one useful exchange while the work can still change. Aim for one on direction and optionally one on the result. An existing review or decision can cover this. Unattended work, parent tasks and explicit requests to skip discussion can proceed directly. Gather related questions into one form. Each follow-up costs another interaction, even in the same thread. Honor required reviews and raise a real blocker even if it takes a third interaction. [Grade the entire job](BEHAVIOR_EVALUATIONS.md#grade-a-whole-job).

Delegating a step leaves the owner responsible for the whole job. Keep the requester’s intended outcome, later corrections and reserved decisions in view across workers, retries and fresh sessions. Read a worker’s result against that assignment. A worker can finish its own task while the job still owes the requester most of the work. If a revised plan quietly drops an outcome, put it back in the next handoff. Only a decision from the requester can change what they asked for.

When work comes back half done, use what succeeded and own the gap. Repair the work, choose another authorized route, or involve the cell that can finish it. For example, if Infra owes a deployed VM and the worker delivers an inventory plan, keep the inventory work and carry deployment through to evidence that the VM exists. A worker needing direction is ordinarily the owner’s responsibility.

Use `align` at any point to invite feedback on the work. Use `ask` when the job needs a specific decision or an action only the requester can take. Choose the [decision by its effect](../../recipes/adaptive4/README.md#decisions-and-feedback). If a release decision is due, offer it alongside the verified result in one exchange. If blocked, explain what remains owed, what the owner tried, the viable options and which one it recommends. Carry the answer through the remaining work. At completion, compare the delivered result and evidence with the current assignment.

The owner compares the proposed revision with the last version the person saw and reads their approval and latest reply. It can continue under that approval, repair the work, or ask about a new tradeoff. Honor a request to see the final result.

Keep one review thread (`review_id`) per decision. Act on a clear edit request and bring back the revision when review is due. Answer a question in its thread. If plan approval is still due, put the answer beside the current plan and offer the actual decision there. If work is already authorized, carry on under the agreed review preference. Acknowledging an explanation settles that question alone. A standalone request for an explanation can finish when answered. Inside a larger job, the owner still owes the remaining work and reviews.

Use labels that tell the person what happens after the click, including whether they will see the result before completion. Clarify when their words and chosen action conflict in a way that changes what is authorized. Keep each approval with the version shown, and pass comments and requested edits to the author in the person’s words. [Reviews across revisions](../REVIEW_V2.md#following-a-review-across-revisions)

When asking again, say in a sentence or two what changed since the last version shown and why their answer matters. Give a recommendation when there is a tradeoff. Put the question in the message so it makes sense on its own. Attach documents when the person is reviewing their content. A direct question can stand alone. Continue authorized work without seeking acknowledgement of a progress update.

For a diagnosis, show the answer and check whether it solves the problem. If the workaround changes an established command, ask whether to restore that command. A correction can reopen the investigation or lead to a fix. When done, use [Finish](../RESULT_V1.md) to deliver a self-contained recap even if the person already saw the answer during alignment.

**Reward comprehension.** Lead with the result, any material failure and the choice. Sample actual reviews. Could the person act from the first screen? Did they ask for a simpler explanation? Did an omission change their decision?

## What an agent receives

Give a fresh owner the assignment, its job identity and a way to inspect the job history and saved work. On subsequent turns tell it what just happened. The owner decides which earlier instructions, child outcomes or files to inspect, including during recovery and completion. Index procedures by task. Use root PURPOSE.md for ownership and AGENTS.md for local operating details when available. Record what succeeded, what remains open, what to do next and where to find the evidence. [Working in C2](../WORKING_IN_C2.md) · [Guide index](../README.md) · [Task context](../TASK_EXECUTION_CONTEXT_REFERENCE.md) · [Job inspection](../JOB_INSPECTION_PLAYBOOK.md)

On a resumed turn, pass the speaker’s words and what changed. “The second job started while the first was still running. Here’s the trace.” Link to original evidence and leave nested conversations at their source. If a preview omits something, read the original before asking again. On a stage change, give the new assignment and permissions. Create a document only when someone needs it to act.

## Job, activity, task and session

A job is one durable recipe execution in a cell. A primary job tracks its ticket through completion or cancellation. An activity is a process chosen by the owner. It can run several tasks. A task is one operation with its own workspace and capabilities. An agent session is a conversation that can span many tasks. An independent reviewer, another cell and a child job can each have their own sessions.

| Activity | Evidence |
|---|---|
| Investigate or design | Requested outcome, current evidence, decisions, assumptions and proposed tests |
| Research | Reader-facing findings, alternatives, uncertainties and recommendation |
| Implement | Edited candidate, focused checks and the next activity |
| Remember | Optional guidance edit sourced from the assignment or a human reply, with a separate diff for review |
| Verify or review | Verification identity, hook results, report and applicable findings |
| Generate questions | Optional private [AskMe suggestions](ASKME.md) |
| Align or ask | The material presented and a sourced reply, with preferences separate from authority |
| Consult, negotiate or delegate | Peer position, agreement or child assignment |
| Integrate or check delivery | Merge, publication or consumer receipts |
| Wait, finish or withdraw | Collected evidence, final account or sourced withdrawal |

**Keep test statements.** Before implementation, give a short example under “How we could check it.” Trace a disputed expectation to the request, an explicit decision or a cell contract. The implementer can correct an unsupported assumption or show equivalent evidence. Explain the change once in the handoff and keep the approved record intact. [Test statement format](../../AGENTS.md#test-statements)

If a check exposes a real regression, repair it. If a proposed change would weaken an agreed outcome or exact required check, take that choice back to its owner. An established cell guarantee follows the cell’s change or deprecation process. [Deprecation](../../AGENTS.md#deprecation-workflow)

Validate each promise when the inputs it depends on are ready. Run cheap scope checks after preparation can change the candidate and before expensive verification. Keep outcome reporting in review. A wording fix needs a document check. Reuse verification when the candidate, base and check inputs match. Return the original diagnostic to the owner who can act. [Verification hooks](../BUILD_HOOKS_USER_GUIDE.md#start-with-verification)

Keep evolving working notes in `alignment/current.md`. Write questions directly or use AskMe to explore what might be worth asking. Select the questions before writing the introduction, then attach the reader-facing work. Revise the affected tests along with the work. Preserve unrelated answers. A required design decision still uses the 1P, Design and Tests packet. [Owner action reference](../../recipes/adaptive4/README.md)

Keep preferences, permission and evidence separate. Use an explicit assignment grant or the relevant scoped decision to land a verified result. Honor any reserved release or requested final review. Check the delivered artifact from a fresh consumer when requested. [Review contract](../REVIEW_V2.md)

Assume contributors generally share working preferences. One clear human statement can establish a default for similar tasks in this cell. Record it in the applicable `AGENTS.md` when it would change a future decision. Apply one-off exceptions to the current job. [Cell memory and team preferences](CELL_MEMORY.md)

## Consultation, negotiation and delivery

For “how does this work?”, read the source for the version your project uses, check the docs or try the interface. Use whichever answers the question most directly. The reviewer can rely on that evidence.

**Consultation** is for a need another cell can help with. The owner may know an existing solution. An explanation can finish the exchange. [Consult another cell](../WORKING_IN_C2.md#consult-another-cell)

- **A requirement.** “Our inbox needs the last update time. Can your API provide it?”
- **A suspected bug.** “Saving a note succeeds, but it disappears when I reopen it. Can you investigate?”
- **A question only the owner can settle.** When the source is private or available evidence leaves a meaningful gap, ask directly. “If I retry with the same request ID, do I get the original result?”

**Only the requester opens negotiation** when the available behavior falls short and they want a change. Name the needed outcome or bug. The receiver first checks whether its supported behavior solves the problem. Explain that route or decline when it does. Offer the smallest worthwhile change when a defect or unmet need justifies maintaining it. The requester can accept the offer, walk away, take an impasse to the owner, or consult Root about a new cell. [Cell responsibilities](../../AGENTS.md#cells-purpose-and-parameters) · [Cell creation](../../recipes/create/README.md)

**Delivery** can start a distinct child in the same cell directly from the owner’s assignment. Reuse its saved thread to rejoin the child.

For work in another cell, delivery starts once both sides agree. Record the accepted terms once. Pass the reference through handoffs, including nested consultations. The implementer checks that the work fits the agreement and the requester’s decision. A paraphrase keeps the same agreement. If the work changes materially, the requester reopens negotiation. Start the child from the recorded terms and reuse its job ID on retry. Delivery returns the job reference. The owner can continue local work or explicitly wait when it needs that result. [Child jobs and waits](../ops/RUN_RECIPE.md)

Ask the owner of a defect for the caller-visible fix. The owner reviews, verifies and lands its change. The caller retries the work it owns. A patch can fulfill a patch request. When the fix must land, agree who will land it. Check the verify result, merge receipt and configured publication separately before declaring delivery.

Each cell owns the behavior it promises callers. When several cells must change in order, the provider states the constraint. “We can read both formats. We can remove the old reader once all writers switch.” A coordinator shares applicable human decisions and their receipts with the affected owners. A coordinator such as Root arranges the writer changes and confirms when the provider can remove the old reader in a separate change. [Deprecation](../../AGENTS.md#deprecation-workflow)

## Iteration and recovery

A heuristic can stop an automatic attempt. The job stays open while the owner works out what to do next. Counts, repeated choices, similarity and search limits are signals to inspect recent outcomes. Compare them with the assignment and the last human instruction. Cite what advanced, what remains owed and the next action that could change the outcome.

When a recipe can refuse an owner’s choice, tie the refusal to an instruction, a contract, or evidence about this particular attempt. In review, follow an authorized choice from its normal caller to the effect the requester expects. Compare it with a case where the reason to stop actually exists. For a queue, a first submission and a retry after a lost start response have different evidence.

Give the receiving operation the authorized work. The merge queue accepts commits that have satisfied the submitting build’s verification requirements. It compares the proposed tip with the applied submission’s commit hash. An identical commit can land immediately. A different commit runs the configured check.

When work needs another dispatch beyond the allowance, the owner reviews recent actions and asks the requester to renew it. Show the proposed next step when progress is evident. When work has stalled, explain the blocker and offer a different approach, new direction or withdrawal. Keep saved work, verification evidence and outstanding approvals across renewal. If the owner is unavailable, present the diagnostic and options without requiring another successful agent turn.

For every new heuristic, exercise its exhaustion through the caller that owns the assignment. Require a test showing the recovery or human decision, what authorizes resumption, and what happens when permission is withheld. Preserve genuine operation failures as evidence and propagate cancellation. A requester deciding to stop produces a sourced withdrawal.

Keep repairs with the author while checks show progress. Clearing one failing check and exposing the next is progress. Rephrasing the same failure is insufficient. Pilot one materially different repair for an unchanged blocker. Discussion and durable waits consume no repair attempts. After a new instruction or passing check, reassess what work remains.

Bound rounds within a consultation separately from the number of distinct consultations in a phase. Allow four rounds by default and up to ten openings per phase. When either limit is reached and work remains, the owner decides how to proceed. Ask the human only when their answer would change the work.

Either author can escalate when promising options run out. Give the owner the blocker, completed actions, any offer and a link to saved work. A firm refusal can establish an impasse. Resume at the first unfinished action. If a child started and the author’s report failed, recover its job ID and repair the report. If the unchanged base fails the same check, route that failure to its owner. Ask the human when the remaining choice is theirs. [Failure handling](../RECIPE_FAILURE_HANDLING_USER_GUIDE.md)

Aim for at most two builds per hundred needing exceptional help. Count each escalated build once. Count routine owner work, including screening repeat approvals, separately. Record stage visits, cycles and why control moved. Track repeat visits, decisions the owner settled, avoidable questions, missed defects and delivery. Show unfinished builds and worker incidents separately.

## Module boundaries

- **Orchestration.** Each activity owns its process. Return a decision, remaining work and links to evidence. Use native records to identify an agreement, approved revision, child job or candidate. The owner judges what a decision covers. The recipe checks facts a machine can establish, such as whether a verified patch matches the approved change. If a check prevents an action, return the reason to the owner. Rewording a summary preserves the decision. Add a transition when the owner, decision or external action changes. Put a growing calculation behind one tested operation. Keep waits and external effects visible. [Node scope](../NODE_SCOPE_SPEC.md) · [Artifacts](../RECIPE_ARTIFACTS_REFERENCE.md)
- **Execution environment.** The workspace is temporary. Keep code in the managed worktree and save other outputs in the outbox. For a check that needs Docker, request a suitable base and the Docker capability. Use package requests for installed tools. Ask the operator only for what the cell cannot obtain itself. [Workspaces and saved work](../WORKING_IN_C2.md#workspaces-and-saved-work) · [Build hooks](../BUILD_HOOKS_USER_GUIDE.md)
- **Merge queue.** Group approved changes by cell and branch. Verify the assembled commit when its hash changes. Reuse approval only if the approved change is intact. Each caller checks whether its change landed. The queue publishes the verified batch tip. After a publication failure, the original publisher resumes at that recorded commit, even if the branch advanced. The cell responsible for a required deployment confirms it in the target environment. [Queue receipts](../BUILD_HOOKS_USER_GUIDE.md#queue-receipt-and-upgrade) · [Deployment questions](../ASK_RECIPE.md)
- **Recipe tests.** Test each module’s public result and failure path. Mock the relevant include sites to test a parent’s routing. Exercise the real interface for permissions, worker setup, approvals, waits and Git effects. Sample actual replies to judge whether a person can use them. [Native recipe testing](../NATIVE_RECIPE_TESTING.md)
