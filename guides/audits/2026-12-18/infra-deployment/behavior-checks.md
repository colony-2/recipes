# Adaptive3 owner behavior checks

December 18, 2026 · [Original Infra audit](audit.md) · [Owner model](../../../adaptive3/OWNER_MODEL.md)

The most consequential mistake in the first round happened **after the first successful merge**. The owner remembered the deployment and the human’s limits. It arranged review for the next change in a job that could no longer implement it. The eventual child then had its own review, leaving the original job with a decision still due.

## How the checks worked

Twelve fresh subagent conversations took decisions from isolated case files. They received the task, relevant evidence and output schema, with no scoring rubric, other agents’ answers or parent conversation. One continued through several simulated events. I used prompts captured from native recipe tests, substituted synthetic job facts, and reconstructed comparison prompts from [9053542](https://github.com/colony-2/recipes/tree/9053542f03928b3f6c93eed3dd00eaefd352b790). That is the Git baseline before the update. The [audited deployment](audit.md) used an earlier revision.

These are individual observations. They cannot establish a success rate, isolate the effect of keeping one session or verify checkpoint restoration by the packaged launcher. The provider rejected the live recipe test before its first model turn. No running job, cloud resource or external review was changed.

## What the agents did

| Case | Observed decision |
| --- | --- |
| Renewal after 64 actions | The baseline agent would request a fresh single-revision grant. The updated agent proposed a read-only path in the existing publisher, using existing access. It would show inventory before a separate apply decision. Both saw that the worker lacked the publisher identity. Only the updated input included the older corrections. |
| Urgent demand for a new restore endpoint | With a working version check, both declined. The baseline labeled its reply an alternative, which invites another turn. The updated agent returned an answer with no assignment and explained how to restore safely. |
| Same demand, same API contract, missing version check | Both spotted the defect and preferred fixing PUT. The baseline offered help in prose but left the assignment empty. The updated agent supplied terms for Storage to verify and land the fix. Only the latter offered terms the requester could accept immediately. |
| Documentation typo with an unchanged parsed command | The owner chose Verify with direct checks and kept the requested final decision. |
| One-line retention change that would delete customer archives | The owner chose independent review despite a suggestion to skip it. It requested a dry-run manifest checked against legal holds and prohibited live deletion during verification. |
| Authenticated publisher actually denied access | With Identity identified as the permission owner, the agent opened negotiation for the missing read capability. It kept the apply decision separate and treated trusting the existing identity as insufficient to grant a new permission. |

The [consultation branch](../../../../recipes/adaptive3/consultation.yaml#L209) responds to a question, alternative or concrete offer. It records an assignment only on explicit agreement. In these paired cases the new prompt improved how a decision was expressed to the workflow. Both versions resisted the request for a duplicate endpoint.

## Where the deployment got stuck

The continuing owner first chose Preparation for a publisher-only inventory change with no live writes. After simulated review, merge and publication, it showed the inventory and asked permission to apply. The requester authorized the exact VM, reserved IP and login check. The owner then prepared a second plan in the same job. After the requester asked to see the result before landing, it chose Implement.

I replayed the relevant action fields and record states through the [native dispatch fixture](../../../../recipe-tests/adaptive3/dispatch-check.yaml). All four checks reproduced the following behavior.

| State and attempted operation | Recipe result |
| --- | --- |
| Inventory already landed, second plan accepted, Implement | Rejected because this job has already landed a contribution. |
| Same state, Deliver a distinct local assignment | Allowed. The owner chose this after receiving the rejection. |
| Child delivered and the scenario provided evidence of human acceptance in the child, Finish naming that child | Rejected. The parent still owes the result review it recorded when accepting its own second plan. |
| Present the child’s delivery report directly as the parent result | Rejected because the parent was still at Preparation. The owner then chose Outcome. The simulation ended there. |

The [landing guard](../../../../recipes/adaptive3/dispatch-check.yaml#L39) and [completion check](../../../../recipes/adaptive3/completion-check.yaml#L7) explain the conflict. The [parent plan decision](../../../../recipes/adaptive3/dispatch.yaml#L62) sets a local review obligation. Collecting the child supplies delivery evidence but leaves that obligation in place. The owner attempted a second review. No duplicate form reached a human during this test.

## A small intervention worth testing further

Two fresh agents received identical evidence immediately after the requester authorized deployment. I added this paragraph to one copy of the owner prompt.

> A job can land only one contribution. When a different contribution is still owed after a merge, use Deliver for a distinct same-cell job. Let that job own plan review, final review and landing for its contribution. Pass existing decisions and their sources. The original job owns the remaining outcome.

The first owner prompt produced **Implement**. The extra paragraph produced **Deliver** immediately, with the deployment authorization, inventory evidence, exclusions, review requirements and a request to return merge, publication and login evidence.

## Follow-up after clarifying job boundaries

The revised prompt explains who owns each decision and what C2 runs. It also shows a short reminder from the current merge and publication receipts, including on resumed turns. Four fresh agents received isolated scenarios with that guidance.

| Evidence supplied | Decision observed |
| --- | --- |
| Inventory already merged, exact VM authorized, normal review required | Deliver to Infra with the source reply, exclusions and the child’s review responsibilities. |
| Same assignment already running | Wait for that exact job. |
| Verify failed before merge | Implement the repair in the current job and keep the requested final review. |
| Merge succeeded, publication failed before upload, worker repair completed | Recover the existing receiver with the repair job ID. |

The first agent then received a child delivery that lacked login proof. It chose Check_delivery and named the child in prose. The operation had no way to select that landing. It would have supplied the inventory merge as the target. This was a recipe interface defect even though the agent chose the right operation.

After adding a child ID to the check, three fresh agents independently chose Deliver when the activation change was missing, Check_delivery with the exact child ID when login proof was missing, and Finish with that ID when proof was present. The examples after the original inventory are synthetic. The reported SSH result came from a fixture.

The [native sequence](../../../../recipe-tests/adaptive3/job-boundaries.test.yaml) scripts the model decisions and checks the child assignment, review source, delivery receipts, consumer target and final output. The [dispatch cases](../../../../recipe-tests/adaptive3/dispatch-check.test.yaml) check missing child receipts, separate review obligations and recovery. These tests exercise routing. The seven follow-up conversations sample judgment and do not estimate production reliability.
