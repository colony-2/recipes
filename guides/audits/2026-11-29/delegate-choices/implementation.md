# Delegate choices implemented

| Step | Change on local main |
|---|---|
| 1 · Cross-cell work | Consult asks the receiver. Negotiate records terms. Deliver returns a job reference immediately. Wait collects one chosen job. The agreement retains its submission receipt. |
| 2 · Human decisions and verification | Planning retains the human’s decision and completion preference. Candidate and environment evidence governs reuse. The delegate can request a fresh verify run. |
| 3 · Completion | The delegate decides when the assignment is fulfilled. A promised final review needs a human result receipt. Returning a tested patch checks the verified candidate. Integration reports its actual result. |
| 4 · Review continuity | The delegate can name any review in the job. Message-only answers keep the last document packet as the baseline. Interview answers remain available to the planner across intervening questions. |
| 5 · Limits | Four rounds per exchange, ten openings per authored phase visit and 64 delegate dispatches are independent defaults. An upgrade carries the sessions, limit and spent dispatches forward. |

Two follow-up repairs came out of integration testing. The queue now receives verification in its existing receipt format. A wait rejected as a normal task error now returns the source job, target job and error from the correct recipe scope. An uncertain delivery requires a complete family lookup and one matching child before the delegate can adopt the reference.

The reverse-wait replay exposed a remaining c2j issue. The worker reported a cycle before the recipe could return a diagnostic. Recipes removed the implicit wait that triggered the incident. c2j owns returning an explicit rejected dependency to its caller. [Test evidence](test-results.md)

The live comparison starts with the first build using these changes. The plan defines the previous and next 30 eligible builds and the measures for each group. [Improvement plan](improvement-plan.md#landing-and-checking-the-effect)

## Follow-up on the c2ops publication repair

The requester asked c2ops to start a repair job. The c2j child returned a tested
patch. The parent then pursued operator approval while the repair still needed
to land. [Parent job](https://jobs.colony2.com/c2/jobs/3MaNfJeOAPedewlJYpCTn1WLCmr) · [Repair job](https://jobs.colony2.com/c2/jobs/3MnBDMtzGKF0aeQsj2ujgHAhdzJ)

The delegate and authors now ask the owning cell for the outcome the caller needs.
The receiver handles its normal review and landing. If the receiver offers a patch,
the requester establishes who will land it. The caller retries its blocked work.
The delegate sees the recorded merge hash, publish hook status, receiver job and most
recent child delivery evidence when available. Those facts inform its choice of next
step. The existing primitives and review flow still apply.

New sessions get a pointer to local ownership and operating instructions alongside
the verify and publish lifecycle. The [project prompt](../../../README.md#prompt-for-updating-a-projects-local-guidance)
lets each owner document the details it can establish from its own repository.
