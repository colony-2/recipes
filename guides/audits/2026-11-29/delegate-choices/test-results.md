# Delegate regression results

Native cases used the embedded c2j runtime at source revision `e44f201bae4dfedf5f5f615a949204a72edc0574`. Agent choices and human replies were scripted. Child jobs, review submissions, candidate files and verification hooks ran locally in the cases below.

| Behavior exercised | Observation |
|---|---|
| Consult while the receiving cell has a job waiting on the requester | In a disposable two-job replay, the receiver answered in its own cell. No terminal wait was registered by Consult. The requester then separately selected Wait. The worker reported `dependency cycle`. The case timed out after 65 seconds without a result reaching the delegate. |
| Rejected wait and terminal children | An injected task rejection returned both job IDs and kept the target pending. A real active child and a completed child returned their artifacts. A cancellation receipt returned its status. [Wait cases](../../../../recipe-tests/adaptive3/adoption.test.yaml) |
| Lost acknowledgement | Two deliveries created two real fixture jobs. The first submit hid its acknowledgement. A family lookup fixture supplied that child’s actual ID. The delegate rejoined it and collected the second job’s failure before collecting the first job’s success. There were two submissions. This exercised re-entry across delegate turns. A worker crash during the submit task and recovery against a deployed JobDB remain unverified. [Handoff case](../../../../recipe-tests/adaptive3/delivery-handoff.test.yaml) |
| Verification and integration | Matching proof was reused. A changed candidate and an explicit fresh request reran the hook. A fresh failure superseded a pass. The queued feature and equivalent-change retry landed with their expected verification counts. The tested-patch case returned a patch to its parent. [Candidate cases](../../../../recipe-tests/adaptive3/candidate-flow.test.yaml) · [Public build](../../../../recipe-tests/adaptive3/default-build.test.yaml) · [Patch handoff](../../../../recipe-tests/adaptive3/finish-patch.test.yaml) |
| Human reviews | A public explanation answered a human follow-up in the same thread before finishing. A plan, an unrelated question, an answer about the plan and its revision used two review IDs. The answer carried no attachments. The revision retained the approval comment. The delegate received the original interview choices and replies after worker resumption. [Thread case](../../../../recipe-tests/adaptive3/review-thread.test.yaml) · [Delegate cases](../../../../recipe-tests/adaptive3/delegate-build.test.yaml) |
| Limits and sessions | The tenth opening could finish on its fourth round. The eleventh returned before contacting the receiver. An existing exchange at ten could use its remaining round. The delegate received the final requester turn and retained earlier agreements. A resumed job with a one-round limit and 60 dispatches spent reported four left and resumed the planner and assessor sessions. [Exchange cases](../../../../recipe-tests/adaptive3/agreement-reference.test.yaml) · [Continuation cases](../../../../recipe-tests/adaptive3/continue.test.yaml) |

All 43 Adaptive3 Python tests passed. The focused package runs covered denial, adoption following a successful probe, and a concurrent configuration change. The repository purpose and timeout checks passed. The next live cohort will show how often the delegate exercises these choices well.

## Publication repair handoff

Thirty cases passed across the agent settings, delegate build, consultation, adoption,
continuation, delivery handoff and patch return suites. Both writable and read-only
sessions received the shared context. In negotiation, the receiver got the guidance
to review and land a fix, and the requester got the patch handoff guidance.

A resumed delegate received a successful merge hash, a failed publication result, the
queue receiver job and a repair child that returned a patch. A second child fixture
reported a landed fix with a skipped publish hook. The tests checked the facts sent
to the agent. They used scripted decisions. A live job is needed to measure whether
people receive fewer unnecessary questions. [Handoff evidence](../../../../recipe-tests/adaptive3/adoption.test.yaml) · [Resumed prompt](../../../../recipe-tests/adaptive3/continue.test.yaml)

All 43 Adaptive3 Python tests and the Recipes purpose and link checks passed.
