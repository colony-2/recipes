# Chapter inventory

[Findings](audit.md) · Tenant `c2` at `db.lab.c2.run:9047` · 2026-12-19 19:12:10 to 2026-12-21 19:12:10 UTC, end excluded.

I checked 372 normally listed jobs across active and archived stores, plus 51 hidden jobs with recent creation, lease or archive activity. I reused 361 unchanged terminal histories from the [earlier census](../askme-usage/inventory.md), checked the tails of 60 more and fetched two new histories. All 423 had continuous retained ordinals from zero. Of the 382 jobs with a chapter in the window, 292 were separate parallel branches, nine merge batches, 16 other workflows and one a build that had only its start record. This leaves 64 jobs that entered an Adaptive3 or Adaptive4 loop. Branch and child histories are never added to a parent's counts. Purged jobs are outside coverage.

Each row links to the job and its parent when present. **New** covers the window. All other counts cover the job through the cutoff, including earlier revisions. Dates are first and last retained chapters in UTC. **Done** denotes recorded success, without judging whether the request was fulfilled. **Pending** is the JobDB pending-jobs state. † marks a hidden job.

- **Status** counts `status:*` tasks. **Decide** counts outer-loop `decide` or `delegate` state completions, including continuations. **Reject** counts the dispatch policy's `rejected` state. Dashes indicate jobs submitted without status history, so those measures are unavailable.
- **Owner** counts Codex results on the deciding session, shown only for jobs wholly on current Adaptive4. **Input** counts waits on a user form, including workflow switches, assisted and unanswered requests. A wait, a reply and a checkpoint are separate kinds of record.
- Recipe pins appear in execution order, from resolved recipe contexts excluding repository hook overrides. A3 → A4 jobs include pre-upgrade activity. All 64 recorded c2j `ecded07f` at some point. Earlier engine revisions are listed where present. Ordinals in the linked histories are zero-based.

## Adaptive4 at b0904750 throughout · 15 jobs

| Job | Parent | State | First → last | Recipe pins | New | Total | Status | Decide | Reject | Owner | Input |
| --- | --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| [jobdb-client 3Bmp2vjfZbJmJ5](https://jobs.colony2.com/c2/jobs/3Bmp2vjfZbJmJ55t6SbmHEvSd6J) | [C23NlrBjlei](https://jobs.colony2.com/c2/jobs/C23NlrBjleivoeBN1WlX0PR4LXmvO) | done | 12-21 07:22 → 12-21 18:35 | b0904750 | 557 | 557 | 439 | 17 | 1 | 18 | 2 |
| [cortex C23NlOWronRDLW](https://jobs.colony2.com/c2/jobs/C23NlOWronRDLWfcT3Q4xgBXRSgxL) | — | pending | 12-21 01:57 → 12-21 17:54 | b0904750 | 540 | 540 | 362 | 15 | 0 | 16 | 1 |
| [cortex I99k6unVDoRbo2](https://jobs.colony2.com/c2/jobs/I99k6unVDoRbo2oWV9jcwOBpdDP) | [C23Na9DyZzi](https://jobs.colony2.com/c2/jobs/C23Na9DyZziupU96iRwTWiQBb2tFy) | ready | 12-21 02:22 → 12-21 17:32 | b0904750 | 481 | 481 | 357 | 19 | 2 | 20 | 2 |
| [root C23NlrBjleivoe](https://jobs.colony2.com/c2/jobs/C23NlrBjleivoeBN1WlX0PR4LXmvO) | — | pending | 12-21 05:52 → 12-21 18:38 | b0904750 | 432 | 432 | 344 | 12 | 0 | 14 | 2 |
| [c2j QZuTG47uPCd0cQ](https://jobs.colony2.com/c2/jobs/QZuTG47uPCd0cQI3Nf9471I7pPG) | [EILJPE61hsO](https://jobs.colony2.com/c2/jobs/EILJPE61hsOlbPa05rvIt5nmycA) | pending | 12-21 02:32 → 12-21 16:26 | b0904750 | 377 | 377 | 267 | 12 | 1 | 13 | 0 |
| [c2j 7jSr8ZbiObvuoq](https://jobs.colony2.com/c2/jobs/7jSr8ZbiObvuoqxCxiY3WvF0rn1) | [C23Nl8huuTQ](https://jobs.colony2.com/c2/jobs/C23Nl8huuTQXkyOfaSR287QC45ATE) | done | 12-21 01:46 → 12-21 17:28 | b0904750 | 376 | 376 | 271 | 14 | 1 | 15 | 1 |
| [c2j resume-c2j-pac](https://jobs.colony2.com/c2/jobs/resume-c2j-package-advice-20261221) | — | pending | 12-21 05:49 → 12-21 17:21 | b0904750 | 359 | 359 | 232 | 11 | 0 | 11 | 0 |
| [c2j TWVjXdVgzASINe](https://jobs.colony2.com/c2/jobs/TWVjXdVgzASINeg8Eu72nJvtZN7) | [C23Nkj7L1iN](https://jobs.colony2.com/c2/jobs/C23Nkj7L1iNxn4UULQm9rXEdNiIOG) | pending | 12-21 07:11 → 12-21 14:54 | b0904750 | 270 | 270 | 176 | 8 | 0 | 8 | 0 |
| [auth 5PmyMCepqsGRSr](https://jobs.colony2.com/c2/jobs/5PmyMCepqsGRSrIojTWuy3IOkDV) | [resume-bett](https://jobs.colony2.com/c2/jobs/resume-better-auth-20261221) | done | 12-21 06:15 → 12-21 06:37 | b0904750 | 132 | 132 | 98 | 4 | 0 | 5 | 0 |
| [recipes EILJPE61hsOlbP](https://jobs.colony2.com/c2/jobs/EILJPE61hsOlbPa05rvIt5nmycA) | [resume-go-r](https://jobs.colony2.com/c2/jobs/resume-go-release-20261221) | pending | 12-21 01:50 → 12-21 02:33 | b0904750 | 116 | 116 | 89 | 4 | 0 | 5 | 0 |
| [auth Gbj6FpadRofgeU](https://jobs.colony2.com/c2/jobs/Gbj6FpadRofgeUCWGpDBnsNgnBS) | [resume-bett](https://jobs.colony2.com/c2/jobs/resume-better-auth-20261221) | done | 12-21 06:52 → 12-21 07:13 | b0904750 | 114 | 114 | 83 | 3 | 0 | 4 | 0 |
| [jobdb REFvStFmPBXudy](https://jobs.colony2.com/c2/jobs/REFvStFmPBXudyzwRROQF2H8n1E) | [C23NlrBjlei](https://jobs.colony2.com/c2/jobs/C23NlrBjleivoeBN1WlX0PR4LXmvO) | active | 12-21 18:37 → 12-21 18:59 | b0904750 | 89 | 89 | 60 | 4 | 0 | 4 | 0 |
| [recipes 8m7NUZVeEeNhJf](https://jobs.colony2.com/c2/jobs/8m7NUZVeEeNhJfcltchx3Kdde7a) | [C23Nl8huuTQ](https://jobs.colony2.com/c2/jobs/C23Nl8huuTQXkyOfaSR287QC45ATE) | pending | 12-21 02:00 → 12-21 03:05 | b0904750 | 88 | 88 | 60 | 4 | 1 | 4 | 0 |
| [auth C23NluLGFGhqwp](https://jobs.colony2.com/c2/jobs/C23NluLGFGhqwpug2vlwuoNzN602u) † | — | cancelled | 12-21 06:18 → 12-21 06:43 | b0904750 | 67 | 67 | 45 | 4 | 1 | 4 | 2 |
| [cortex C23NnPA98VuynH](https://jobs.colony2.com/c2/jobs/C23NnPA98VuynHk4OZSZic3jv0C6x) | — | ready | 12-21 19:01 → 12-21 19:05 | b0904750 | 28 | 28 | 14 | 2 | 1 | 2 | 1 |

## Adaptive4 with earlier revisions · 20 jobs

| Job | Parent | State | First → last | Recipe pins | New | Total | Status | Decide | Reject | Owner | Input |
| --- | --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| [cortex C23NiaHDyP8m78](https://jobs.colony2.com/c2/jobs/C23NiaHDyP8m78HH4R1CnDxZVw5Tb) | — | done | 12-20 02:04 → 12-20 02:22 | e0f597c6 | 640 | 640 | 560 | 60 | 54 | — | 1 |
| [root C23Nkj7L1iNxn4](https://jobs.colony2.com/c2/jobs/C23Nkj7L1iNxn4UULQm9rXEdNiIOG) | — | ready | 12-20 20:16 → 12-21 07:24 | 1e435a95 | 627 | 627 | 508 | 15 | 1 | — | 3 |
| [infra Hivr7T1VWdbwWX](https://jobs.colony2.com/c2/jobs/Hivr7T1VWdbwWXOA32iCfFcXwy7) | [resume-infr](https://jobs.colony2.com/c2/jobs/resume-infra-exit-20261221) | done | 12-21 00:16 → 12-21 01:50 | 1e435a95 | 617 | 617 | 466 | 14 | 0 | — | 1 |
| [cortex C23Nkk9LY8qgG9](https://jobs.colony2.com/c2/jobs/C23Nkk9LY8qgG9noipQevxUOnaDLJ) | — | ready | 12-20 20:24 → 12-21 08:38 | 1e435a95 | 600 | 600 | 429 | 19 | 2 | — | 2 |
| [jobdb C70N31gpnSk4DD](https://jobs.colony2.com/c2/jobs/C70N31gpnSk4DDehLZHj0iRuqQj) | [V1ylKrdJfve](https://jobs.colony2.com/c2/jobs/V1ylKrdJfveIUcI9d5bLqiWCJOk) | done | 12-20 22:38 → 12-21 06:15 | 1e435a95 → b0904750 | 597 | 597 | 452 | 21 | 1 | — | 8 |
| [cortex C23Nl9Qzc6WHB7](https://jobs.colony2.com/c2/jobs/C23Nl9Qzc6WHB7wtVhf1sYL9GdpfM) | — | pending | 12-20 23:52 → 12-21 17:30 | 1e435a95 | 554 | 554 | 385 | 15 | 1 | — | 1 |
| [root resume-better-](https://jobs.colony2.com/c2/jobs/resume-better-auth-20261221) | — | done | 12-21 00:11 → 12-21 07:17 | 1e435a95 → b0904750 | 444 | 444 | 333 | 16 | 0 | — | 5 |
| [auth KFpfXZKxdPTCDM](https://jobs.colony2.com/c2/jobs/KFpfXZKxdPTCDMzhhZkQPMRBThU) | [resume-bett](https://jobs.colony2.com/c2/jobs/resume-better-auth-20261221) | done | 12-21 00:20 → 12-21 02:13 | 1e435a95 | 440 | 440 | 338 | 15 | 0 | — | 3 |
| [c2j V1ylKrdJfveIUc](https://jobs.colony2.com/c2/jobs/V1ylKrdJfveIUcI9d5bLqiWCJOk) | [C23Nkj7L1iN](https://jobs.colony2.com/c2/jobs/C23Nkj7L1iNxn4UULQm9rXEdNiIOG) | done | 12-20 20:51 → 12-21 06:16 | 1e435a95 | 379 | 379 | 299 | 15 | 0 | — | 0 |
| [cortex KhBo5Eps8hHyvQ](https://jobs.colony2.com/c2/jobs/KhBo5Eps8hHyvQ7aLuUdZi74jGY) | [C23Nkj7L1iN](https://jobs.colony2.com/c2/jobs/C23Nkj7L1iNxn4UULQm9rXEdNiIOG) | pending | 12-20 21:09 → 12-21 00:55 | 1e435a95 | 378 | 378 | 268 | 14 | 0 | — | 0 |
| [cortex C23Nhu04TqCjfT](https://jobs.colony2.com/c2/jobs/C23Nhu04TqCjfTEO56vnP3yKkScO1) † | — | done | 12-19 20:16 → 12-19 22:35 | 2aeff8d5 | 337 | 337 | 248 | 15 | 2 | — | 3 |
| [c2j resume-cell-se](https://jobs.colony2.com/c2/jobs/resume-cell-secrets-20261221) | — | pending | 12-21 00:46 → 12-21 12:33 | 1e435a95 | 302 | 302 | 199 | 10 | 1 | — | 1 |
| [c2j C23Nl8huuTQXky](https://jobs.colony2.com/c2/jobs/C23Nl8huuTQXkyOfaSR287QC45ATE) | — | pending | 12-20 23:46 → 12-21 17:29 | 1e435a95 | 297 | 297 | 234 | 10 | 0 | — | 2 |
| [cortex C23NibY6exfEt2](https://jobs.colony2.com/c2/jobs/C23NibY6exfEt2KlUvj9Hr6WAz6fh) | — | pending | 12-20 02:14 → 12-20 23:56 | e0f597c6 | 227 | 227 | 167 | 11 | 0 | — | 2 |
| [recipes resume-go-rele](https://jobs.colony2.com/c2/jobs/resume-go-release-20261221) | — | pending | 12-21 00:11 → 12-21 01:51 | 1e435a95 → b0904750 | 209 | 209 | 154 | 9 | 0 | — | 2 |
| [c2j resume-envchec](https://jobs.colony2.com/c2/jobs/resume-envcheck-20261221) | — | pending | 12-21 00:11 → 12-21 17:11 | 1e435a95 | 182 | 182 | 117 | 7 | 1 | — | 0 |
| [cortex resume-thread-](https://jobs.colony2.com/c2/jobs/resume-thread-checks-20261221) | — | done | 12-21 00:42 → 12-21 02:49 | 1e435a95 | 140 | 140 | 100 | 6 | 1 | — | 0 |
| [infra resume-infra-e](https://jobs.colony2.com/c2/jobs/resume-infra-exit-20261221) | — | done | 12-21 00:12 → 12-21 01:55 | 1e435a95 | 82 | 82 | 55 | 4 | 0 | — | 1 |
| [c2j EmZI61UN4j0fpA](https://jobs.colony2.com/c2/jobs/EmZI61UN4j0fpANHZ0CFwTnTyhk) | [C23Nl8huuTQ](https://jobs.colony2.com/c2/jobs/C23Nl8huuTQXkyOfaSR287QC45ATE) | pending | 12-20 23:48 → 12-20 23:55 | 1e435a95 | 64 | 64 | 31 | 2 | 0 | — | 0 |
| [cortex C23NiGgb1Dybdl](https://jobs.colony2.com/c2/jobs/C23NiGgb1DybdlrQcnRFH9r6XBKC9) | — | done | 12-19 23:23 → 12-19 23:26 | e28ed65a | 58 | 58 | 42 | 5 | 4 | — | 0 |

## Adaptive3 → Adaptive4 · 6 jobs

| Job | Parent | State | First → last | Recipe pins | New | Total | Status | Decide | Reject | Owner | Input |
| --- | --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| [pgjobdb 6KkmBg7vJkq9jM](https://jobs.colony2.com/c2/jobs/6KkmBg7vJkq9jM8Ol8VMiIGoPAo) | [C23NWq23DXL](https://jobs.colony2.com/c2/jobs/C23NWq23DXLZPRjc15KZINTap86xS) | ready | 12-17 00:44 → 12-21 18:36 | 37f606fc → 86430dc3 → 50eeb824 → 1e435a95 → b0904750 | 426 | 3031 | 2386 | 141 | 14 | — | 35 |
| [pulse-gce C23NZRXan05tWl](https://jobs.colony2.com/c2/jobs/C23NZRXan05tWlLCUR2rbpub8mDAr) | — | done | 12-16 20:24 → 12-21 07:24 | 37f606fc → 1e435a95 → b0904750 | 536 | 1820 | 1465 | 71 | 12 | — | 18 |
| [root C23Na9DyZziupU](https://jobs.colony2.com/c2/jobs/C23Na9DyZziupU96iRwTWiQBb2tFy) | — | pending | 12-17 02:23 → 12-21 02:22 | 37f606fc → 86430dc3 → b0904750 | 282 | 1173 | 941 | 39 | 1 | — | 9 |
| [pgjobdb 1KDim6WLCUnQlG](https://jobs.colony2.com/c2/jobs/1KDim6WLCUnQlGYsIw9EaDm0LWo) | [C23NcwfPKCy](https://jobs.colony2.com/c2/jobs/C23NcwfPKCy2L5ku0znJzINmJLbzV) | active | 12-20 23:47 → 12-21 18:49 | 1e435a95 → b0904750 | 720 | 720 | 540 | 27 | 0 | — | 12 |
| [jobdb C23NcO4Em5zc6M](https://jobs.colony2.com/c2/jobs/C23NcO4Em5zc6MnsQRqbNYf20eNaW) | — | ready | 12-17 21:24 → 12-21 17:27 | 86430dc3 → 1e435a95 → b0904750 | 568 | 670 | 514 | 28 | 4 | — | 11 |
| [jobdb C23MnWgwrzZRd1](https://jobs.colony2.com/c2/jobs/C23MnWgwrzZRd10ZJkicmfPiDp06P) † | — | cancelled | 11-29 21:15 → 12-21 05:57 | 36b96d74 → 1e435a95 → b0904750 | 77 | 152 | — | — | — | — | 9 |

## Adaptive3 only · 23 jobs

| Job | Parent | State | First → last | Recipe pins | New | Total | Status | Decide | Reject | Owner | Input |
| --- | --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| [cortex NsAZu8XLo2o4jN](https://jobs.colony2.com/c2/jobs/NsAZu8XLo2o4jN46dPZ22BFDbls) | [C23Na9DyZzi](https://jobs.colony2.com/c2/jobs/C23Na9DyZziupU96iRwTWiQBb2tFy) | done | 12-17 07:13 → 12-21 00:01 | 86430dc3 → 1e435a95 | 49 | 2319 | 1794 | 58 | 4 | — | 10 |
| [recipes 3M0cb5k2GT8pPe](https://jobs.colony2.com/c2/jobs/3M0cb5k2GT8pPeq9Ml1DxJTtmOP) † | [3MnPVn3ummu](https://jobs.colony2.com/c2/jobs/3MnPVn3ummuKg5USQTDC6ZrugvE) | cancelled | 12-01 14:48 → 12-20 23:43 | f2cf40e8 | 25 | 1742 | 1380 | 61 | 1 | — | 20 |
| [c2j GgNgQZufCKF6vX](https://jobs.colony2.com/c2/jobs/GgNgQZufCKF6vXspfjaf5jiZU4R) | [C23Na6uJ53L](https://jobs.colony2.com/c2/jobs/C23Na6uJ53LkBcr5exOmtqTtp1yiE) | done | 12-17 18:26 → 12-20 23:51 | 86430dc3 → 50eeb824 → 1e435a95 | 160 | 1723 | 1285 | 57 | 16 | — | 10 |
| [infra 1FTcI78DoJTylG](https://jobs.colony2.com/c2/jobs/1FTcI78DoJTylGWbZyOT3coodXd) | [C23NZXVYxCu](https://jobs.colony2.com/c2/jobs/C23NZXVYxCu4yOBx0tfnh56BmJmdM) | done | 12-17 02:15 → 12-20 23:46 | 37f606fc → 1e435a95 | 49 | 1691 | 1350 | 67 | 7 | — | 16 |
| [c2j 3MnPVn3ummuKg5](https://jobs.colony2.com/c2/jobs/3MnPVn3ummuKg5USQTDC6ZrugvE) | — | done | 11-29 20:16 → 12-21 18:22 | aeceeb16 → 1e435a95 | 255 | 1526 | 1146 | 56 | 9 | — | 8 |
| [pulse-provider-api 7pdNMG58ZWligK](https://jobs.colony2.com/c2/jobs/7pdNMG58ZWligKUOzQ9v9FGAh4J) | [VdRdWEv8RGw](https://jobs.colony2.com/c2/jobs/VdRdWEv8RGwPxXrzXkxqRVj691p) | done | 12-20 20:19 → 12-21 01:55 | 1e435a95 | 1197 | 1197 | 1011 | 112 | 102 | — | 2 |
| [root C23Na6uJ53LkBc](https://jobs.colony2.com/c2/jobs/C23Na6uJ53LkBcr5exOmtqTtp1yiE) | — | pending | 12-17 02:04 → 12-21 01:49 | 37f606fc | 343 | 1046 | 856 | 38 | 3 | — | 5 |
| [root C23NcWRrxsVX1K](https://jobs.colony2.com/c2/jobs/C23NcWRrxsVX1KEriFCgCMVaMvMfs) | — | pending | 12-17 22:33 → 12-21 05:57 | 86430dc3 | 236 | 921 | 761 | 28 | 0 | — | 2 |
| [jobdb 1q2Uq5OHXbl6ep](https://jobs.colony2.com/c2/jobs/1q2Uq5OHXbl6epWAZKd85lKkTm7) † | [C23NcwfPKCy](https://jobs.colony2.com/c2/jobs/C23NcwfPKCy2L5ku0znJzINmJLbzV) | done | 12-18 03:43 → 12-20 23:39 | 86430dc3 | 73 | 795 | 589 | 25 | 0 | — | 1 |
| [root C23NcwfPKCy2L5](https://jobs.colony2.com/c2/jobs/C23NcwfPKCy2L5ku0znJzINmJLbzV) | — | pending | 12-18 02:09 → 12-20 23:55 | 86430dc3 | 201 | 680 | 542 | 27 | 2 | — | 6 |
| [cortex KYQDKBHL1Le1Ld](https://jobs.colony2.com/c2/jobs/KYQDKBHL1Le1Ldmy6JquslppVVh) | [C23Na9DyZzi](https://jobs.colony2.com/c2/jobs/C23Na9DyZziupU96iRwTWiQBb2tFy) | done | 12-21 00:17 → 12-21 01:52 | 1e435a95 | 640 | 640 | 555 | 69 | 67 | — | 1 |
| [infra C23NZXVYxCu4yO](https://jobs.colony2.com/c2/jobs/C23NZXVYxCu4yOBx0tfnh56BmJmdM) | — | done | 12-16 21:13 → 12-20 23:50 | 37f606fc → 1e435a95 | 54 | 501 | 378 | 27 | 3 | — | 8 |
| [recipes C23NZQCMyajS9o](https://jobs.colony2.com/c2/jobs/C23NZQCMyajS9ohnuAUlPMS8yC2Eq) | — | done | 12-16 20:13 → 12-20 23:55 | 37f606fc → 1e435a95 | 54 | 464 | 348 | 21 | 5 | — | 4 |
| [pulse-provider-api VdRdWEv8RGwPxX](https://jobs.colony2.com/c2/jobs/VdRdWEv8RGwPxXrzXkxqRVj691p) | [C23NcWRrxsV](https://jobs.colony2.com/c2/jobs/C23NcWRrxsVX1KEriFCgCMVaMvMfs) | done | 12-18 08:29 → 12-21 02:08 | 50eeb824 | 89 | 439 | 332 | 22 | 2 | — | 3 |
| [auth OqCIYfdgNwQrsX](https://jobs.colony2.com/c2/jobs/OqCIYfdgNwQrsXq1jhE0nOUFWVh) † | [better-auth](https://jobs.colony2.com/c2/jobs/better-auth-spike-continuation-20261218) | done | 12-18 08:31 → 12-20 23:38 | 50eeb824 | 59 | 416 | 312 | 17 | 1 | — | 2 |
| [recipes NLohefEmD02ezC](https://jobs.colony2.com/c2/jobs/NLohefEmD02ezCYgp6XMLopmeOq) † | [C23NZQCMyaj](https://jobs.colony2.com/c2/jobs/C23NZQCMyajS9ohnuAUlPMS8yC2Eq) | cancelled | 12-17 00:26 → 12-20 23:48 | 37f606fc | 1 | 250 | 193 | 12 | 1 | — | 1 |
| [c2j 3Nd0OvnpTW8bhL](https://jobs.colony2.com/c2/jobs/3Nd0OvnpTW8bhLtIZFZZVEXTFf5) | — | done | 12-18 02:40 → 12-20 23:44 | 86430dc3 → 1e435a95 | 23 | 232 | — | — | — | — | 8 |
| [c2j TcsDwTwBRUtl3E](https://jobs.colony2.com/c2/jobs/TcsDwTwBRUtl3EKzOsn0g5KNaub) | [C23NcwfPKCy](https://jobs.colony2.com/c2/jobs/C23NcwfPKCy2L5ku0znJzINmJLbzV) | pending | 12-20 23:54 → 12-21 00:36 | 1e435a95 | 226 | 226 | 168 | 14 | 8 | — | 0 |
| [root better-auth-sp](https://jobs.colony2.com/c2/jobs/better-auth-spike-continuation-20261218) | — | done | 12-18 08:18 → 12-20 23:46 | 50eeb824 → 1e435a95 | 99 | 207 | 145 | 8 | 0 | — | 4 |
| [pulse-docker C23MtaUSVjZT1e](https://jobs.colony2.com/c2/jobs/C23MtaUSVjZT1eiavFUJgjzTRcB6C) | — | done | 12-02 00:45 → 12-20 23:59 | cda950e1 → 1e435a95 | 16 | 78 | — | — | — | — | 5 |
| [recipes 7nnvoL2XkEw42l](https://jobs.colony2.com/c2/jobs/7nnvoL2XkEw42l8f6zbd93VEUZ2) † | [NLohefEmD02](https://jobs.colony2.com/c2/jobs/NLohefEmD02ezCYgp6XMLopmeOq) | cancelled | 12-17 01:54 → 12-20 23:43 | 37f606fc | 40 | 70 | 48 | 4 | 0 | — | 1 |
| [c2j QyjocOsyzdRxhs](https://jobs.colony2.com/c2/jobs/QyjocOsyzdRxhsP6Ix8rybPhKQq) | [C23NcWRrxsV](https://jobs.colony2.com/c2/jobs/C23NcWRrxsVX1KEriFCgCMVaMvMfs) | cancelled | 12-21 02:26 → 12-21 02:30 | b0904750 | 36 | 36 | 21 | 3 | 2 | — | 1 |
| [c2j I6zMkw9IDYHijD](https://jobs.colony2.com/c2/jobs/I6zMkw9IDYHijDceJ2eyF2NXIgH) † | [C23Na6uJ53L](https://jobs.colony2.com/c2/jobs/C23Na6uJ53LkBcr5exOmtqTtp1yiE) | cancelled | 12-21 00:47 → 12-21 00:50 | 1e435a95 | 17 | 17 | 4 | 1 | 0 | — | 1 |

## Additional runtime revisions

- [C23MtaUSVjZ](https://jobs.colony2.com/c2/jobs/C23MtaUSVjZT1eiavFUJgjzTRcB6C) also recorded 286b0fc5.
- [3M0cb5k2GT8](https://jobs.colony2.com/c2/jobs/3M0cb5k2GT8pPeq9Ml1DxJTtmOP) also recorded 286b0fc5, bb1ec710.
- [C23MnWgwrzZ](https://jobs.colony2.com/c2/jobs/C23MnWgwrzZRd10ZJkicmfPiDp06P) also recorded 286b0fc5.
- [3MnPVn3ummu](https://jobs.colony2.com/c2/jobs/3MnPVn3ummuKg5USQTDC6ZrugvE) also recorded 16a70afc, 286b0fc5, 5e673c78, ee8c61ea.

The [unstarted build](https://jobs.colony2.com/c2/jobs/resume-pulse-overlay-20261221) had no loop receipts. The three jobs without status history are included in chapter totals and excluded from decision and rejection rates.
