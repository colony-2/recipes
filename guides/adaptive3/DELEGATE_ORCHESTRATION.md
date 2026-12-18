# How the owner runs a build

The job owner asks “What does this job still owe the requester?” It chooses one operation and describes its purpose. The operation returns evidence or a failure. The owner decides what happens next. It writes every message the build presents to the requester, including its final answer.

```mermaid
flowchart LR
    Configure --> Delegate
    Delegate -->|choose an operation| Dispatch
    Dispatch -->|result or diagnostic| Delegate
    Delegate -->|finish or withdraw| Complete
    Delegate -->|propose an update| Upgrade
    Upgrade -->|keep current or report failed handoff| Delegate
    Upgrade -->|approved revision and saved sessions| Continuation
    Continuation -->|final result| Complete
```

A fresh job configures its cell before entering the owner loop. An approved workflow upgrade enters the same loop with the saved work, compatible checkpoints and remaining allowance. Verification, consultation and the merge queue own their internal steps. [Delegate loop](../../recipes/adaptive3/loop.yaml) · [Dispatcher](../../recipes/adaptive3/dispatch.yaml) · [Upgrade choices](../../recipes/adaptive3/README.md#switching-workflow-revisions)

The [November 29 delegate audit](../audits/2026-11-29/delegate-choices/audit.md) traces where that revision limited these choices. Its [action inventory](../audits/2026-11-29/delegate-choices/inventory.md) covers each primitive and the checks between turns.

## Which job should act?

| Evidence | Next step |
| --- | --- |
| Verify found a defect in the open candidate | Implement repairs it here. Verify the new candidate. |
| A merge happened and publication failed | Inspect the recorded attempt and external effects. Recover the existing receiver if safe. A separate code fix needs its own job. |
| Another local merge is required | Deliver with the cell, a complete `coordination.request` and a null thread. The child owns its plan review. Owner notes stay local. |
| That assignment already has a job | Rejoin by thread if needed. Wait by job ID when its result is due. |
| A collected child landed the change | Set `job` on Check_delivery to test that landing and on Finish to report it. Null selects this job’s own receipts. The checker runs in the current cell. |

A successful operation proves only what it did. The owner reads the evidence and selects the next operation. Writing an instruction about a future check does not schedule that check. [Job, task and session responsibilities](../WORKING_IN_C2.md#jobs-tasks-and-sessions)

Planning clarifications retain the original human receipt and packet. Verify can reuse a pass for identical inputs or run the hook again when the owner requests fresh evidence. A changed tool environment invalidates earlier verification.

At Finish the owner accounts for the assignment. A requested final review requires a human result receipt. To hand a tested patch to its requester, choose Finish with return_patch. The recipe exports the patch against the verified commit and base. A reviewer can recommend a consumer check. The owner chooses whether to run it.

Use Present with a saved review_id to continue that subject. Omit the ID for a new subject. A message-only follow-up keeps the last document packet as the comparison point for the next revision.

## Sessions and handoffs

Each owner decision carries a short public activity tag, such as `initial planning`, `revising the plan` or `fixing bugs`. The tag appears in c2j job history as soon as the decision completes and stays visible during the work. A queued submission shows `awaiting merge` once the queue has received it. Finish and Withdraw clear the tag. A UI can display the job’s terminal state on failure or cancellation.

The delegate node is the owner's read-only decision turn. Direction, Preparation, Implement, Outcome, interview preparation, progress review, delivery checks and requester replies advance that same conversation. Only Implement gets a writable candidate. Each successful owner turn replaces the checkpoint used for the next decision. Waits, hooks and human presentations retain it. Reviewers, specialist and package helpers, other cells and child jobs have separate contexts.

A fresh owner gets the assignment, human replies paired with questions and sources, child decisions and the latest owner notes. Continuing turns get the latest result. Use the handoff field to record a correction, the assumption it supersedes, what remains and where the evidence lives. Human receipts retain their authority. Across cell boundaries select only the relevant exchange and files.

Choose **checks** for bounded work settled by direct checks. Required specialists still run. A **checked** result carries no independent approval. Choose **independent** for consequential effects, disputes and requested review. Name the risk in the instruction. Missing choices default to independent review. A previous blocking review, final UI evidence and delegated completion require independent judgment. Only a covered verified result can inherit plan approval for landing.

The owner returns the operation name, a plain-language instruction, selected document names and a presentation type when needed. The job holds the candidate, actual human submissions, session references, verification evidence and receipts. A model cannot grant itself a merge by describing one. [Delegate prompt and action](../../recipes/adaptive3/delegate.yaml) · [Working in C2](../WORKING_IN_C2.md)

## Operations

| Operation | Use it for | What comes back |
|---|---|---|
| Configure | Reread cell policy after a configuration problem | Settings or the hook diagnostic. [Hooks](../../recipes/adaptive3/hooks.yaml) |
| Direction / Preparation | Understand the assignment and the proposed experience and work out a consequential design | An answer or a proposal with reasoning, examples, assumptions and suggested checks. [Author prompts](../../recipes/adaptive3/prompts/execute.yaml) |
| Implement / Outcome | Make or repair a change and explain what was delivered | The saved candidate, commit description, focused checks or draft result. [Author](../../recipes/adaptive3/execute.yaml) |
| Assess / Verify | Check the current work and request independent review when needed | Findings or verification evidence tied to the candidate. [Validation](../../recipes/adaptive3/validate.yaml) |
| Consult / Negotiate / Deliver | Ask an owner for help, request a change, or start delivery. Use accepted terms for another cell and an explicit assignment for a new same-cell child | The answer, agreed terms or exact submitted job ID. The exchange owns its round limit. [Dialogue](../../recipes/adaptive3/consultation.yaml) · [Submission](../../recipes/adaptive3/deliver.yaml) |
| Wait / Packages | Collect one exact job or obtain tools | Child receipts and evidence, or a checked package proposal and probe result. [Children](../../recipes/adaptive3/children.yaml) · [Packages](../../recipes/adaptive3/packages.yaml) |
| Prepare interview | Explore assumptions in a proposal and earlier answers | A batch of questions and ordered choices for the owner to inspect. [Interview preparation](../../recipes/adaptive3/prepare-interview.yaml) |
| Present | Ask one question, show selected material, send a prepared interview or obtain permission | The frozen form and exact native submission. [Presentation](../../recipes/adaptive3/delegate-present.yaml) |
| Integrate / Recover publication | Land the verified, accepted change or resume publication from an existing landing | Native merge and publication receipts, or the failing boundary. [Queue](../../recipes/adaptive3/merge-queue-submit.yaml) · [Recovery](../../recipes/adaptive3/recover-publication.yaml) |
| Check delivery | Test an explicitly requested outcome against the landed result | Consumer evidence or a concrete gap. [Consumer check](../../recipes/adaptive3/check-delivery.yaml) |
| Finish / Withdraw | Report what this assignment delivered, or carry a sourced withdrawal back to the requester | The public job outputs and applicable receipts. [Completion](../../recipes/adaptive3/completion-check.yaml) |

## When a person is needed

The owner answers factual questions from available evidence. On a repeat request it compares the proposed message with the review the person actually saw. It states what changed for them and what their answer would decide. Direct questions travel without planning documents. A document review includes the specific text under discussion.

The owner writes a conceptual 1P, Design and Tests when the work warrants them. A prepared interview can probe implicit decisions anywhere in that material. The native review form can collect several independent choices in one sitting. Each question offers three short answers, Other with room to type and a separate Skip. The owner sees the offered options, submission and receipt when work resumes. Conditional paths within one sitting await the Refine client integration. [Review contract](../REVIEW_V2.md)

For moderate and larger changes, the requester reviews the 1P, Design and Tests before implementation. The 1P comes first. Answer questions while that review is open. A bounded change with a known check, or work covered by a prior human decision, can start directly when the owner judges the scope is settled. A prepared plan offers **Ask a question or request changes**, **Start work and show me the result**, and **Start work and finish without a final review**. Both start-work choices accept comments. The last choice allows the independently verified, covered result to land. A parent can collect a tested patch it asked for. A direct requester sees the patch result before closure.

The owner chooses Present to give someone their answer in the thread. **That answers it** and **Ask a follow-up** both return to the owner. It reads the reply and decides whether to finish or continue in the same review. A parent job receives the answer as its result. If a person joined the child’s review, they also see the answer and can reply.

The next owner turn receives the submitted form. A later request to revise the plan clears its earlier permission. Interrupting an already dispatched operation with an unsolicited message would require a runtime notification.

## Limits and recovery

The native job story records the dispatch and its result. Within a job, sessions resume from stored references. A new job can inspect its predecessor using `resume_from`. Reusing a landing requires the native approval, approved patch and merge producer. The receipt checker verifies the target and landed content before publication.

An exchange allows four rounds by default. Each authored phase visit allows ten new exchanges, including nested requests. A reply within an exchange spends no new opening. An exhausted exchange returns the outstanding question, terms and transcript to the owner. An upgrade carries forward the job’s independent allowance of 64 dispatches and the number already used. Near the boundary, the owner can offer a separate, initially unchecked renewal on a decision already due. A factual reply alone leaves the allowance intact. At the dispatch limit, the owner assesses recent outcomes and asks the requester to continue, redirect or withdraw. Three consecutive invalid choices open the same recovery decision with the diagnostic. Cancellation propagates. Count routine delegate turns separately from exceptional requests for human help. Measure repeat questions, corrections, latency, cost and missed decisions on live jobs. [Principles](PRINCIPLES.md) · [Job inspection](../JOB_INSPECTION_PLAYBOOK.md)
