# Eight unfinished jobs closed after recipe upgrades

On December 21, 2026, eight jobs reported success with `withdrawal.status` set to `withdrawn`. None had a requester decision to stop that assignment. The seven jobs reported by the requester include a parent and child for the same Infra deployment. The eighth job was a Cortex delivery. The [inventory](inventory.md) links to the source records and recoveries.

## What happened

1. The old workflows resolved a new Recipes commit, `1e435a95`. Their saved upgrade code still selected `recipes/adaptive3/continue.yaml`. That path restarted the Adaptive3 loop. The default build had moved to Adaptive4, but these jobs never went through the build entrypoint again.
2. In all eight jobs the final Codex assistant message in `stdout.jsonl` contained `action.name = withdraw`. I checked the artifact digest and compared that message with the recorded response. The objects matched and all eight passed schema validation. Six accompanying activity labels still described an action to take, including preparing a merge, verifying a candidate and coordinating a spike.
3. The old contract let a human comment serve as withdrawal evidence. One job used an acceptance with a note about GitHub Actions. The Infra parent used the same receipt as its child. The workflow returned an ordinary terminal result. JobDB recorded success and satisfied any waiter for terminal completion.

The raw outputs rule out a downstream conversion of another name into `withdraw` in this sample. In each recorded schema only Ask and Withdraw could start their action object with `name` in the observed property order. That is consistent with the [earlier selection investigation](../../2026-12-20/next-activity/implementation.md). The histories establish the unsafe decision and missing check. They cannot isolate the model's internal reason for the choice.

## Scope and ownership

The initial unpaginated JobDB listing for tenant `c2` contained 84 visible jobs at 00:04 UTC. I inspected all 16 completed jobs in that snapshot and followed the affected family relationships. Ten completed jobs used the continuation path. Eight had the failure above. One older upgrade delivered an actual JobDB merge. Another exhausted its activity allowance without rerunning the work. An existing Root successor already owns that recovery. These are counts for this snapshot only.

Recipes owns the selection contract, upgrade receiver, child receipts and completion rules. The target cells own delivery and verification. No change to Codex decoding or JobDB storage is indicated by these records. Historical successes remain in the job history. Always inspect withdrawal and actual effect receipts when interpreting them.

See the [implementation](implementation.md) and [verification](test-results.md).
