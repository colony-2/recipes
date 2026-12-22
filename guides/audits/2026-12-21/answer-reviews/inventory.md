# Review inventory

The window runs from December 20, 2026 at 03:47:48 UTC through December 21 at 03:47:48 UTC, excluding the endpoint. I paged the tenant c2 listing and inspected retained chapter sequences for all 195 visible jobs, including jobs created before the window. I counted distinct generated input request IDs by chapter creation time. Seven waits were still open when rechecked at 03:55 UTC. Nine more forms created earlier received replies in the window and are excluded from the 55. The listing omits hidden and purged history. UI impressions and time spent reading are unknown.

## Seven forms still waiting for input

The next steps below are recommendations. I made no submissions or changes to the jobs.

| Job and form | What is actually pending | Suggested handling |
| --- | --- | --- |
| [PostgreSQL comments](https://jobs.colony2.com/c2/jobs/1KDim6WLCUnQlGYsIw9EaDm0LWo) · Answer 165 | The owner needs a writable implementation task. It already has the fresh-install correction and final review hold. | Recover into implementation, run the PostgreSQL tests and explain the schema changes before merge. No further scope confirmation needed. |
| [Pulse GCE](https://jobs.colony2.com/c2/jobs/C23NZRXan05tWlLCUR2rbpub8mDAr) · Answer 1453 | The owner wants JobDB to reconcile an uncertain queue submission. | Send a read-only consultation to JobDB. Preserve the hold on any retry until duplicate submission has been ruled out. |
| [JobDB guidance](https://jobs.colony2.com/c2/jobs/C23MnWgwrzZRd10ZJkicmfPiDp06P) · Question 104 | The owner needs to edit the saved documentation and reverify. Its attached diff and failed local verification describe the old candidate. | Apply the merged-hash correction and verify the current candidate. Keep the existing landing decision separate. |
| [JobDB authentication](https://jobs.colony2.com/c2/jobs/C23NcO4Em5zc6MnsQRqbNYf20eNaW) · Question 243 | The user explicitly limited delivery to merge and excluded deployment and lease revocation. The owner asks who coordinates issuer configuration. | Proceed with the JobDB plan and implementation. Consult Auth on the actual contract now. Treat live issuer setup as a deployment prerequisite unless it changes the mergeable interface. |
| [c2j package advice](https://jobs.colony2.com/c2/jobs/QyjocOsyzdRxhsP6Ix8rybPhKQq) · Decide how to continue 34 | The older delegate failed to choose a runnable operation three times. The parent and Pulse overlays are waiting. | Continue the existing assignment if replying. The owner should prepare its tools or start implementation. No release decision or change of scope is due. |
| [PostgreSQL scheduling](https://jobs.colony2.com/c2/jobs/6KkmBg7vJkq9jM8Ol8VMiIGoPAo) · Document review 2674 | The agreement requires review before removing the serving lock. This packet covers only a single-job cancellation probe. | Give feedback on that narrow finding if useful. Keep the lock and require the remaining concurrency and public polling evidence before the switch. Avoid repeatedly asking the person to judge individual tests. |
| [Better Auth](https://jobs.colony2.com/c2/jobs/resume-better-auth-20261221) · Your perspective 112 | Root reserved the next spike. Ordinary close and proxy reset did not reliably clean up Workers transactions. | The first substantive option diagnoses those two paths locally. The other choices move to concurrency or stop. This decision changes the work. |

## Every job that generated a form

A3 and A4 identify the adaptive workflow that generated each form. The revision comes from the executing task’s resolved recipe stack. Status comes from the listing. Times are UTC on December 20 or 21. Each row groups consecutive forms under their version. Numbers are chapter ordinals. Completed includes earlier withdrawals documented in the [upgrade audit](../recipe-upgrades/audit.md).

| Job | Parent | Status | First form | Revision and forms |
| --- | --- | --- | --- | --- |
| [root · C23Nkj7L1iN](https://jobs.colony2.com/c2/jobs/C23Nkj7L1iNxn4UULQm9rXEdNiIOG) | — | pending jobs | 20 20:19 | **A4 1e435a95** 28 Your perspective |
| [cortex · C23NibY6exf](https://jobs.colony2.com/c2/jobs/C23NibY6exfEt2KlUvj9Hr6WAz6fh) | — | pending jobs | 20 20:39 | **A4 e0f597c6** 163 Your perspective |
| [pulse-provider-api · 7pdNMG58ZWl](https://jobs.colony2.com/c2/jobs/7pdNMG58ZWligKUOzQ9v9FGAh4J) | [VdRdWEv8R](https://jobs.colony2.com/c2/jobs/VdRdWEv8RGwPxXrzXkxqRVj691p) | completed | 20 20:46 | **A3 1e435a95** 584 Decide how to continue, 1125 Result |
| [c2j · 3Nd0OvnpTW8](https://jobs.colony2.com/c2/jobs/3Nd0OvnpTW8bhLtIZFZZVEXTFf5) | — | completed | 20 23:39 | **A3 86430dc3** 214 Switch workflow<br>**A3 1e435a95** 225 Result |
| [root · better-auth](https://jobs.colony2.com/c2/jobs/better-auth-spike-continuation-20261218) | — | completed | 20 23:39 | **A3 50eeb824** 132 Proposed work, 153 Switch workflow<br>**A3 1e435a95** 182 Answer |
| [c2j · GgNgQZufCKF](https://jobs.colony2.com/c2/jobs/GgNgQZufCKF6vXspfjaf5jiZU4R) | [C23Na6uJ5](https://jobs.colony2.com/c2/jobs/C23Na6uJ53LkBcr5exOmtqTtp1yiE) | completed | 20 23:40 | **A3 50eeb824** 1582 Switch workflow |
| [infra · 1FTcI78DoJT](https://jobs.colony2.com/c2/jobs/1FTcI78DoJTylGWbZyOT3coodXd) | [C23NZXVYx](https://jobs.colony2.com/c2/jobs/C23NZXVYxCu4yOBx0tfnh56BmJmdM) | completed | 20 23:41 | **A3 37f606fc** 1661 Switch workflow |
| [pgjobdb · 6KkmBg7vJkq](https://jobs.colony2.com/c2/jobs/6KkmBg7vJkq9jM8Ol8VMiIGoPAo) | [C23NWq23D](https://jobs.colony2.com/c2/jobs/C23NWq23DXLZPRjc15KZINTap86xS) | ready | 20 23:42 | **A3 50eeb824** 2624 Switch workflow<br>**A3 1e435a95** 2674 Document review |
| [cortex · NsAZu8XLo2o](https://jobs.colony2.com/c2/jobs/NsAZu8XLo2o4jN46dPZ22BFDbls) | [C23Na9DyZ](https://jobs.colony2.com/c2/jobs/C23Na9DyZziupU96iRwTWiQBb2tFy) | completed | 20 23:43 | **A3 86430dc3** 2289 Switch workflow |
| [infra · C23NZXVYxCu](https://jobs.colony2.com/c2/jobs/C23NZXVYxCu4yOBx0tfnh56BmJmdM) | — | completed | 20 23:47 | **A3 37f606fc** 470 Switch workflow |
| [pgjobdb · 1KDim6WLCUn](https://jobs.colony2.com/c2/jobs/1KDim6WLCUnQlGYsIw9EaDm0LWo) | [C23NcwfPK](https://jobs.colony2.com/c2/jobs/C23NcwfPKCy2L5ku0znJzINmJLbzV) | ready | 20 23:47 | **A3 1e435a95** 15 Answer, 50 Answer, 73 Answer, 96 Answer, 119 Answer, 142 Answer, 165 Answer |
| [recipes · C23NZQCMyaj](https://jobs.colony2.com/c2/jobs/C23NZQCMyajS9ohnuAUlPMS8yC2Eq) | — | completed | 20 23:48 | **A3 37f606fc** 433 Switch workflow |
| [pulse-gce · C23NZRXan05](https://jobs.colony2.com/c2/jobs/C23NZRXan05tWlLCUR2rbpub8mDAr) | — | ready | 20 23:55 | **A3 37f606fc** 1385 Switch workflow<br>**A3 1e435a95** 1453 Answer |
| [c2j · 3MnPVn3ummu](https://jobs.colony2.com/c2/jobs/3MnPVn3ummuKg5USQTDC6ZrugvE) | — | pending jobs | 20 23:56 | **A3 aeceeb16** 1299 Switch workflow |
| [pulse-docker · C23MtaUSVjZ](https://jobs.colony2.com/c2/jobs/C23MtaUSVjZT1eiavFUJgjzTRcB6C) | — | completed | 20 23:57 | **A3 cda950e1** 67 Switch workflow |
| [jobdb · C23NcO4Em5z](https://jobs.colony2.com/c2/jobs/C23NcO4Em5zc6MnsQRqbNYf20eNaW) | — | ready | 21 00:00 | **A3 86430dc3** 121 Switch workflow<br>**A3 1e435a95** 147 Answer, 176 Question, 223 Question, 243 Question |
| [jobdb · C23MnWgwrzZ](https://jobs.colony2.com/c2/jobs/C23MnWgwrzZRd10ZJkicmfPiDp06P) | — | ready | 21 00:00 | **A3 36b96d74** 80 Switch workflow<br>**A3 1e435a95** 91 Question, 97 Question, 104 Question |
| [root · C23Na6uJ53L](https://jobs.colony2.com/c2/jobs/C23Na6uJ53LkBcr5exOmtqTtp1yiE) | — | pending jobs | 21 00:01 | **A3 37f606fc** 792 Requested tools, 857 Question |
| [c2j · C23Nl8huuTQ](https://jobs.colony2.com/c2/jobs/C23Nl8huuTQXkyOfaSR287QC45ATE) | — | pending jobs | 21 00:21 | **A4 1e435a95** 104 Your perspective, 212 Question |
| [cortex · KYQDKBHL1Le](https://jobs.colony2.com/c2/jobs/KYQDKBHL1Le1Ldmy6JquslppVVh) | [C23Na9DyZ](https://jobs.colony2.com/c2/jobs/C23Na9DyZziupU96iRwTWiQBb2tFy) | completed | 21 00:42 | **A3 1e435a95** 592 Decide how to continue |
| [c2j · resume-cell](https://jobs.colony2.com/c2/jobs/resume-cell-secrets-20261221) | — | pending jobs | 21 00:55 | **A4 1e435a95** 57 Question |
| [auth · KFpfXZKxdPT](https://jobs.colony2.com/c2/jobs/KFpfXZKxdPTCDMzhhZkQPMRBThU) | [resume-be](https://jobs.colony2.com/c2/jobs/resume-better-auth-20261221) | completed | 21 01:02 | **A4 1e435a95** 324 Result, 390 Document review, 415 Document review |
| [recipes · resume-go-r](https://jobs.colony2.com/c2/jobs/resume-go-release-20261221) | — | pending jobs | 21 01:42 | **A4 1e435a95** 143 Proposed work, 167 Switch workflow |
| [infra · Hivr7T1VWdb](https://jobs.colony2.com/c2/jobs/Hivr7T1VWdbwWXOA32iCfFcXwy7) | [resume-in](https://jobs.colony2.com/c2/jobs/resume-infra-exit-20261221) | completed | 21 01:48 | **A4 1e435a95** 515 Result |
| [infra · resume-infr](https://jobs.colony2.com/c2/jobs/resume-infra-exit-20261221) | — | completed | 21 01:52 | **A4 1e435a95** 56 Document review |
| [root · C23Na9DyZzi](https://jobs.colony2.com/c2/jobs/C23Na9DyZziupU96iRwTWiQBb2tFy) | — | pending jobs | 21 01:54 | **A3 86430dc3** 1052 Question, 1075 Switch workflow |
| [pulse-provider-api · VdRdWEv8RGw](https://jobs.colony2.com/c2/jobs/VdRdWEv8RGwPxXrzXkxqRVj691p) | [C23NcWRrx](https://jobs.colony2.com/c2/jobs/C23NcWRrxsVX1KEriFCgCMVaMvMfs) | completed | 21 01:56 | **A3 50eeb824** 404 Question |
| [root · resume-bett](https://jobs.colony2.com/c2/jobs/resume-better-auth-20261221) | — | ready | 21 02:15 | **A4 1e435a95** 112 Your perspective |
| [c2j · QyjocOsyzdR](https://jobs.colony2.com/c2/jobs/QyjocOsyzdRxhsP6Ix8rybPhKQq) | [C23NcWRrx](https://jobs.colony2.com/c2/jobs/C23NcWRrxsVX1KEriFCgCMVaMvMfs) | ready | 21 02:30 | **A3 b0904750** 34 Decide how to continue |
| [cortex · C23Nkk9LY8q](https://jobs.colony2.com/c2/jobs/C23Nkk9LY8qgG9noipQevxUOnaDLJ) | — | pending jobs | 21 02:43 | **A4 1e435a95** 343 Proposed work |

## Counting the interruptions

- Of 55 forms, 48 had human responses and seven were pending. Seventeen jobs produced one form, eight produced two, and five produced more than two. Fifteen of the 55 forms asked to switch workflows. These are counts in a window, not lifetime interaction counts.
- The ten Answer forms belong to four jobs. The PostgreSQL job alone produced seven requests across four review IDs. At chapters 17, 52, 98, 121 and 144 the human selected “That answers it”. Chapter 75 was a follow-up correcting the fresh-install scope. The owner recorded both that correction and the final review hold. There were zero writable turns. The extra Ask at 25 failed because a linked transcript was missing.
- Three additional Questions on the JobDB documentation job were internal editing instructions. The JobDB authentication Answer at 147 was an actual recommendation. After the human requested implementation at 149 the same owner selected Ask seven more times. Three of those attempts reached the person. The scope rejection after 157 and the reclassification at 166 illustrate why counting only displayed requests misses repeated selection failures.
- I verified digests for the raw output streams of the ten Answers and three JobDB documentation Questions. The last completed assistant messages matched the parsed responses. All thirteen displayed messages matched the corresponding instruction exactly. The PostgreSQL acceptance criteria, peer negotiation reports, JobDB draft and verification record, scheduler verdict, and Better Auth evidence informed the classifications.

## Owner choices and version differences

The following counts use standalone structured owner choices in the same window, including rejected attempts. They exclude nested next steps in work reports, consultations by receiving specialists and earlier schemas. A choice is neither a human interaction nor proof of execution.

| Workflow and revision | Jobs | Choices | Ask | Withdraw | Other |
| --- | ---: | ---: | ---: | ---: | ---: |
| A3 at `1e435a95` | 17 | 247 | 174 | 57 | 16 |
| A3 at `b0904750` | 1 | 3 | 1 | 2 | 0 |
| A4 at `1e435a95` | 16 | 91 | 9 | 0 | 82 |
| A4 at `b0904750` | 8 | 25 | 0 | 0 | 25 |

Two loops account for 179 of the 247 Adaptive3 choices at `1e435a95`. The [SDK job](https://jobs.colony2.com/c2/jobs/7pdNMG58ZWligKUOzQ9v9FGAh4J) took 110 turns across two sessions and eventually landed. The [old Cortex replacement](https://jobs.colony2.com/c2/jobs/KYQDKBHL1Le1Ldmy6JquslppVVh) took 69 turns in one session and withdrew. Even excluding both, 60 of 68 remaining choices were Ask or Withdraw. Assignments, session histories and review requirements differ by version. These data cannot estimate the effect of a schema change in isolation.

The [Cortex parent](https://jobs.colony2.com/c2/jobs/C23Na9DyZziupU96iRwTWiQBb2tFy) progressed after upgrading to Adaptive4. The [separate verification job](https://jobs.colony2.com/c2/jobs/resume-thread-checks-20261221) later deferred to [the active delivery](https://jobs.colony2.com/c2/jobs/I99k6unVDoRbo2oWV9jcwOBpdDP). The [package parent](https://jobs.colony2.com/c2/jobs/C23NcWRrxsVX1KEriFCgCMVaMvMfs) instead started a fresh child at the legacy entrypoint. Compare its delivery at 814 with the [child’s](https://jobs.colony2.com/c2/jobs/QyjocOsyzdRxhsP6Ix8rybPhKQq) first three decisions at 9, 14 and 23. The parent waits for that child at 828.
