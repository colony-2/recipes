# Upgrade and completion changes

## Continuation

The [compatibility entrypoint](../../../../recipes/adaptive3/continue.yaml) keeps the path and checkpoint schema that published callers use. It forwards preflight and execution to the [current receiver](../../../../recipes/adaptive4/continue.yaml) at the selected revision. Only an Adaptive4 sender can keep its owner session. The old checkpoint still exists in history. A fresh owner gets the saved request, artifacts, settings, decision receipts, holds, children and activity budget. Earlier comments cannot initiate withdrawal after takeover. A child instruction that an old workflow copied into the parent's latest instruction is removed there and retained with the child.

Preflight performs no work. Execution stays in the caller's job. Failures after takeover propagate so the old workflow cannot repeat an external effect. The caller still determines its public result fields. New deliveries from the updated Adaptive3 code default to Adaptive4. Rejoining a saved agreement returns its existing job, including a terminal one. A replacement needs a fresh agreement or explicit continuation.

## Terminal decisions

A typed stop request in the latest reply can open a confirmation. Only a human Withdraw decision scoped to that job can close it as withdrawn. The Adaptive4 owner must quote the exact comment before the fixed form opens. Continue and Redirect keep the assignment active. A child stopping never replaces the parent's instructions. The parent sees the assignment status as `withdrawn` and the original workflow status as `completed`. This also applies to child results already collected when a job upgrades. Previously recorded external effects remain visible. The older direct workflow also counts well-formed rejected choices toward progress review, preventing a cycle between disallowed release and withdrawal requests.

Adaptive4 checks open child jobs and accepted changes still awaiting delivery at Finish. A verified patch requested in place of landing is still supported. Review and verification are separate from landing. An owner must still evaluate the substantive outcome, including work that was never registered as a child. A valid human withdrawal remains a distinct result on a completed workflow.

## Recovery

Already completed jobs cannot take a new step in place. Seven fresh builds use `resume_from` and the published Adaptive4 build at `1e435a95a28c8eed11199bc4482e94e41b8ba5f5`. Each has the original scope, subsequent decisions and selected artifacts checked against the producer’s SHA-256 digest. The Infra pair shares one coordinator. The Pulse job has an actual submission dependency. The [inventory](inventory.md) links each original to its successor.

The Cortex parent's new Adaptive3 child exhausted its allowance on 64 rejected choices. Once it paused at a human progress review, I confirmed the absence of any restored candidate or other active sibling and submitted a verification-only Adaptive4 job. It may return the verified patch and evidence. It cannot take over release. The existing owner retains release responsibility.

Root remains the coordinator for cell secrets. Proposals 911 and 931 selected Adaptive4, but the repaired proposal at 961 returned to the same Adaptive3 revision that failed. The proposal passed review at 975. When I submitted the Adaptive4 recovery there was no new delivery in Root's DAG. The recovery has the original Git pack and diff from task 1505 and the agreement documents from Root task 553. It must check for another delivery before implementation and again before integration, reuse its evidence, and preserve human review before release. Root subsequently launched its own Adaptive3 delivery for the same scope. Treat it as the primary delivery and avoid a second merge or publication. The two jobs have separate DAGs. Their coordination depends on the recovery following these instructions.

The recoveries run the published build. These local recipe edits affect future callers once published. Existing pinned jobs retain their code until they upgrade. No historical records, release grants or queue entries were rewritten.
