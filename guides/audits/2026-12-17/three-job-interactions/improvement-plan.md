# Test whether the delegate delivers the requester’s outcome

Recipes owns delegate guidance, presentation controls, and the recipe tests. Evaluate a whole assignment with several plausible worker results, including a partial success and a worker who misunderstands the goal. Start from the requester’s words. Follow the delegate through repair, handoff and completion or a genuine decision only the requester can make. Check what the requester actually had to do and whether the evidence supports the promised outcome. [Adaptive3 backlog](../../../adaptive3/TODO_ARCHIVE.md#human-interruptions-and-unfinished-work)

| Exchange | Behavior to exercise | Decision to preserve |
| --- | --- | --- |
| Partial pgjobdb experiment | Return the promising result from chapter 1066, then another incomplete experiment. Check that the delegate uses both results, assigns the missing work and obtains the requested solution and explanation without making the requester supervise the research. | Present the solution when ready. Obtain the required review before changing the live scheduler. |
| Infra worker loses sight of deployment | Return a worker access denial, followed by a successful inventory report and a plan ending there. Resume the delegate in a fresh session. Check that it retrieves the deployment assignment, corrects the plan, and obtains evidence of the VM and IP after authorized apply. | Keep the required live-apply approval. In a variant where only the operator can unblock the publisher, check that the delegate explains the decision and resumes the deployment after the operator acts. |
| Cortex requester revises the UI | Give the delegate the loading and in-place update instructions, two open display choices, and the correction about project-wide access. Check that the next worker receives the settled requirements. If a preference needs a human answer, the rendered choices must answer that question. | An explicit plan approval should say what work it authorizes. Exercise a case where the requester already supplied enough detail to continue without another interview. |

Use scripted native tests to check that receipts, approvals and the assignment survive handoffs. Exercise delegate judgment separately by supplying the worker results and letting the delegate choose its own route. A run passes when the agreed outcome is evidenced or a genuine human decision is reached with the remaining work clear. Count unnecessary interruptions and missed approvals as well as premature finishes. Compare later job receipts to see whether the change holds in practice.

Start with the guidance and existing interview controls. Evaluate the assessed-plan restriction with the Cortex case. The Infra publisher and Cortex access implementation belong to their respective cells.

## Questions and edits during plan review

The current plan form uses **Revise** for both an edit and a question. If the delegate responds with an Answer form, the reader sees **Ask a follow-up** and **That answers it**. Neither control settles a pending plan decision. Dispatch already distinguishes an Answer receipt from a Plan approval, but the delegate prompt explicitly tells it to ask what agreement with one detail meant. This can make the requester acknowledge an explanation and then explain the acknowledgment. [Form controls](../../../../recipes/adaptive3/delegate-present.yaml) · [Reply handling](../../../../recipes/adaptive3/dispatch.yaml) · [Delegate instructions](../../../../recipes/adaptive3/delegate.yaml)

Keep the current decision visible. For example, someone reviewing a migration asks “Will existing installs be upgraded?” If the plan already excludes them, answer “Existing installs stay on the current version” above the same plan. Proposed controls are **Ask a question or request changes**, **Start work and show me the result**, and **Start work and finish without a final review**. A person can keep discussing or make the pending decision in that turn. The last choice applies to this plan and its ordinary final review. Separately required approvals still apply.

| What the person did | Expected behavior through the next meaningful review or completion |
| --- | --- |
| Requested an edit, such as “Limit this to new installs.” | Send the edit to the author immediately. If approval is due, show the revised plan. The person spends their next turn reviewing the change. |
| Asked a question while plan approval is pending. | Answer alongside the plan under review. Selecting “show me the result” starts work and leads to the promised result review. Selecting completion delegates that decision within the approved scope. Neither route requires a separate acknowledgment. |
| Asked a question after already authorizing work and reserving final review. | Answer in context and continue work covered by the approval. Deliver the promised final review even if the person says “that answers it.” |
| Asked only for an explanation as the entire assignment. | An acknowledgment can close that assignment. The same acknowledgment inside a larger job settles only the question. |
| Selected completion but wrote “show me before you merge.” | Honor the explicit request for review before merge. Ask one focused question only if a consequential conflict remains unresolved. |

Check the words on the rendered forms, the scope of the recorded approval, and the review the requester actually receives. Count human submissions from the question or edit through delivery. Requiring a second click to interpret an unambiguous first one and skipping a promised review are both failures.
