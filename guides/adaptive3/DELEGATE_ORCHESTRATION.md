# How the owner runs a build

The job owner asks “What does this job still owe the requester?” It chooses one operation and describes its purpose. The operation returns evidence or a failure. The owner decides what happens next. It writes every message the build presents to the requester, including its final answer.

```mermaid
flowchart LR
    Configure --> Owner
    Owner -->|choose an operation| Dispatch
    Dispatch -->|result or diagnostic| Owner
    Owner -->|finish or withdraw| Complete
    Owner -->|propose an update| Upgrade
    Upgrade -->|keep current or report failed handoff| Owner
    Upgrade -->|approved revision and saved sessions| Continuation
    Continuation -->|final result| Complete
```

A fresh job configures its cell before entering the owner loop. An approved workflow upgrade enters the same loop with the saved work, compatible checkpoints and remaining allowance. Verification, consultation and the merge queue own their internal steps. [Delegate loop](../../recipes/adaptive3/loop.yaml) · [Dispatcher](../../recipes/adaptive3/dispatch.yaml) · [Upgrade choices](../../recipes/adaptive3/README.md#switching-workflow-revisions)

The [November 29 delegate audit](../audits/2026-11-29/delegate-choices/audit.md) traces where that revision limited these choices. Its [action inventory](../audits/2026-11-29/delegate-choices/inventory.md) covers each primitive and the checks between turns.

## How much planning is needed?

Use [incremental alignment](INCREMENTAL_ALIGNMENT.md) at each decision. A bounded fix with a known check can begin with **Act · edit**. Use **Align · understanding** to investigate consequential assumptions. Write the current understanding and affected Markdown test statements in `alignment/current.md`. Cite human decisions, evidence and outstanding questions. The job keeps the last ready revision and selected supporting files across turns. A failed draft stays visible in its producing task.

When cell policy or a promised review needs a design packet, use **Align · design**, **Check · proposal** and **Ask · design**. This path retains the 1P, Design and Tests contract. Required research and specialist checks apply before editing. A question about one disputed behavior can be asked directly at any point.

## Which job should act?

| Evidence | Next step |
| --- | --- |
| Check found a defect in the open candidate | Repair it here with Act and check the revised candidate. |
| A merge happened and publication failed | Inspect the recorded attempt and external effects. Recover the existing receiver if safe. A separate code fix needs its own job. |
| Another local merge is required | Delegate with the cell, a complete `coordination.request` and a null thread. The child owns its plan review. Owner notes stay local. |
| That assignment already has a job | Rejoin by thread if needed. Wait by job ID when its result is due. |
| A collected child landed the change | Set `job` on Check delivery to test that landing and on Finish to report it. Null selects this job’s own receipts. The checker runs in the current cell. |

A successful operation proves only what it did. The owner reads the evidence and selects the next operation. Writing an instruction about a future check does not schedule that check. [Job, task and session responsibilities](../WORKING_IN_C2.md#jobs-tasks-and-sessions)

Planning clarifications retain the original human receipt and packet. Check candidate can reuse a pass for identical inputs or run the hook again when the owner requests fresh evidence. A changed tool environment invalidates earlier verification.

At Finish the owner accounts for the assignment. A requested final review requires a human result receipt. To hand a tested patch to its requester, choose Finish with return_patch. The recipe exports the patch against the verified commit and base. A reviewer can recommend a consumer check. The owner chooses whether to run it.

Use Ask with a saved review_id to continue that subject. Omit the ID for a new subject. A message-only follow-up keeps the last document packet as the comparison point for the next revision.

## Sessions and handoffs

Each owner decision carries a short public activity tag, such as `initial planning`, `revising the plan` or `fixing bugs`. The tag appears in c2j job history as soon as the decision completes and stays visible during the work. A queued submission shows `awaiting merge` once the queue has received it. Finish and Withdraw clear the tag. A UI can display the job’s terminal state on failure or cancellation.

The delegate node is the owner's read-only decision turn. Align, Act, local question drafting, progress review, delivery checks and requester replies advance that conversation. Only Act edit gives the owner a writable candidate. Each successful owner turn replaces the checkpoint used for the next decision. Waits, hooks and human presentations retain it. Reviewers, specialist and package helpers, other cells and child jobs have separate contexts.

A fresh owner gets the assignment, human replies paired with questions and sources, submitted interview choices and write-ins, child decisions and the latest owner notes. Continuing turns get the latest result. Use the handoff field to record a correction, the assumption it supersedes, what remains and where the evidence lives. Human receipts retain their authority. Across cell boundaries select only the relevant exchange and files.

Choose **checks** for bounded work settled by direct checks. Required specialists still run. A **checked** result carries no independent approval. Choose **independent** for consequential effects, disputes and requested review. Name the risk in the instruction. Missing choices default to independent review. A previous blocking review, final UI evidence and delegated completion require independent judgment. Only a covered verified result can inherit plan approval for landing.

The owner returns a typed action, a plain-language instruction, an activity tag, selected document names and optional handoff notes. The job holds the candidate, actual human submissions, session references, verification evidence and receipts. A model cannot grant itself a merge by describing one. [Delegate prompt and action](../../recipes/adaptive3/delegate.yaml) · [Working in C2](../WORKING_IN_C2.md)

## Operations

Choose one action per turn. The recipe derives its group. Look at the decision task’s `action` and the dispatch task’s `decision` for the subject, revision, result and evidence. The original execution task retains the files. Finish and Withdraw can end in the decision task itself. Each row can occur zero or more times.

| Group | Action | Owner selects | Framework handles |
| --- | --- | --- | --- |
| Work | Align | Understanding or contractual design | Read-only task, research, specialists and revision artifacts |
| Work | Act | Edit, report, land, retry configuration, provision tools, upgrade or recover publication | Permission for that effect, repository state, receipts and hooks |
| Work | Check | Proposal, candidate, outcome or delivered version and the risk to check | Matching evidence, verification, required specialists, independent review or consumer check |
| Engage | Ask | Question, answer, document, interview, local batch, design, release or tools | Native form, thread, submitted evidence and decision scope |
| Engage | Consult | A question about another cell’s facts or supported behavior | Read-only exchange and transcript |
| Engage | Negotiate | An unmet outcome for another owner | Agreement, refusal, counterproposal and thread |
| Engage | Delegate | A complete assignment and the relevant agreement or same-cell target | Creation or reuse of a child job |
| Lifecycle | Wait | One job ID | Durable collection of its terminal result |
| Lifecycle | Finish | Summary, collected child or explicitly requested verified patch | Completion checks and selected evidence |
| Lifecycle | Withdraw | Human instruction ending this assignment | Source and scope checks |

## When a person is needed

The owner sees the job's human interaction count on every decision turn. Aim for a single scope exchange when needed and an optional final review. A submitted form counts once across all its questions. Each additional form counts again. Use the existing grant when it covers the requested effect. A genuine blocker or required decision still warrants contact.

Act on a ready proposal or a clear instruction to proceed. Use **Act · edit** to open writable work, including restoring an existing candidate. To revise a ready draft of the same kind, identify the new finding or correction in `change`. A release hold leaves authorized preparation and checks available.

For direct questions, document reviews and new interviews, provide `need` with the reason, concrete evidence and consequence. Choose initial scope, new evidence, an observed blocker or a requested checkpoint. The recipe rejects repeated initial scope requests and exact repeats of answered questions unless specifically requested. Tool and renewal replies alone do not settle scope. The owner judges whether the cited reason warrants an interruption. A rejected action returns guidance and preserves the previous handoff.

Ask one direct question when a single tradeoff matters. State the consequence and recommendation. Use a saved `review_id` for the same decision and a new thread for a new subject. A screenshot choice settles the layout. A request to wait for permission to publish still needs a release decision.

Use **Ask · interview** for independent discovery. Select relevant Markdown, including proposed tests. The [adapter](../../recipes/adaptive3/askme.yaml) sends the assignment, owner focus, prior submitted interview preferences and chosen Markdown to the pinned AskMe V1 op. Configure the tenant’s `ask_api_key` and AskMe model. Only send material suitable for that provider. A generation failure returns control to the owner. Use a direct question or **Ask · batch** for locally drafted independent questions.

Gather related choices first. The first interview turn generates a packet. The V1 generator targets eight questions, permits up to sixteen and explores one level of dependencies. These are generation limits. Show only a useful batch and stop when the next action is clear. Inspect eligible cards, omissions and the stop reason. Repeat **Ask · interview** to show up to eight eligible cards on a native form. Only select public screenshots on that turn. Each card offers two or three choices, Skip and Other. A submitted choice can open a later form. Skip records no preference. A write-in can reject the premise. Neither one activates a specific option’s descendants. Ask directly about a consequential unsupported branch. Use `revisit` with an answered card ID to correct the current packet. After submission, unreachable descendants retire and unrelated answers stand. A new generation starts a new packet. Submitted answers have receipts. Drafts across devices and navigation inside a single submission remain future client work.

## Delivery authority

The caller can set `delivery_authority: {effect: merge_and_publish, branch: main}` for one assignment. The recipe scopes the source to the job, request, cell, repository and branch, then binds the checked candidate, patch and contribution before delivery. The field defaults to an empty object. A wrong target confers no grant. A child needs its own authority. Use `reserve_release: true` to require an explicit human decision even with a grant. A caller should encode a release hold in that field. Instructions in free text still depend on owner interpretation.

Where authority is missing, **Ask · release** names the specific result and publication effect. For required design decisions the existing start-work options still apply. A decision to finish without a final review covers only an independently reviewed result within the accepted plan. A separate reserved decision remains due. An interview, an owner note or a successful verification cannot confer authority. Report merge, publication and any requested consumer proof separately.

## Limits and recovery

The native job story records the dispatch and its result. Within a job, sessions resume from stored references. A new job can inspect its predecessor using `resume_from`. Reusing a landing requires the original authorization, bound patch and merge producer. The receipt checker verifies the target and landed content before publication.

An exchange allows four rounds by default. Each authored phase visit allows ten new exchanges, including nested requests. A reply within an exchange spends no new opening. An exhausted exchange returns the outstanding question, terms and transcript to the owner. An upgrade carries forward the job’s independent allowance of 64 dispatches and the number already used. Near the boundary, the owner can offer a separate, initially unchecked renewal on a decision already due. A factual reply alone leaves the allowance intact. At the dispatch limit, the owner assesses recent outcomes and asks the requester to continue, redirect or withdraw. Three consecutive invalid choices open the same recovery decision with the diagnostic. Cancellation propagates. Count routine delegate turns separately from exceptional requests for human help. Measure repeat questions, corrections, latency, cost and missed decisions on live jobs. [Principles](PRINCIPLES.md) · [Job inspection](../JOB_INSPECTION_PLAYBOOK.md)
