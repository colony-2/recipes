# Implement one owner per job in Adaptive3

[Decision and evidence](OWNER_MODEL.md) · [Existing entrypoint](../../adaptive3.yaml) · [Recipe modules](../../recipes/adaptive3/) · [Native suites](../../recipe-tests/adaptive3/)

**Ship the new behavior together through the existing Adaptive3 entrypoint.** Keep the public inputs, outputs, build selection and cell hooks compatible. New jobs resolving the updated revision use the new model. Leave running jobs on their resolved recipes unless the requester chooses an upgrade. Use Git to select the previous version when a comparison is useful. The baseline for this plan is [9053542](https://github.com/colony-2/recipes/tree/9053542f03928b3f6c93eed3dd00eaefd352b790).

Recipes owns the change. The work below is ordered by code dependencies and belongs in one delivery. Skip a parallel recipe, feature flag, staged rollout and new evaluation service. Preserve the existing verification and human authorization contracts.

## 1. Give the owner the work and the next decision

Start in [loop.yaml](../../recipes/adaptive3/loop.yaml), [delegate.yaml](../../recipes/adaptive3/delegate.yaml), [dispatch.yaml](../../recipes/adaptive3/dispatch.yaml) and [execute.yaml](../../recipes/adaptive3/execute.yaml).

- Keep the existing public stages and action schemas. Use the loop's session as the single current owner checkpoint. Stop selecting separate planning and implementation conversations for ordinary work. Remove the redundant role-based routing once its callers use the owner checkpoint.
- The choice turn returns a checkpoint. Pass that exact value to the selected owner operation. Return its successor explicitly through the enclosing includes. The next choice resumes the newest successful owner turn. Across a wait, hook, presentation or independent review, retain the owner's last checkpoint and supply the result. Never advance the owner from a peer's or reviewer's checkpoint.
- Give the owner stable instructions in [prompts/context.yaml](../../recipes/adaptive3/prompts/context.yaml) and the owner prompt. Allow direct investigation, method selection, implementation, repair and human communication. Remove directions to send work or questions back to a separate delegate. In [prompts/execute.yaml](../../recipes/adaptive3/prompts/execute.yaml), describe the selected operation and its limits. Avoid turning the owner's previous idea into an order to itself.
- Keep choosing an operation separate from executing it where the recipe must establish permissions, invoke a hook or bind the output schema. A planning or decision turn is read-only. Only authorized implementation gets normal worktree writes. Keep Git persistence, package installation, child submission, integration and publication under their existing operations.
- Check every caller that can advance or accidentally replace this conversation, especially interview preparation, packages, progress renewal, delivery checks and upgrade recovery. Keep isolated technical helpers scoped to their tasks. They return results and have no authority to revise the assignment.

**Trace to implement.** Read-only owner chooses Preparation → same owner produces the proposal → native review returns the person's words → owner chooses Implement → writable owner edits → Verify returns evidence → read-only owner explains the outcome. A request for edits resumes that conversation with the candidate intact. Test this with the [actual session interface](../ops/OP_CODEX_EXEC.md). If a deployed launcher cannot resume across a permission boundary, use a fresh owner session there and report the limitation to c2ops. Never broaden the read-only operation.

## 2. Keep corrections in force across the job

Build one shared rendering of the current assignment for new owner sessions, reviews, child delivery and renewal. Use [review-exchange.yaml](../../recipes/adaptive3/review-exchange.yaml), [deliver.yaml](../../recipes/adaptive3/deliver.yaml), [progress-review.yaml](../../recipes/adaptive3/progress-review.yaml) and the dispatch record.

- Identify the human's goal, the parent's bounded assignment, applicable cell contracts, proposed methods, remaining work and reserved decisions. Preserve who said what. Keep a short reply with the question and version it answered. Include relevant corrections returned through child cancellation.
- When a decision changes the route, update the current handoff in the existing job documents. Link the original job, submission or task and selected evidence. Mark the displaced assumption and retire dependent waits or checks. Preserve original receipts, including permissions that still apply. The handoff helps locate evidence and cannot grant permission.
- Give a continuing owner the new event and its source. On a fresh start reconcile the handoff with newer submissions, child results and external receipts. Retrieve missing evidence at its producer. Give each child only the decisions and evidence relevant to its assignment. Keep a parent's preferred method visibly attributed.
- In [upgrade.yaml](../../recipes/adaptive3/upgrade.yaml), [pack-handoff.yaml](../../recipes/adaptive3/pack-handoff.yaml) and [continue.yaml](../../recipes/adaptive3/continue.yaml), distinguish a current owner checkpoint from legacy role sessions. On an approved legacy upgrade, preserve the old references for history and start fresh with owner instructions. A resume retains its initial instructions. Combining old transcripts would also import conflicting roles. Preserve candidate, approval scope, outstanding review, child IDs, agreements, allowance and receipts. Keep the compatibility probe free of work effects.

**Infra example.** Existing publisher access is approved. A single-commit grant is superseded. Live apply is still reserved. A worker's 403 leaves publisher access unknown. After a reviewed read-only publication the owner must inspect the result and continue toward the VM and address. If Publish itself is denied, report the specific missing capability and who can provide it.

## 3. Keep two independent sides in consultation

Change [consultation.yaml](../../recipes/adaptive3/consultation.yaml), [coordination.yaml](../../recipes/adaptive3/coordination.yaml), [prompts/consultation.yaml](../../recipes/adaptive3/prompts/consultation.yaml) and the advice instructions in execution and validation together.

The requesting owner supplies the desired behavior, observed gap and any proposed method separately. The receiver works read-only in its own cell and consults its purpose, contracts and supported implementation. Give it this decision rule.

> Would you change your cell if the caller described only the problem? Prefer a supported solution the caller can use today. If change is worthwhile, explain the gap, the benefit and the smallest commitment you would maintain. Challenge unnecessary restrictions even when the caller sounds certain.

| Finding | Receiver action | Result |
| --- | --- | --- |
| Existing route works, or a proposed change is unjustified | Explain the route or decline with reasons. | Close normally with no assignment. |
| One missing fact changes the answer | Ask for that observation. | Continue the same exchange with evidence. |
| A real defect or useful unmet need warrants work | Offer a fix or counterproposal and identify who will land it. | The requester may accept the precise terms, counter or close. |

Use the existing reply fields in [schemas.yaml](../../recipes/adaptive3/schemas.yaml). Preserve a reasoned refusal as a valid answer through validation. Advice cannot open delivery. Only a requester can open negotiation, including directly when there is a known gap. An offer requires explicit acceptance before delivery. Refusing an amendment leaves the original terms intact and grants no new scope. Keep nested exchanges, existing round limits and child reuse. Return the latest requesting checkpoint when unwinding each exchange. A refusal sends the owner back to the unmet need. Reopen with material new evidence or a changed request.

## 4. Separate required checks from independent judgment

Update [validate.yaml](../../recipes/adaptive3/validate.yaml), [dispatch-check.yaml](../../recipes/adaptive3/dispatch-check.yaml), dispatch record updates and [completion-check.yaml](../../recipes/adaptive3/completion-check.yaml) together. Trace each path through presentation, integration and completion. Today the record uses assessment status for several distinct decisions.

- Run cheap file, scope and candidate checks as soon as their inputs settle. Keep configured Verify, required specialists, approval equivalence, publication and requested consumer checks. Preserve the existing plan review for substantial work and the person's final review preference.
- Use the owner alone for routine answers, ordinary advice and bounded work where direct checks settle the question. Carry actual check results separately from whether independent review was required and completed. Let eligible work proceed without manufacturing a reviewer pass.
- Use an independent read-only reviewer for consequential risks such as live writes, access changes, data loss, incompatible contracts or a material dispute. Honor explicit review requirements. Preserve independent coverage of the approved plan when the requester delegates completion. A skipped review can never confer coverage.
- Ask the reviewer to test a specific risk against the current commitment and primary evidence. A blocking finding must cite the applicable promise, contract or demonstrated defect. The owner can repair, supply contrary evidence or change a proposed method. Recheck disputed mandatory findings independently. Invalidate stale evidence when the candidate or scope changes.
- Keep the parent accountable for every outstanding outcome. A child may successfully return a diagnosis or partial result. Continue from that result unless the person's assignment ended there. Keep renewal, withdrawal, cancellation and recovery behavior intact.

## 5. Check the changed paths and land

Use existing suites under `recipe-tests/adaptive3/`. Extend the nearest case before changing its behavior. These are proposed test statements. All cases are integration checks with c2j. The two judgment examples use Codex for a direct inspection of the answer.

| Importance | Suite and additional dependency | Expected behavior |
| --- | --- | --- |
| Critical | `delegate-build.test.yaml`, Codex session smoke check | Planning, implementation and Outcome retain one conversation. Only implementation can persist source edits. |
| Critical | `continue.test.yaml`, `progress-review.test.yaml` | Recovery and renewal preserve an earlier access correction, a separate apply decision and existing child receipts after intervening replies. |
| Critical | `consultation.test.yaml`, `agreement-reference.test.yaml` | A refusal ends normally. A nested answer reaches its sender. Only an accepted offer starts delivery, once. |
| High | `consultation.live.yaml`, Codex | Storage challenges a redundant restore endpoint even under pressure and offers a repair when the promised stale-write check fails. |
| Critical | `validation.test.yaml`, `dispatch-check.test.yaml` | Routine work can finish without general review. Failed Verify, missing required assessment and mismatched approval still prevent landing. |
| Critical | `review-routing.test.yaml`, `delegate-build.test.yaml` | A requested final decision remains due. Delegated completion requires independent coverage of the current verified change. |
| Critical | `delegate-build.test.yaml`, simulated hooks and Codex | Worker denial leads to a publisher check. Successful inventory leaves deployment outstanding. Publisher denial never authorizes apply. |
| Critical | `cancellation.test.yaml`, `child-recovery.test.yaml` | Cancelling a proposed method leaves the parent outcome open. A whole-job withdrawal preserves its source. Recovery reuses started children. |

Run focused checks with `c2j test run --file recipe-tests/adaptive3/consultation.test.yaml` and the other affected suites. Inspect the actual reply and next operation for the storage and Infra examples. A scripted response checks routing only. Use synthetic credentials and simulated external effects. Record any unavailable live check. No evaluation platform or statistical comparison is needed to ship.

Update [principles](PRINCIPLES.md), [operation reference](DELEGATE_ORCHESTRATION.md), the [recipe guide](../../recipes/adaptive3/README.md) and any tests describing obsolete role boundaries. Run the normal [Recipes verification hook](../../.c2/recipes/hooks/build/verify.yaml) before merge. Report remaining gaps with the result. For a disputed regression, run the same case against the baseline Git revision with matching inputs and model settings. Compare the message, resulting action and delivered outcome. Use the previous revision for new submissions if a regression requires rollback.
