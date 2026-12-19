# Incremental alignment in Adaptive3

**What would we do differently if we knew the answer?** Use that question to decide how much to settle now. A team can agree to preserve queued work before it knows how the scheduler represents a pause. It can prototype an interaction while a separate decision about deployment stays with the requester.

## One owner, three recurring decisions

| Decision | What the owner does | When to move on |
| --- | --- | --- |
| **Align** | State the next observable result and the assumption most likely to make it wrong. Check earlier decisions. Resolve missing facts from evidence and bring material choices to whoever owns them. | The next action makes sense across the remaining uncertainty, or it will resolve that uncertainty safely. |
| **Act** | Take the smallest useful step within the assignment. That might be a direct answer, a proposed experience, an experiment, a change or a request to another cell. | There is something concrete to compare with the promise. |
| **Check** | Compare the actual result with the request, corrections and applicable contracts. Include failures and exclusions. | Finish when the assignment and review obligations are satisfied. Otherwise identify what changed and return to that gap. |

An owner can consider all three questions in one turn. The recipe records each substantive action as a separate task. A clear bug with a reproducer often needs only a fix and a check. A choice about deleting data may need a conversation before any write. The unit of progress is a resolved uncertainty or a demonstrated result. A completed interview can still leave a consequential assumption unresolved.

### What carries forward

Use the existing owner notes and evidence when a correction, handoff or interruption makes a reminder useful. Keep it short. For example,

> - **Settled** — Submission 12 chose search-only visibility and asked to finish jobs safe to repeat.
> - **Open** — Billing says retrying a queued charge could bill twice. The requester reserved that choice.
> - **Next** — Ask whether to hold charges or delay archiving. Keep the search change in the plan.
> - **Proof and authority** — Check that no charge runs twice. The requester wants to see the revised plan before implementation.

These are prompts for judgment. Ordinary work needs no new form, status field or approval. Keep exact questions, choices, answers and versions at their producer. When the person changes an answer, retire only the conclusions and tests that depend on it. A later correction about charges leaves search visibility alone.

## Choose the least costly way to resolve the gap

| What is missing? | Next action |
| --- | --- |
| A fact about current behavior | Read the code or receipt, try a safe check, or consult the responsible cell. |
| A reversible implementation detail | Choose a method, test it and adjust it as evidence changes. |
| One consequential preference | Explain the effect and ask directly. Two credible alternatives are enough. |
| Several independent preferences | Prepare a short interview. In the first AskMe integration, send a dependent question on a subsequent form once its prerequisites hold. |
| Another cell's commitment | Ask what already works. Negotiate a change when the existing contract falls short. A peer can defend its current behavior or offer another way. |
| Authority to act | Name the effect and seek the actual decision if it is due. Keep a preference, a technical assessment and a grant of authority distinct. |
| Confidence that the work meets the request | Use a direct check when it settles the question. Seek an independent review for a specific risk, dispute or requirement. |

A job can be aligned on an outcome, uncertain about feasibility and unauthorized to deploy, all at the same time. Avoid a single job-wide “aligned” flag. Continue independent work within authority. Never use a child job to bypass a hold.

## Three examples

**Archiving.** The first interview reveals that a draft's cancellation test contradicts the desired behavior. Correct the proposal and the test together. Investigate whether the scheduler supports the change. If it does, proceed to the review already due. If duplicate billing remains possible, ask only about charges. A person who skips the choice has expressed no preference. A reserved decision remains open.

**A screen revision.** The person chooses compact rows. Show the actual screen if judgment depends on how it feels. A clipped label is a defect the owner can fix. A conflict between visible detail and fitting more rows may warrant one new choice. Retain a requested final review.

**Deployment.** Read inventory using the authorized path. Present the inventory before asking about a reserved apply. If inventory already consumed this job's merge, assign the activation change to a separate job with the relevant decision. Check the deployment receipt and the requested login proof. A successful inventory operation settles only the inventory question.

## Design decisions for the AskMe Refine request

The [AskMe request](../FEATURE_REQUEST_ASKME_REFINE.md) gets the division of labor right for generating questions. Keep one stateless call per packet, host-declared controls, local traversal and prior submissions supplied separately from the owner's interpretation. Preserve the two-round archive example as a contract test.

The [initial version](PLAN_INCREMENTAL_ALIGNMENT.md#first-release-with-the-current-op) consumes V1 unchanged. The following decisions guide the later generator and client improvements.

1. **Give the job owner the next decision.** Remove the standing author, assessor and delegate handoffs from the surrounding proposal. Askme can independently challenge a draft. The owner reconciles the results. Bring in an independent reviewer for a concrete risk. Askme need never decide whether to start work.
2. **Make omissions visible.** Return a caller-only reference and reason for each consequential question dropped because of unsupported controls, dependencies or budget. Distinguish “no useful questions” from an incomplete packet and from generation failure. If a three-choice card has only two real options, let the owner ask directly. Test a mixed packet where one question survives and another is omitted.
3. **Bind a reply to what was shown.** Include the packet revision, actual path and answer references. If someone changes an earlier answer, exclude now-ineligible descendants from the active submission. Preserve unaffected answers. A saved draft, an unvisited branch and an explicit Skip mean different things. Test changing “hold” to “delay” after answering the release question.
4. **Let any relevant evidence start a new round.** A direct reply, screenshot, failed check or peer constraint can reveal a new implication. Include the affected answer and why the work would differ. The participant should see the consequence in plain language. Keep provenance, credentials and private diagnostics out of the cards.

Recipes chooses which evidence can be shared and records decisions. Askme owns packet generation and graph validity. Cortex owns interaction and draft handling. Persistent cross-device drafts need a storage contract with JobDB. None of those services needs to decide whether a person has authorized a merge.

## Current implementation

Adaptive3 uses [Work, Engage and Lifecycle](DELEGATE_ORCHESTRATION.md#operations) directly. AskMe V1 can explore a working document and its checks. The owner inspects the packet and presents eligible batches across native forms. The [implementation plan](PLAN_INCREMENTAL_ALIGNMENT.md) records the design, release constraints and follow-up work. [Behavior evaluations](BEHAVIOR_EVALUATIONS.md) describe how to test the resulting decisions.

[Owner operations](DELEGATE_ORCHESTRATION.md) · [Job responsibilities](../WORKING_IN_C2.md#jobs-tasks-and-sessions) · [Review contract](../REVIEW_V2.md)
