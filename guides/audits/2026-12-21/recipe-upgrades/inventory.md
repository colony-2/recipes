# Job and recovery inventory

Snapshot on December 21, 2026 at 00:04 UTC, tenant `c2`. The 84 visible jobs comprised 16 completed, 23 cancelled, 22 active, 15 waiting on jobs, four awaiting futures, two ready and two with crash concerns. The cohort consists of the ten completed jobs with a recorded upgrade takeover. Recovery checks follow their current parents and successors separately.

## Faulty withdrawals

The two chapter numbers below identify the latest takeover and the Codex output that requested withdrawal. Each output has a producer artifact named `stdout.jsonl`. All eight selected Recipes `1e435a95` at the legacy path.

| Original job | Chapters | What the requester actually directed | Recovery |
| --- | --- | --- | --- |
| [Pulse Docker](https://jobs.colony2.com/c2/jobs/C23MtaUSVjZT1eiavFUJgjzTRcB6C) | 74, 75 | At 62, upgrade and wait for the package work. | [Resume overlays](https://jobs.colony2.com/c2/jobs/resume-pulse-overlay-20261221) has the four chapter 53 documents and an exact wait for [package advice](https://jobs.colony2.com/c2/jobs/C23NcWRrxsVX1KEriFCgCMVaMvMfs) to reach a terminal outcome. |
| [Infra coordinator](https://jobs.colony2.com/c2/jobs/C23NZXVYxCu4yOBx0tfnh56BmJmdM) | 483, 486 | At 336, deliver a working exit node. Its apparent withdrawal came from the child. | [Resume deployment](https://jobs.colony2.com/c2/jobs/resume-infra-exit-20261221) owns both Infra jobs. It started [inventory](https://jobs.colony2.com/c2/jobs/Hivr7T1VWdbwWXOA32iCfFcXwy7) before any apply. |
| [Infra delivery](https://jobs.colony2.com/c2/jobs/1FTcI78DoJTylGWbZyOT3coodXd) | 1674, 1677 | At 1642, upgrade and reassess constraints. Both withdrawals used submission `d22e853a…`. | The coordinator has the chapter 446 activation patch and 986 deployment evidence. No second deployment was requested. |
| [Recipes Go release](https://jobs.colony2.com/c2/jobs/C23NZQCMyajS9ohnuAUlPMS8yC2Eq) | 446, 449 | At 47, complete the work. Acceptances followed at 266 and 350. | [Finish the recipe](https://jobs.colony2.com/c2/jobs/resume-go-release-20261221) received the saved outcome and chapter 318 patch. It entered verification. Live publishing stays disabled. |
| [c2j cell secrets](https://jobs.colony2.com/c2/jobs/GgNgQZufCKF6vXspfjaf5jiZU4R) | 1595, 1706 | At 1563, upgrade to the latest recipe. | The [Root parent](https://jobs.colony2.com/c2/jobs/C23Na6uJ53LkBcr5exOmtqTtp1yiE) was asked to resume at 859. Reusing the agreement returned the old ID at 874. The revised offer at 961 reverted to Adaptive3. After [Adaptive4 recovery](https://jobs.colony2.com/c2/jobs/resume-cell-secrets-20261221) was submitted, Root started [another delivery](https://jobs.colony2.com/c2/jobs/I6zMkw9IDYHijDceJ2eyF2NXIgH) on that revision. Root owns delivery. Its child reached an input wait at 16 after declining the task at 9. The recovery must check for overlap and avoid duplicate release. |
| [Better Auth](https://jobs.colony2.com/c2/jobs/better-auth-spike-continuation-20261218) | 166, 192 | At 134, upgrade and proceed. The requester accepted L3 at 184. | [Root continuation](https://jobs.colony2.com/c2/jobs/resume-better-auth-20261221) received the original plan and started the [local Auth spike](https://jobs.colony2.com/c2/jobs/KFpfXZKxdPTCDMzhhZkQPMRBThU). Later decisions remain reserved. |
| [Worker envcheck](https://jobs.colony2.com/c2/jobs/3Nd0OvnpTW8bhLtIZFZZVEXTFf5) | 221, 229 | At 227 the requester accepted the CLI-only change and excluded GitHub Actions. | [Finish envcheck](https://jobs.colony2.com/c2/jobs/resume-envcheck-20261221) received the chapter 193 patch and outcome. Fresh candidate checks started. |
| [Cortex thread delivery](https://jobs.colony2.com/c2/jobs/NsAZu8XLo2o4jN46dPZ22BFDbls) | 2302, 2305 | At 2270, upgrade to the latest recipe. | The [Root parent](https://jobs.colony2.com/c2/jobs/C23Na9DyZziupU96iRwTWiQBb2tFy) commissioned [a replacement](https://jobs.colony2.com/c2/jobs/KYQDKBHL1Le1Ldmy6JquslppVVh). After 64 rejected choices this Adaptive3 child paused at progress review 593. [Adaptive4 verification only](https://jobs.colony2.com/c2/jobs/resume-thread-checks-20261221) has the chapter 2093 Git pack and 2161 pin, receipt and diff. Release stays with the existing owner. |

## Other upgrades

- [JobDB cell secrets](https://jobs.colony2.com/c2/jobs/0dAFRRLpE2Xbx0NRrdIgXavTEWl) upgraded at 427 to `86430dc3` and recorded a merge at `ebbc1121406f`. This was real delivery.
- [Root package advice](https://jobs.colony2.com/c2/jobs/C23NWgG5CIy9H4N5CPCEgF7iMTysR) upgraded at 1333 to `37f606fc`. The requester asked for a rerun at 2371. The job reported at 2381 that its budget was exhausted and no rerun had started. [The current coordinator](https://jobs.colony2.com/c2/jobs/C23NcWRrxsVX1KEriFCgCMVaMvMfs) explicitly names this predecessor. Pulse waits for that coordinator.

## How to verify a result

Use `c2j job log JOB --json` to identify the recorded task and `c2j job artifacts JOB --task TASK` for its evidence. Compare the final assistant message with the recorded response and inspect `c2j job result JOB --json`. Check `c2j job dag JOB --json` for the actual delivery ID and `c2j job dependencies history JOB` for the actual wait. A new agreement, a pending verification and a completed dependency each prove different things.
