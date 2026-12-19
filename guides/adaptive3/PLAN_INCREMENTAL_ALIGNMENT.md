# Adaptive3 implementation plan — Work, Engage, Lifecycle

**Initial implementation · 18 December 2026**

The [operation reference](DELEGATE_ORCHESTRATION.md) describes the implemented contract. The [evaluation notes](BEHAVIOR_EVALUATIONS.md) distinguish runtime checks from sampled behavior. This document retains the original plan and follow-up proposals. The first release stores alignment revisions and interview context in native task outputs. The caller can supply branch-specific authority and reserve release explicitly.

Give one job owner ten actions across three groups. Make substantial work visible as discrete tasks in the job story. Let people steer through concrete choices as the work develops. A person should be able to direct a job without reading a design packet or accepting the entire result in one click.

Change Adaptive3 in place. Use Git revisions to compare behavior. [Incremental alignment](INCREMENTAL_ALIGNMENT.md) explains the reasoning. This plan updates the [owner model](OWNER_MODEL.md) and replaces the separate planning roles and opt-in workflow proposed in [Refine alignment](REFINE_ALIGNMENT.md). Keep its interview, provenance and draft-handling work.

**First release** — Use the [existing AskMe op](#first-release-with-the-current-op) unchanged. Recipes handles the interview across native forms. The [AskMe enhancements](../FEATURE_REQUEST_ASKME_REFINE.md) and richer client can follow independently.

## What a job should look like

Suppose the requester says “Build and ship workspace archiving without losing anything. Show me the screen before it ships.” Assume cell policy permits delivery under that request. The job story could read as follows.

| Task | Result visible in the story |
| --- | --- |
| Work · Align | The proposal retains workspace data. A draft test still expects queued exports to be cancelled. |
| Engage · Ask | AskMe found the cancellation assumption. The person chose search-only visibility and wrote “Finish jobs that are safe to repeat.” |
| Engage · Consult | Billing confirmed that repeating a queued charge could bill twice. |
| Engage · Ask | “Should we hold those charges for manual release or delay archiving until they finish?” The person chose to hold them. |
| Work · Align | Revised the queue behavior and tests. Search stays settled. Screen review remains due. |
| Work · Act | Implemented archiving and captured the resulting screen. |
| Work · Check | Verified preservation, no duplicate charges and no replay on restore. The screenshot shows a dense list. |
| Engage · Ask | “Here’s the screen you wanted to see. Keep the compact rows or show full names?” The person chose full names. |
| Work · Act | Changed the row layout and refreshed the screenshot. |
| Work · Check | Verified full names on the revised candidate and rechecked affected behavior. |
| Work · Act | Integrated the verified change under the job’s existing authority. Recorded merge and publication separately. |
| Lifecycle · Finish | Reported the behavior, evidence and any remaining limits. |

“Show me before shipping” requires showing the work. “Wait for me to say ship” reserves the release decision. In the second case, keep that hold until the person answers the release question. A layout choice alone cannot release it.

## 1. Give the owner a smaller action contract

Replace the flat operation menu in [delegate.yaml](../../recipes/adaptive3/delegate.yaml). Let the action imply the group. Show the group in the story so the owner never needs to encode it twice. On each read-only decision turn, select one action. Use a short public activity, the subject, a purpose and only the fields that action needs.

| Group | Action | Owner chooses | Framework handles |
| --- | --- | --- | --- |
| Work | Align | Resolve a discrepancy, frame a proposal or revise the current understanding | Read-only workspace, applicable research and design guidance, stored revision |
| Work | Act | Produce an answer, experiment, edit, repair or explicitly land a named candidate | Permissions for that effect, Git persistence, integration and configured publication |
| Work | Check | Name a proposal, candidate, outcome or delivered version and the risk to examine | Relevant document checks, verification, specialists, independent review or consumer check |
| Engage | Ask | Give an answer, ask one question, request an interview or resolve a specific hold | Preparation, presentation, native input, revision and receipt |
| Engage | Consult | Get evidence or advice from another cell | Independent peer context and recorded exchange |
| Engage | Negotiate | Establish what another cell is willing to change | Counteroffers, refusals and recorded agreement |
| Engage | Delegate | Assign a separate result or rejoin an existing assignment | Existing Deliver machinery, selected evidence and exact job ID |
| Lifecycle | Wait | Collect a specific job when its result is needed | Durable wait, terminal status, evidence and diagnostics |
| Lifecycle | Finish | Account for the assignment and select the result to return | Completion checks and the correct answer, patch or landing receipts |
| Lifecycle | Withdraw | Cite the requester’s withdrawal of this assignment | Source and scope checks, then termination |

Keep the existing delegate node as the owner decision point. Reserve “Delegate” in user-facing history for assigning work to another job.

Make Align, Act and Check separately selectable and inspectable. Skip unnecessary tasks. A bounded repair can start with Act. A direct answer can go through Ask. A failed check can return directly to Act. Avoid a mandatory three-task cycle or an Align call just to acknowledge each reply.

Give each action a named dispatch occurrence. Link it to its native operation tasks in the story using existing producer references. Record the subject and revision, what changed, relevant producer references, remaining gap and next decision when known. Keep child tasks such as generation, verification and publication visible beneath the action. A session is the conversation that can persist across these tasks. Resume the same owner after an independent call.

### Keep execution boundaries explicit

- **Align** absorbs Direction and Preparation. Run required early consultations and research before relying on their conclusions. Preserve required design and test guidance. **Act** can write an explanation or result artifact without Git authority. Editing the candidate and landing it are distinct effects. Landing always needs an explicit selection.
- **Check** absorbs Assess, Verify and Check delivery. Resolve the subject from a stored reference. Never guess which job or version to check. Reject a missing child landing. A proposal check cannot certify a candidate, and a merge cannot certify a live effect.
- Configuration runs at entry. Expose retry, tool provisioning and recovery on the affected task when applicable. Bind publication recovery to the original attempt. Keep package decisions, allowance renewal and recipe upgrades as named decisions with their existing safeguards. Do not turn a clarification into renewal or a retry into a second deployment.
- One build still lands at most one local contribution. Delegate the next merge before soliciting decisions about its implementation. The parent keeps the overall outcome and any separate decision owed there. Consult before negotiating when supported behavior might already suffice. A peer can decline.

## 2. Give Align an evolving document

Store a short Markdown artifact at `alignment/current.md` when a consequential assumption, handoff or interview needs it. The name resolves to the latest stored version. Each producing task retains its immutable copy. Reuse the existing proposal, checks, screenshots and measurements by reference. A simple answer needs no document.

Example after the first interview:

> - **Outcome** — Archive a workspace without losing data or work.
> - **Settled** — Search only. “Finish jobs that are safe to repeat.” See submission 12 and its questions.
> - **Changed** — Removed the cancellation assumption from the proposed behavior and tests.
> - **Open** — Billing reports duplicate-charge risk. Hold affected jobs or delay archiving?
> - **Next action** — Ask about charges. Work on search can continue independently.
> - **Evidence and limits** — Check restoration and duplicate prevention. Show the screen before shipping.

Use the sections that help. Include alternatives, code/test/doc estimates or measured changes when they affect a decision. Explain the user consequence of added cost. Keep technical rationale concise. Preserve the distinction between the requester’s words, peer commitments, observed facts and the owner’s proposal.

Bind each revision to its producer, source artifacts and relevant submission IDs. Let the owner update affected sections and dependent test statements together. Preserve unrelated choices. A later answer can supersede a decision without erasing history. A new check can reveal an issue at any time. Carry the current reference, outstanding obligations and evidence through restart and upgrade. Resolve full text on demand.

For example, the job may keep these files at different producers. Resolve their exact versions before each interview.

| Material | Update rule | Who sees it |
| --- | --- | --- |
| `alignment/current.md` | Align revises the account when a meaningful conclusion changes. | Owner, selected reviewers and the generator when selected |
| Existing tests, designs, images and measurements | Act and Check retain originals. Reference the relevant revision or a sourced excerpt. | Only consumers selected for the task |
| `refine/<round>/sources.json` | Freeze producer references, document aliases and relevant answer references once per round. | Recipes and authorized inspection |
| `documents.json` and `round-context.json` | Package the selected Markdown for one invocation. Retain structured context in Recipes until the op accepts it. | AskMe and its authorized provider |
| Frozen packet and native reply | Keep the original question versions and receipt. Review a correction as a later event. | Participant sees eligible cards. Owner receives submitted evidence. |

Keep private inputs and diagnostics out of general job outputs, parent handoffs and public logs. Share a selected exchange only when its scope and audience allow it.

Replace routine 1P, Design and Outcome duplication with this document and selected evidence. Retain Markdown test statements before implementation, explicit checks, contractual documents and any deliverable the person requested. Generate the existing three-file packet only where the consuming contract still requires it. Update packet validators and readers together.

## 3. Make AskMe one way to Ask

Start with the question “Which plausible answers would lead to different work?” Inspect facts, choose routine methods locally and use a direct question for one material choice. Use AskMe when exploring the material independently could uncover missed assumptions or several related choices. The owner can request it during planning, implementation, demonstration or delivery.

### First release with the current op

Pin [ops/question-set at 4c33130](https://github.com/colony-2/askme/tree/4c33130f7f2eefc5ffa2e31a1ebd05266eff085e/ops/question-set). Use its stored-document input and V1 packet. The proposed `choice_policy` and `round_context_file` inputs are follow-up work. The initial Recipes adapter needs no AskMe API change or new Cortex control.

1. **Freeze inputs.** Select the alignment document and evidence, including checks that might hide assumptions. Resolve exact producer versions. Pack simple named Markdown files as a stored `documents_file`. Include the actual prior questions and submissions, what changed and the owner’s interpretation as clearly separate sections or files. Keep raw references private. Check the op’s document limits and authorized provider access. Surface missing or oversized material. Attach screenshots to the human review and give a text-only generator a description.
2. **Generate once per round.** Begin with shallow exploration and a measured request budget. Store the graph, IDs, versions, audit status and stop reason. Inspect even a successful packet for budget limits, repetition, unsupported controls and important omissions. Empty or partial results establish no agreement. Ask directly if generation fails or the remaining question is simple.
3. **Use the existing form.** Adapt V1 cards into question text and two or three substantive labels. Keep Other and Skip as host controls. The three-choice restriction lives in Adaptive3’s current question generator. The underlying review form can display either count. Preserve the mapping from each presented field and option to the original IDs. Keep the existing form limit of eight questions per batch.
4. **Walk the graph in Recipes.** Present only unanswered questions whose prerequisites all match active answers. Submit one batch, then compute the next eligible batch from the saved packet. This costs another form submission per dependent layer, with no new generation call. No branch can depend on an inferred preference. Skip and write-ins never stand in for `not_sure`, `dont_care` or `none_fit`. Flag unsupported paths for the owner to consider directly. If an answer changes, retire now-ineligible descendants and preserve independent answers.
5. **Resume and reconcile.** Record each submitted form, visible choices, actual selections, write-ins, skips, actor and receipt before advancing. Bind replies to the frozen packet. Apply each submission once, even after restart. Send unexpected text or a rejected premise back to the owner. A new fact or correction can warrant another generation round with revised Markdown. The owner checks for repeats and explains any reopened choice.

**Example.** In the alerts fixture the first form asks about frequency and retention. “Right away” makes channel eligible. “Daily digest” makes digest timing eligible instead. Skip or Other opens neither. A later answer of “Push notification” can unlock quiet hours only if “Right away” is still active.

### Evidence and remaining checks

On 18 December 2026 the three [AskMe integration cases](https://github.com/colony-2/askme/blob/4c33130f7f2eefc5ffa2e31a1ebd05266eff085e/tests/integration/ask-op-local.test.yaml) passed in embedded c2j with the project’s synthetic HTTPS provider. The budget-stop case also passed using the external Git selector. The audited fixture returned six questions, five with two options and one requiring the reserved `not_sure` outcome. A scratch Recipes adapter passed four form cases covering the first two levels of the example above. The repository now also tests a complete owner loop, correction and resumed packet handling. A combined compatibility test used the pinned op with synthetic HTTPS responses and three native forms. Confirm production worker access, tenant model and key, latency, cost and question quality before relying on live generation.

### Follow-up work

- **AskMe** — Add optional host constraints, structured round context and better diagnostics for omitted topics. Keep owner focus separate from submitted evidence. Adopt the [feature request](../FEATURE_REQUEST_ASKME_REFINE.md) only after verifying a compatible pin. The owner still decides what to ask and whether to proceed.
- **Cortex and JobDB** — Use the [existing interview card and navigation helpers](https://github.com/colony-2/askme/tree/4c33130f7f2eefc5ffa2e31a1ebd05266eff085e/packages/interview-card) to walk eligible branches locally and submit once. Add private resumable drafts, explicit Skip handling and server-side validation of the submitted path. A draft is invisible to the owner. This work can proceed independently of generator enhancements.

## 4. Replace blanket approval with scoped decisions

Separate three questions in the implementation. **What does the person want? What may this job do? What has been demonstrated?** A preference updates the first. A verified result updates the third. Neither grants authority.

| Situation | Required behavior |
| --- | --- |
| Existing assignment and policy cover the next action | Proceed when evidence supports it. No routine “approve this plan” or “accept everything” turn. |
| Extra work changes cost or scope materially | Explain the gain and cost. Ask which tradeoff to make, such as deferring offline support. Carry any expressly deferred issue into the result. |
| Explicit hold, mandated design review, tool grant or live effect outside current authority | Ask about that precise action with consequences and applicable version. Keep independent work moving. Enforce the hold on child assignments too. |
| Evidence or a revision changes the stakes | Recheck affected promises and authority. Reopen only the decision whose scope changed. |
| Outcome demonstrated and obligations satisfied | Finish with evidence and limits. Preserve the separate contracts for explanations, plan-only work, patches and deployed outcomes. |

Implement authority checks **before** removing the existing acceptance gates. Today the dispatcher records plan and result acceptance, the completion check inspects a human result receipt, and recovery reads the original acceptance producer. Replace those dependencies together. Use a recipe-produced record naming the allowed effect, its scope, the source of authority and any unresolved hold. Keep the verified candidate and evidence references alongside it. The owner may propose the next effect. The recipe checks the source and scope again at dispatch.

Trace each effect to the original authorized assignment, applicable policy or explicit human receipt. Bind landing evidence to the repository, target, verified contribution and patch. Recheck at integration, queue recovery and publication recovery. If authority is ambiguous, ask narrowly. Never manufacture a human acceptance or infer a grant from silence, a skipped card, a reviewer pass or an owner note.

Keep existing human review requirements and saved promises effective until explicitly changed by their owner. Old jobs retain their pinned behavior. An upgrade must carry real receipts and outstanding holds or decline the incompatible transition. Test recovery using the original producer and exact landed content under either contract.

## 5. Implementation order and ownership

Build one replacement in Adaptive3. These are dependency steps within the change. Use the current pinned op and deterministic packet fixtures for the Recipes path.

| Order | Deliverable | Where to change it | Evidence before moving on |
| --- | --- | --- | --- |
| 1 | Freeze representative traces and define the ten actions | [Owner schema](../../recipes/adaptive3/delegate.yaml), [loop](../../recipes/adaptive3/loop.yaml), [dispatcher](../../recipes/adaptive3/dispatch.yaml), [statements](../../recipe-tests/adaptive3/statements.md) | Map every current action, including retry, upgrade and withdrawal. Compare the same assignments against the previous Git revision. |
| 2 | Run Work tasks with one owner and stored alignment revisions | [Execution](../../recipes/adaptive3/execute.yaml), [prompts](../../recipes/adaptive3/prompts/execute.yaml), [validation](../../recipes/adaptive3/validate.yaml), [stored documents](../../recipes/adaptive3/stored-documents.yaml) | A small repair skips planning. A revised plan carries sourced decisions and tests through a fresh session. Research and specialist checks still run where required. |
| 3 | Route Engage and Lifecycle through scoped decisions | [Dispatch checks](../../recipes/adaptive3/dispatch-check.yaml), [completion](../../recipes/adaptive3/completion-check.yaml), [continuation](../../recipes/adaptive3/continue.yaml), [merge receipts](../../recipes/adaptive3/merge-receipt.yaml), [recovery](../../recipes/adaptive3/recover-publication.yaml) | Demonstrate permitted completion and refusal of an unauthorized effect, including retry, upgrade and child delivery. Then remove routine approval prompts and dependencies. |
| 4 | Connect Ask to generated packets and submitted evidence | [Interview preparation](../../recipes/adaptive3/prepare-interview.yaml), [presentation](../../recipes/adaptive3/delegate-present.yaml), [review contract](../REVIEW_V2.md), [reply](../../recipes/adaptive3/review-reply.yaml) | Walk the archive example through native input, restart after submission and apply the correction once. Verify the pinned op and the existing native form against the same fixture. |
| 5 | Replace obsolete guidance and validate the complete path | [Principles](PRINCIPLES.md), [owner reference](DELEGATE_ORCHESTRATION.md), [working guide](../WORKING_IN_C2.md), [test guide](../../recipe-tests/adaptive3/README.md) | Inspect the story, the actual human screens and the delivered result. Remove redundant instructions and internal routes after their callers move. |

Recipes owns the workflow, evidence selection, adapters and tests. AskMe owns generation and graph validity. Recipes owns initial navigation and unsupported-branch diagnostics. Cortex owns richer card rendering and local navigation later. Agree on participant-only draft storage with JobDB in that follow-up. Verify native input, artifact access and story representation with c2j. Refer any missing runtime capability to its owner. No new agent persona or persistent AskMe service is needed.

### Acceptance tests to write first

All rows are integration tests. Recipe suites live under [recipe-tests/adaptive3](../../recipe-tests/adaptive3/). The browser test belongs to Cortex.

| Behavior | Priority | File and dependencies |
| --- | --- | --- |
| One owner resumes across Align, Act and Check. The story exposes each task, subject, producer and result. | Critical | `delegate-build.test.yaml` · c2j |
| A small fix reaches verification without a planning packet. A mandatory design decision still blocks the same edit. | Critical | `dispatch-check.test.yaml` · c2j |
| An interview correction updates affected behavior and tests once after restart. Unrelated answers survive. | Critical | `interview-handoff.test.yaml` · c2j |
| Two-choice cards work. Only eligible follow-ups appear. Unsupported branches and budget limits remain visible to the owner. | High | `askme-packet.test.yaml` (new) · c2j and AskMe fixtures |
| Changing an earlier answer retires dependent replies. A private draft, skipped card or unseen branch cannot become a preference. | Critical | `refine-client.spec.ts` (follow-up, Cortex) · browser and draft storage |
| A screenshot preference cannot release an explicit shipping hold. A scoped release decision covers only its named effect. | Critical | `review-thread.test.yaml` · c2j |
| An authorized build finishes without a blanket vote. A child job or fresh session cannot bypass a reserved decision. | Critical | `job-boundaries.test.yaml`, `continue.test.yaml` · c2j |
| Recovery reuses a proven landing. A different candidate or target cannot inherit its authority. | Critical | `merge-receipt.test.yaml` · c2j and Git |

Run focused suites with `c2j test run --file recipe-tests/adaptive3/<suite>.test.yaml`, then the repository verify hook. Separately sample owner and generator behavior from the same frozen cases. Hide the cancellation defect in a test, leave the owner’s focus on search, and see whether AskMe finds the risk. Compare repeated questions, missed decisions, time waiting on people and verified outcomes. Report scripted routing and sampled judgment separately.
