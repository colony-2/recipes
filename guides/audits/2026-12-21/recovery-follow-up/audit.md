# Recovery review, December 21, 2026

Between 01:52 and 01:57 UTC I checked the seven replacement jobs listed in the [initial recovery inventory](../recipe-upgrades/inventory.md), their job trees, relevant waits outside those trees, and the decisions and receipts behind the reported progress. These seven replacements cover eight earlier closures. The separate JobDB design question is outside that count.

At 01:57 UTC six replacements were active or waiting and one had returned a specific blocker. No replacement had established its full intended delivery. There was meaningful progress, including a merged SDK dependency, a real infrastructure diagnostic, a restored Cortex patch and local Auth evidence. See the [job-by-job evidence](inventory.md).

## What went wrong

- I explicitly let Infra return deployment evidence or a precise blocker. The coordinator did the latter with Finish, which recorded a successful workflow. Its report properly says that the exit node is still missing. A coordinator responsible for continuing delivery should keep the blocked assignment open or identify who will resume it. An evidence-only child can complete its narrower assignment.
- Root's older Cortex child accepted an upgrade request as withdrawal before a new recipe took over. A separately submitted verification job did recover the candidate. Root could not find it in its own job tree. My separate submission left that connection implicit. In contrast, the cell-secrets parent now waits on its exact replacement ID.
- The Go release job did switch from Adaptive4 to the new revision and continued working. This does not exercise an old Adaptive3 owner choosing to start an upgrade. The earlier owner still chooses whether to enter that path.

## JobDB question

[JobDB](https://jobs.colony2.com/c2/jobs/C23NcO4Em5zc6MnsQRqbNYf20eNaW) framed the request as a proposal at 9. After advice from Auth and an initial review, the owner at 137 inherited an explanation task on Adaptive3 at revision 1e435a95. It gave a new recommendation but omitted the obsolete documents without revising them. The form at 147 asked whether the explanation sufficed.

The human explicitly requested implementation at 149. The owner recognized the new goal. At 157 it asked how to handle running jobs during cutover. The recipe rejected the repeated scope interruption. At 166 the owner labeled essentially the same question new evidence without another investigation. The form at 176 presented it. The choice matters for a live restart but does not prevent planning, a local implementation, or verifying a single JobDB read. The next useful step is to test the Auth integration and make the proposed restart policy explicit in the plan.
