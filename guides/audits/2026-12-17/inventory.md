# Jobs inspected, December 15–17, 2026

The census used the c2 tenant on db.lab.c2.run:9047. It paged the read-only job query through all 2,806 retained records created by December 17 at 06:17:02 UTC, with active and archived stores and hidden jobs included. The preceding audit ended December 15 at 20:25:20 UTC. Creation or terminal archival in the new window selected 139 distinct jobs. Ten older, still-open jobs were also inspected for new activity. Purged records are outside coverage. [Previous inventory](../2026-12-15/inventory.md) · [Findings](audit.md)

Every row was checked for its recipe, outcome or current wait. For the 67 build or Adaptive3 entrypoints, the review also screened chapter histories for in-window delegate decisions, input forms, human replies and failures. Events inherited from before a job’s creation were excluded. Counts use distinct request and human submission IDs per job. Integration decisions were checked against the actual action and result seen by the next delegate. A zero in a helper row means no human review was counted there. The job status is the census observation, and terminal archival is the completion time used by the prior audit.

| Period (UTC) | Jobs started | Jobs finished | Distinct starts or finishes | Jobs with delegate choices | Forms shown / jobs | Human replies / jobs |
|---|---:|---:|---:|---:|---:|---:|
| Whole window | 131 | 118 | 139 | 54 | 157 / 42 | 143 / 38 |
| Dec 17 through 06:17:02 | 33 | 21 | 36 | 29 | 63 / 20 | 55 / 17 |

The 139 selected jobs comprise 106 successful completions, five application errors, seven cancellations and 21 open jobs. Counted helper jobs include parallel build branches and queue receivers. A form count includes routine approvals and substantive reviews. A job may have started in one period and had a human exchange in another.

## Started or finished in the window

| Job | Cell | Started UTC | Finished UTC | Status | Recipe pin | Forms / replies |
|---|---|---|---|---|---|---:|
| [Match Adaptive3 Submit verification to the prepared Git base and head &#91;9f46f99ab36f4437a856a208dff925](https://jobs.colony2.com/c2/jobs/WNCJG6RBGRgkRnhMXptQ5jvSjqX) | recipes | 2026-12-17 04:16:22 | — | ready | 37f606f | 1 / 0 |
| [Parallel branch: macos-arm64](https://jobs.colony2.com/c2/jobs/JhjPYsrpnS6IOoIsH5lAcaMlAHS) | cortex | 2026-12-17 03:58:09 | 2026-12-17 04:52:05 | success | — | 0 / 0 |
| [Parallel branch: ubuntu-arm64](https://jobs.colony2.com/c2/jobs/NR4OLzR0tMfhQC8lzexdkwssKLa) | cortex | 2026-12-17 03:58:09 | 2026-12-17 05:08:00 | success | — | 0 / 0 |
| [Parallel branch: ubuntu-amd64](https://jobs.colony2.com/c2/jobs/A8wWUd0b2QvHkIavNofTyLfL3Uw) | cortex | 2026-12-17 03:58:09 | 2026-12-17 05:14:29 | success | — | 0 / 0 |
| [Parallel branch: macos-arm64](https://jobs.colony2.com/c2/jobs/RPVgobAhGEMxXxop82bFEVIJMML) | cortex | 2026-12-17 03:43:35 | 2026-12-17 04:37:27 | success | — | 0 / 0 |
| [Parallel branch: ubuntu-arm64](https://jobs.colony2.com/c2/jobs/KGZOZjyis2BhuN52BxOcNMWQgH3) | cortex | 2026-12-17 03:43:35 | 2026-12-17 04:51:32 | success | — | 0 / 0 |
| [Parallel branch: ubuntu-amd64](https://jobs.colony2.com/c2/jobs/49jFaYmfNUgoC2fQxUYaMpRUQV0) | cortex | 2026-12-17 03:43:35 | 2026-12-17 04:58:13 | success | — | 0 / 0 |
| [Durable child wait history and result receipts for Cortex &#91;8a518d0ee8e149799d20dec0e0b27398&#93;](https://jobs.colony2.com/c2/jobs/LU8Tr4A5w0CshiRvLs6r62FlQMb) | c2j | 2026-12-17 03:18:10 | 2026-12-17 03:32:58 | cancelled | 37f606f | 1 / 0 |
| [For parent job `6KkmBg7vJkq9jM8Ol8VMiIGoPAo`, return a tested patch for the isolated historical-sett &#91](https://jobs.colony2.com/c2/jobs/Woa4YncehRUScMVPmvV59rMA4gz) | pgjobdb | 2026-12-17 03:13:17 | 2026-12-17 03:24:23 | success | 37f606f | 0 / 0 |
| [update the review to use the question ui if there are questions posed](https://jobs.colony2.com/c2/jobs/C23NaFABwwc1gjOndbgNdEvsHxCyW) | cortex | 2026-12-17 03:12:05 | — | active | 37f606f | 3 / 3 |
| [Persist cancellation notes and attachments on SQLite jobs &#91;0794dfc9c3fe42d79c7d04969ccfd6b7&#93;](https://jobs.colony2.com/c2/jobs/NlS4lzM8az4gh0fstA303sfeCxe) | jobdb | 2026-12-17 03:06:43 | 2026-12-17 03:35:48 | cancelled | 37f606f | 2 / 1 |
| [Hold verified assemblies for approved exact-SHA promotion &#91;efe17b127ed74fb8badc7d99dcc9b5e3&#93;](https://jobs.colony2.com/c2/jobs/Pfnocc20jLHdwMPFzoS9TzTov6O) | recipes | 2026-12-17 02:53:34 | — | ready | 37f606f | 1 / 0 |
| [Deliver SQLite cell secrets and verified administration &#91;7f768f5222144d77a08cc3ad37ad6816&#93;](https://jobs.colony2.com/c2/jobs/0dAFRRLpE2Xbx0NRrdIgXavTEWl) | jobdb | 2026-12-17 02:37:45 | — | active | 37f606f | 1 / 1 |
| [new "comment" capability](https://jobs.colony2.com/c2/jobs/C23NaAssy1B3nWOzjUNToga4vTflR) | jobdb | 2026-12-17 02:36:54 | — | ready | 37f606f | 5 / 4 |
| [update threads ui to show child jobs](https://jobs.colony2.com/c2/jobs/C23Na9DyZziupU96iRwTWiQBb2tFy) | root | 2026-12-17 02:23:15 | — | ready | 37f606f | 4 / 3 |
| [archive dialog look](https://jobs.colony2.com/c2/jobs/C23Na94uQWUp9jDHpeZFd8fBOjVVj) | cortex | 2026-12-17 02:22:02 | — | active | 37f606f | 6 / 6 |
| [Deliver the first Tailscale exit VM and its reserved IPv4 in `colony2-platform`, `us-west1-a`, throu &#91](https://jobs.colony2.com/c2/jobs/1FTcI78DoJTylGWbZyOT3coodXd) | infra | 2026-12-17 02:15:28 | — | pending_jobs | 37f606f | 0 / 0 |
| [Parallel branch: macos-arm64](https://jobs.colony2.com/c2/jobs/OpD2AYIgj7GtHqntWk6eSoj5sbi) | cortex | 2026-12-17 02:12:13 | 2026-12-17 03:06:33 | success | — | 0 / 0 |
| [Parallel branch: ubuntu-arm64](https://jobs.colony2.com/c2/jobs/EnTVR1D8hPPYohzbC58HuFseWec) | cortex | 2026-12-17 02:12:12 | 2026-12-17 03:21:03 | success | — | 0 / 0 |
| [Parallel branch: ubuntu-amd64](https://jobs.colony2.com/c2/jobs/5AoY6pU1JciX8uQvmQSUtxLe3Oa) | cortex | 2026-12-17 02:12:12 | 2026-12-17 03:29:34 | success | — | 0 / 0 |
| [Test requested tools: nix:github:NixOS/nixpkgs/39ad350a0602fa0a58a544344e3e9187526ea45c#go_1_26](https://jobs.colony2.com/c2/jobs/BjjBPU4Hq1insG2LsZBaASmICye) | pulse-gce | 2026-12-17 02:11:02 | 2026-12-17 02:11:05 | success | 37f606f | 0 / 0 |
| [Implement and verify the shared advisory packages block &#91;21a83218f565417fbaa7f5fc8e478e0c&#93;](https://jobs.colony2.com/c2/jobs/6KmIJFikAluHRIuBXp6gaFn3RW8) | c2j-packages | 2026-12-17 02:10:26 | 2026-12-17 02:44:30 | appError | 37f606f | 0 / 0 |
| [cells are showing "configuration access forbidden"](https://jobs.colony2.com/c2/jobs/C23Na73PBcnE7ySoUB63BYQJ8uoLf) | cortex | 2026-12-17 02:05:24 | — | ready | 37f606f | 9 / 8 |
| [cell level secrets](https://jobs.colony2.com/c2/jobs/C23Na6uJ53LkBcr5exOmtqTtp1yiE) | root | 2026-12-17 02:04:11 | — | pending_jobs | 37f606f | 3 / 3 |
| [how do i modify per cell config in the ui?](https://jobs.colony2.com/c2/jobs/C23Na6VVWWMMlqqTiG06736TkVuMv) | cortex | 2026-12-17 02:00:54 | — | ready | 37f606f | 4 / 3 |
| [Recover the exact Adaptive3 verification-receipt repair](https://jobs.colony2.com/c2/jobs/3Na63zA1QW4VOGx11Npd63w8d7w) | recipes | 2026-12-17 01:57:21 | — | ready | — | 4 / 3 |
| [Shared packages block: conditional handoff and legacy compatibility &#91;95dfa31920574beba5bbeaeb65444c3e](https://jobs.colony2.com/c2/jobs/DGbLBirnbV2ZddzWPLra8CAUDls) | c2j-packages | 2026-12-17 01:56:00 | 2026-12-17 01:57:07 | success | 37f606f | 0 / 0 |
| [Land and deliver the saved Adaptive3 verification-receipt repair on Recipes main using the exact fix &#91](https://jobs.colony2.com/c2/jobs/7nnvoL2XkEw42l8f6zbd93VEUZ2) | recipes | 2026-12-17 01:54:14 | — | pending_jobs | 37f606f | 0 / 0 |
| [Read the recorded Verify result before queue submission &#91;5dc4ffe18b3d4b5fbefdd2dc412e12ea&#93;](https://jobs.colony2.com/c2/jobs/VotZWQhjaJvKcoUi7BanWNyvuCp) | c2j | 2026-12-17 01:53:37 | 2026-12-17 02:18:03 | cancelled | 37f606f | 1 / 0 |
| [Index pgjobdb scheduler readiness and prove concurrency before removing the tenant lock &#91;49545d3c68b7](https://jobs.colony2.com/c2/jobs/6KkmBg7vJkq9jM8Ol8VMiIGoPAo) | pgjobdb | 2026-12-17 00:44:54 | — | ready | 37f606f | 9 / 8 |
| [Unblock parent job `C23NZQCMyajS9ohnuAUlPMS8yC2Eq`, which cannot submit its approved Go release reci &#91](https://jobs.colony2.com/c2/jobs/NLohefEmD02ezCYgp6XMLopmeOq) | recipes | 2026-12-17 00:26:13 | — | pending_jobs | 37f606f | 1 / 1 |
| [Merge queue: jobdb/refs/heads/main (2026-12-17 00:24:28 UTC)](https://jobs.colony2.com/c2/jobs/C2GMSUxYpY9fPGUbOnF5nf9iHd283) | jobdb | 2026-12-17 00:24:29 | 2026-12-17 00:24:51 | success | 37f606f | 0 / 0 |
| [Merge queue: pgjobdb/refs/heads/main (2026-12-17 00:21:37 UTC)](https://jobs.colony2.com/c2/jobs/C2ZnhdNuZhYe4YtXPuv3g2W8ZyS5M) | pgjobdb | 2026-12-17 00:21:38 | 2026-12-17 00:21:57 | success | 59620ca | 0 / 0 |
| [Merge queue: cortex/refs/heads/main (2026-12-16 22:46:37 UTC)](https://jobs.colony2.com/c2/jobs/C26Q3Eog7gZ0FAm2NYXFDq6t4OTMo) | cortex | 2026-12-16 22:46:42 | 2026-12-16 22:47:26 | success | 37f606f | 0 / 0 |
| [Complete the live Google Cloud inventory needed to deploy or reconcile the first Tailscale exit VM. &#91;](https://jobs.colony2.com/c2/jobs/J8Xj4ox7vU0pFoLm36kPaS4Zhud) | infra | 2026-12-16 22:32:27 | 2026-12-16 22:36:04 | success | 37f606f | 0 / 0 |
| [better jobdb cli tools](https://jobs.colony2.com/c2/jobs/C23NZdq4sl86fgEm6sDIgkuMqTmPd) | jobdb | 2026-12-16 22:05:10 | 2026-12-17 00:25:35 | success | 37f606f | 2 / 2 |
| [Test requested tools: nix:github:NixOS/nixpkgs/08d39dc2fb14f5302243bf39346f2bde225c3b23#google-cloud-sdk](https://jobs.colony2.com/c2/jobs/1XKdJ0jmjGKUfhyw4BeCzbSPxYu) | infra | 2026-12-16 21:50:53 | 2026-12-16 21:51:13 | success | 37f606f | 0 / 0 |
| [Parallel branch: macos-arm64](https://jobs.colony2.com/c2/jobs/TOgyofmIB9ZP3peCPTOJnmy7QwE) | cortex | 2026-12-16 21:22:43 | 2026-12-16 22:17:21 | success | — | 0 / 0 |
| [Parallel branch: ubuntu-arm64](https://jobs.colony2.com/c2/jobs/Pvzzs0cC49Knc0NahxCCFkPIaJ0) | cortex | 2026-12-16 21:22:43 | 2026-12-16 22:35:13 | success | — | 0 / 0 |
| [Parallel branch: ubuntu-amd64](https://jobs.colony2.com/c2/jobs/TO9oH77AF1xZFhULRhgKapXsrdM) | cortex | 2026-12-16 21:22:42 | 2026-12-16 22:31:15 | success | — | 0 / 0 |
| [Allow Adaptive3 to finish after a replacement build lands](https://jobs.colony2.com/c2/jobs/3NZXq7uavTMYVYnqZ5SSV4CAyEg) | recipes | 2026-12-16 21:15:50 | — | ready | 37f606f | 4 / 3 |
| [setup complete?](https://jobs.colony2.com/c2/jobs/C23NZXVYxCu4yOBx0tfnh56BmJmdM) | infra | 2026-12-16 21:13:07 | — | pending_jobs | 37f606f | 7 / 7 |
| [cloud mode should be the only mode](https://jobs.colony2.com/c2/jobs/C23NZRXan05tWlLCUR2rbpub8mDAr) | pulse-gce | 2026-12-16 20:24:03 | — | pending_jobs | 37f606f | 11 / 11 |
| [where in the ui can i change labels on a job?](https://jobs.colony2.com/c2/jobs/C23NZQPPpIDfPnHK8u87T3GxEJEqF) | cortex | 2026-12-16 20:14:44 | 2026-12-16 22:48:23 | success | 37f606f | 4 / 4 |
| [Approve implementation of full provider API and SDK adoption &#91;e8b25a4d411f42b9b94ec628ea815161&#93;](https://jobs.colony2.com/c2/jobs/Qga2conIySfgZ7ug5Z1kqt9M5Dt) | pulse-provider-api | 2026-12-16 20:14:28 | 2026-12-16 21:30:06 | cancelled | 37f606f | 3 / 2 |
| [complete go release recipe](https://jobs.colony2.com/c2/jobs/C23NZQCMyajS9ohnuAUlPMS8yC2Eq) | recipes | 2026-12-16 20:13:00 | — | pending_jobs | 37f606f | 3 / 3 |
| [Merge queue: recipes/refs/heads/main (2026-12-16 18:03:57 UTC)](https://jobs.colony2.com/c2/jobs/C2NRwgJ1fpEW1AeUaiHPVIOy3WzxQ) | recipes | 2026-12-16 18:03:58 | 2026-12-16 18:04:20 | success | afcf41c | 0 / 0 |
| [Bind native Plan approval to the assessed Preparation packet &#91;7a4c5d2aca774e75b50ee3112b32cf0a&#93;](https://jobs.colony2.com/c2/jobs/UrFm6bpJDqOvHtBlXkIIVTGGn6d) | recipes | 2026-12-16 16:07:40 | 2026-12-16 18:04:59 | success | afcf41c | 1 / 1 |
| [Merge queue: recipes/refs/heads/main (2026-12-16 15:06:58 UTC)](https://jobs.colony2.com/c2/jobs/C2NRwgJ1fpEW1AeUaiHPVIOy3WzxP) | recipes | 2026-12-16 15:06:59 | 2026-12-16 15:07:20 | success | 59620ca | 0 / 0 |
| [Merge queue: cortex/refs/heads/main (2026-12-16 15:05:18 UTC)](https://jobs.colony2.com/c2/jobs/C26Q3Eog7gZ0FAm2NYXFDq6t4OTMn) | cortex | 2026-12-16 15:05:22 | 2026-12-16 15:06:10 | success | 4ae6bf7 | 0 / 0 |
| [Measure and land same-instance pgjobdb wakeups on format 18 &#91;2f5ce2bc9ae347b7b9c0d906372b428e&#93;](https://jobs.colony2.com/c2/jobs/USFBEydwIxOrDBNDkoroYpuUI3Y) | pgjobdb | 2026-12-16 09:20:34 | 2026-12-17 00:22:38 | success | 59620ca | 2 / 2 |
| [Merge queue: pgjobdb/refs/heads/main (2026-12-16 08:59:07 UTC)](https://jobs.colony2.com/c2/jobs/C2ZnhdNuZhYe4YtXPuv3g2W8ZyS5L) | pgjobdb | 2026-12-16 08:59:08 | 2026-12-16 08:59:34 | success | 4ae6bf7 | 0 / 0 |
| [Land smaller Adaptive3 queue routing fix (source 5f85cb9)](https://jobs.colony2.com/c2/jobs/3NY4OVv4XKyIWoqu18YYsqP877y) | recipes | 2026-12-16 08:43:54 | 2026-12-16 15:07:56 | success | 59620ca | 1 / 1 |
| [Merge queue: pulse-gce/refs/heads/main (2026-12-16 07:49:51 UTC)](https://jobs.colony2.com/c2/jobs/C2Q3SHW5ehzm39omlJsSM4DnKrC0Q) | pulse-gce | 2026-12-16 07:49:52 | 2026-12-16 07:50:21 | success | 4ae6bf7 | 0 / 0 |
| [Merge queue: c2j-packages/refs/heads/main (2026-12-16 07:38:05 UTC)](https://jobs.colony2.com/c2/jobs/C26S7MBhqzDoHbLcTBoTAEZyydPSD) | c2j-packages | 2026-12-16 07:38:06 | 2026-12-16 07:38:24 | success | 59620ca | 0 / 0 |
| [Parallel branch: macos-arm64](https://jobs.colony2.com/c2/jobs/LFZHpwSLlll52Rbh2FoJjY5pBNv) | cortex | 2026-12-16 07:01:08 | 2026-12-16 07:56:29 | success | — | 0 / 0 |
| [Parallel branch: ubuntu-arm64](https://jobs.colony2.com/c2/jobs/1yWsO7Eq3qgFDxuSKVsZ24VTZfI) | cortex | 2026-12-16 07:01:08 | 2026-12-16 08:09:54 | success | — | 0 / 0 |
| [Parallel branch: ubuntu-amd64](https://jobs.colony2.com/c2/jobs/6dHpXI5EOCX79t2cUQPTOFguGWL) | cortex | 2026-12-16 07:01:08 | 2026-12-16 08:06:00 | success | — | 0 / 0 |
| [Merge queue: root/refs/heads/main (2026-12-16 06:58:29 UTC)](https://jobs.colony2.com/c2/jobs/C2Qw1IqbZPXhoFRuyyVjSkTT6Y0nq) | root | 2026-12-16 06:58:30 | 2026-12-16 06:58:50 | success | f494865 | 0 / 0 |
| [Recover and verify the shared c2j-packages Go module &#91;aded89b2e72e4ce682f59c1a112e7ff5&#93;](https://jobs.colony2.com/c2/jobs/5V5dMXmwdf5OQG8417iw1Win7cj) | c2j-packages | 2026-12-16 06:52:32 | 2026-12-16 07:41:17 | success | 59620ca | 1 / 1 |
| [Merge queue: recipes/refs/heads/main (2026-12-16 04:33:16 UTC)](https://jobs.colony2.com/c2/jobs/C2NRwgJ1fpEW1AeUaiHPVIOy3WzxO) | recipes | 2026-12-16 04:33:18 | 2026-12-16 04:33:41 | success | f2cf40e | 0 / 0 |
| [Merge queue: pgjobdb/refs/heads/main (2026-12-16 02:53:02 UTC)](https://jobs.colony2.com/c2/jobs/C2ZnhdNuZhYe4YtXPuv3g2W8ZyS5K) | pgjobdb | 2026-12-16 02:53:03 | 2026-12-16 02:53:23 | success | 4ae6bf7 | 0 / 0 |
| [Run one fresh c2j-packages delivery for Root and return native logs &#91;21e9deece3934fcebf45195a0286a4f7](https://jobs.colony2.com/c2/jobs/8VMdVLncRyr0yZbizMKhtY6477o) | c2j-packages | 2026-12-16 02:39:51 | 2026-12-16 02:44:09 | success | 4ae6bf7 | 0 / 0 |
| [Restore recorded Adaptive3 activity tags in Cortex Trace2 &#91;709cdd35ad5f4bd98ad9fa834c7f025f&#93;](https://jobs.colony2.com/c2/jobs/A7mkwonEC4ulnqXUcGCvKd9vgqg) | cortex | 2026-12-16 02:30:39 | 2026-12-16 15:07:11 | success | 4ae6bf7 | 3 / 3 |
| [Remove pre-goal-retirement paths from pgjobdb &#91;19fef3f2ff7d47fc8e5663b9dec1e6fd&#93;](https://jobs.colony2.com/c2/jobs/82FyLkO80goM066TfpXwZ344383) | pgjobdb | 2026-12-16 02:21:33 | 2026-12-16 09:00:25 | success | 4ae6bf7 | 3 / 3 |
| [Build c2ops packages for aarch64-linux](https://jobs.colony2.com/c2/jobs/1K7oraVy9qMbd373gAMwrsGGdGD) | c2ops | 2026-12-16 02:19:27 | 2026-12-16 02:20:27 | success | 169f8c6 | 0 / 0 |
| [Build c2ops packages for x86_64-linux](https://jobs.colony2.com/c2/jobs/TBzWxznHbj2LrCmTyVvvCNflhlI) | c2ops | 2026-12-16 02:19:27 | 2026-12-16 02:20:45 | success | 169f8c6 | 0 / 0 |
| [Build c2ops packages for aarch64-darwin](https://jobs.colony2.com/c2/jobs/OSKKhoFvVrIpCTjSZwvarWpiuFJ) | c2ops | 2026-12-16 02:19:26 | 2026-12-16 02:26:34 | success | 169f8c6 | 0 / 0 |
| [Merge queue: c2ops/refs/heads/main (2026-12-16 02:19:05 UTC)](https://jobs.colony2.com/c2/jobs/C26WuudmBkonskM7YAMfyPhfNMbhb) | c2ops | 2026-12-16 02:19:06 | 2026-12-16 02:27:02 | success | f494865 | 0 / 0 |
| [adaptive3 status outputs in cortex](https://jobs.colony2.com/c2/jobs/C23NXJA8y4h1EiIeszR5ngOVtVBy7) | root | 2026-12-16 02:15:32 | 2026-12-16 17:50:22 | success | 4ae6bf7 | 1 / 1 |
| [Merge queue: jobdb/refs/heads/main (2026-12-16 02:14:06 UTC)](https://jobs.colony2.com/c2/jobs/C2GMSUxYpY9fPGUbOnF5nf9iHd282) | jobdb | 2026-12-16 02:14:08 | 2026-12-16 02:14:37 | success | 44f2014 | 0 / 0 |
| [Merge queue: recipes/refs/heads/main (2026-12-16 01:10:38 UTC)](https://jobs.colony2.com/c2/jobs/C2NRwgJ1fpEW1AeUaiHPVIOy3WzxN) | recipes | 2026-12-16 01:10:39 | 2026-12-16 02:16:50 | appError | f2cf40e | 0 / 0 |
| [Accept stock format-17 receipts in pgjobdb’s guarded offline upgrade &#91;1933836820d144e283d9481a6d3c848](https://jobs.colony2.com/c2/jobs/3NXAoXUYa2yfQmq7vaF3tJ5fJ3T) | pgjobdb | 2026-12-16 01:06:53 | 2026-12-16 02:54:31 | success | 4ae6bf7 | 1 / 1 |
| [Parallel branch: arm](https://jobs.colony2.com/c2/jobs/Ycek1YK6znsYcTfuQQY6w7KLw7X) | c2ops | 2026-12-16 00:58:11 | 2026-12-16 01:35:00 | success | — | 0 / 0 |
| [Parallel branch: arm_packages](https://jobs.colony2.com/c2/jobs/6CSn65AbF3Fped54EwrE1kza3E6) | c2ops | 2026-12-16 00:58:11 | 2026-12-16 00:59:42 | success | — | 0 / 0 |
| [Parallel branch: amd](https://jobs.colony2.com/c2/jobs/FK140Is1XIW8VMGzlKW650HvisW) | c2ops | 2026-12-16 00:58:11 | 2026-12-16 01:38:21 | success | — | 0 / 0 |
| [Parallel branch: mac](https://jobs.colony2.com/c2/jobs/LC0ibqW6QGoGffpa5xGVEfqVfK1) | c2ops | 2026-12-16 00:58:11 | 2026-12-16 01:43:00 | success | — | 0 / 0 |
| [Parallel branch: mac_packages](https://jobs.colony2.com/c2/jobs/2bIvDv3HHpVFHXGvT4PeMPrQJYQ) | c2ops | 2026-12-16 00:58:11 | 2026-12-16 01:05:24 | success | — | 0 / 0 |
| [instruction clarification](https://jobs.colony2.com/c2/jobs/C23NX55FE6hE3Z4XcRBctHoCwKwTs) | pulse-gce | 2026-12-16 00:19:46 | 2026-12-16 07:52:10 | success | 4ae6bf7 | 9 / 9 |
| [make commands same as other providers](https://jobs.colony2.com/c2/jobs/C23NX50H26RgUn9RVm4IWPYG31IqG) | pulse-gce | 2026-12-16 00:19:06 | 2026-12-17 00:22:05 | cancelled | 4ae6bf7 | 3 / 2 |
| [Parallel branch: target_scenarios](https://jobs.colony2.com/c2/jobs/QdMqoNKEbrlR7zll2LFITpWaXw6) | c2j | 2026-12-16 00:16:09 | 2026-12-16 00:36:26 | success | — | 0 / 0 |
| [Parallel branch: target_runtime](https://jobs.colony2.com/c2/jobs/GLND8IbLyZbD1oTEJqSpUxr115f) | c2j | 2026-12-16 00:16:09 | 2026-12-16 00:35:32 | success | — | 0 / 0 |
| [Parallel branch: targeted](https://jobs.colony2.com/c2/jobs/Tf4DKvyOAxKSDqLEJOXHwHspg9Y) | c2j | 2026-12-16 00:15:51 | 2026-12-16 00:36:30 | success | — | 0 / 0 |
| [Parallel branch: macos_arm64_packages](https://jobs.colony2.com/c2/jobs/7kPUZwJ2okWVMuHM41L269LXmJS) | c2j | 2026-12-16 00:15:51 | 2026-12-16 00:38:31 | success | — | 0 / 0 |
| [Parallel branch: macos_arm64_complement](https://jobs.colony2.com/c2/jobs/OjhdXU2E2YR9OmlY34lAYMUTwLb) | c2j | 2026-12-16 00:15:51 | 2026-12-16 00:43:35 | success | — | 0 / 0 |
| [Parallel branch: macos_arm64_heavy](https://jobs.colony2.com/c2/jobs/0OQoHEGt2rj5tiXdgdd9gpngWWR) | c2j | 2026-12-16 00:15:51 | 2026-12-16 00:20:58 | success | — | 0 / 0 |
| [Parallel branch: ubuntu_amd64_packages](https://jobs.colony2.com/c2/jobs/2pZhbxe688niBZBlcobBJjk6vc4) | c2j | 2026-12-16 00:15:51 | 2026-12-16 00:32:22 | success | — | 0 / 0 |
| [Parallel branch: ubuntu_amd64_compiler](https://jobs.colony2.com/c2/jobs/Zq2FYP2T5D1Pi2Vvqck6Pftnu2S) | c2j | 2026-12-16 00:15:51 | 2026-12-16 00:35:33 | success | — | 0 / 0 |
| [Parallel branch: ubuntu_arm64](https://jobs.colony2.com/c2/jobs/F7rOzvUXbwI0k1xq97K5uHIo963) | c2j | 2026-12-16 00:15:51 | 2026-12-16 00:41:42 | success | — | 0 / 0 |
| [Route scoped c2j restarts without losing the checkpoint &#91;97a185d40f3e463e973b6de237f45e03&#93;](https://jobs.colony2.com/c2/jobs/NBQxRHVKa8wNbYrWmINwhyEU8Bd) | c2j | 2026-12-16 00:08:34 | 2026-12-16 05:24:52 | success | 8ac0b66 | 10 / 10 |
| [Prepare a c2j-only fix for the rollout blockers found in the Stage 2 rehearsal. Use the recovered, v &#91](https://jobs.colony2.com/c2/jobs/BYotdwJLMA7b6WtLPSlaWUQTcPC) | c2j | 2026-12-16 00:00:50 | 2026-12-16 00:46:47 | success | 44f2014 | 0 / 0 |
| [Merge queue: recipes/refs/heads/main (2026-12-16 00:00:47 UTC)](https://jobs.colony2.com/c2/jobs/C2NRwgJ1fpEW1AeUaiHPVIOy3WzxM) | recipes | 2026-12-16 00:00:48 | 2026-12-16 00:01:11 | success | 44f2014 | 0 / 0 |
| [Parallel branch: arm](https://jobs.colony2.com/c2/jobs/4nFVrC62dQHehLvOC2lccr4kI47) | c2ops | 2026-12-15 23:56:20 | 2026-12-16 00:33:31 | success | — | 0 / 0 |
| [Parallel branch: arm_packages](https://jobs.colony2.com/c2/jobs/QvJGFjCay7dDTBtVuds00KZG75a) | c2ops | 2026-12-15 23:56:20 | 2026-12-15 23:58:42 | success | — | 0 / 0 |
| [Parallel branch: amd](https://jobs.colony2.com/c2/jobs/Z9NGL3sVktwbHWW33evYGKPd1jB) | c2ops | 2026-12-15 23:56:20 | 2026-12-15 23:59:05 | appError | — | 0 / 0 |
| [Parallel branch: mac](https://jobs.colony2.com/c2/jobs/MwV9dG4jmHIfI6ko7jZmIcjFh2T) | c2ops | 2026-12-15 23:56:20 | 2026-12-16 00:43:45 | success | — | 0 / 0 |
| [Parallel branch: mac_packages](https://jobs.colony2.com/c2/jobs/4Ma6fC5kMOhsRQrJXCEZ0PPi3QU) | c2ops | 2026-12-15 23:56:20 | 2026-12-16 00:03:48 | success | — | 0 / 0 |
| [Close the Stage 2 verification and rollout evidence gaps without changing or landing the candidate. &#91;](https://jobs.colony2.com/c2/jobs/Qmlly9hawSa91DAUF7Tyu0vNIz5) | c2j | 2026-12-15 23:44:16 | 2026-12-15 23:57:09 | success | 44f2014 | 0 / 0 |
| [Parallel branch: target_scenarios](https://jobs.colony2.com/c2/jobs/1e5Xic0PvlD5O8bGPORklX7RYZr) | c2j | 2026-12-15 23:02:29 | 2026-12-15 23:22:31 | success | — | 0 / 0 |
| [Parallel branch: target_runtime](https://jobs.colony2.com/c2/jobs/NcJZw3mPeiaxLlupTQii7u967pp) | c2j | 2026-12-15 23:02:29 | 2026-12-15 23:21:29 | success | — | 0 / 0 |
| [Parallel branch: targeted](https://jobs.colony2.com/c2/jobs/RFcpuVPAUgsjXQGGvxAWBuLYmJC) | c2j | 2026-12-15 23:02:16 | 2026-12-15 23:22:39 | success | — | 0 / 0 |
| [Parallel branch: macos_arm64_packages](https://jobs.colony2.com/c2/jobs/WaRFn71kVGqX5sO06UmhegxyRI7) | c2j | 2026-12-15 23:02:16 | 2026-12-15 23:24:58 | success | — | 0 / 0 |
| [Parallel branch: macos_arm64_complement](https://jobs.colony2.com/c2/jobs/NBBGuAlUueFUtlyAMbmSQNsyzeV) | c2j | 2026-12-15 23:02:16 | 2026-12-15 23:33:22 | success | — | 0 / 0 |
| [Parallel branch: macos_arm64_heavy](https://jobs.colony2.com/c2/jobs/XzesNerVtZd1dKdoqb62nKPCXRn) | c2j | 2026-12-15 23:02:16 | 2026-12-15 23:06:53 | success | — | 0 / 0 |
| [Parallel branch: ubuntu_amd64_packages](https://jobs.colony2.com/c2/jobs/PpY78thUvZz7SiL2ZpLkSTVE82O) | c2j | 2026-12-15 23:02:16 | 2026-12-15 23:16:46 | success | — | 0 / 0 |
| [Parallel branch: ubuntu_amd64_compiler](https://jobs.colony2.com/c2/jobs/LW1xsfvbOuutgQLwUHoXGrKm4A6) | c2j | 2026-12-15 23:02:16 | 2026-12-15 23:18:39 | success | — | 0 / 0 |
| [Parallel branch: ubuntu_arm64](https://jobs.colony2.com/c2/jobs/U4sC4RORdW0A7eyNGhSc6W1v6AF) | c2j | 2026-12-15 23:02:16 | 2026-12-15 23:27:31 | success | — | 0 / 0 |
| [Parallel branch: target_scenarios](https://jobs.colony2.com/c2/jobs/8tHBHFJUUc2qT02xYQ5Bg4RSoJ6) | c2j | 2026-12-15 22:29:26 | 2026-12-15 22:49:29 | success | — | 0 / 0 |
| [Parallel branch: target_runtime](https://jobs.colony2.com/c2/jobs/4rt3JVkruGVgcuhjfIUCMtj3lw6) | c2j | 2026-12-15 22:29:26 | 2026-12-15 22:48:31 | success | — | 0 / 0 |
| [Parallel branch: targeted](https://jobs.colony2.com/c2/jobs/EcCQHzZnC1XWS8yThdoNSBB2XwB) | c2j | 2026-12-15 22:29:14 | 2026-12-15 22:49:33 | success | — | 0 / 0 |
| [Parallel branch: macos_arm64_packages](https://jobs.colony2.com/c2/jobs/Tj9kyDrHBbZJTEvjD7OI0YW3wpc) | c2j | 2026-12-15 22:29:14 | 2026-12-15 22:51:37 | success | — | 0 / 0 |
| [Parallel branch: macos_arm64_complement](https://jobs.colony2.com/c2/jobs/8fOM28k5BYL5niU5MtGfGTD5mhw) | c2j | 2026-12-15 22:29:14 | 2026-12-15 23:00:32 | success | — | 0 / 0 |
| [Parallel branch: macos_arm64_heavy](https://jobs.colony2.com/c2/jobs/9DDdgTkJjq31LxLlOs4onsbfg3f) | c2j | 2026-12-15 22:29:14 | 2026-12-15 22:34:02 | success | — | 0 / 0 |
| [Parallel branch: ubuntu_amd64_packages](https://jobs.colony2.com/c2/jobs/GiXsn9OFYdyAWVZlaHCsuG3gziu) | c2j | 2026-12-15 22:29:14 | 2026-12-15 22:43:51 | success | — | 0 / 0 |
| [Parallel branch: ubuntu_amd64_compiler](https://jobs.colony2.com/c2/jobs/HL3yJkDauirtRxzxKrOggsrberX) | c2j | 2026-12-15 22:29:14 | 2026-12-15 22:45:50 | success | — | 0 / 0 |
| [Parallel branch: ubuntu_arm64](https://jobs.colony2.com/c2/jobs/1P2uWwK45Wu3ZlohGKJAQKuQOFi) | c2j | 2026-12-15 22:29:14 | 2026-12-15 22:54:38 | success | — | 0 / 0 |
| [JobDB bounded ready-work polling and provider conformance &#91;f98474818c3a48588f3fbfb928c8c150&#93;](https://jobs.colony2.com/c2/jobs/IlK7X6uf6JgOKKiNrwqNjNJfIf9) | jobdb | 2026-12-15 22:27:48 | 2026-12-16 02:15:45 | success | 44f2014 | 1 / 1 |
| [Recover and publish c2j-packages without host cgo &#91;a1bf095d719546fb9dcf62e221a7daf9&#93;](https://jobs.colony2.com/c2/jobs/B4yv8tHoRiTIA1ybgjkl6s54WEk) | c2j-packages | 2026-12-15 22:18:07 | 2026-12-15 22:54:21 | appError | 44f2014 | 0 / 0 |
| [jobdb perf improvements](https://jobs.colony2.com/c2/jobs/C23NWq23DXLZPRjc15KZINTap86xS) | root | 2026-12-15 22:16:00 | — | pending_jobs | 44f2014 | 0 / 0 |
| [complete config editing](https://jobs.colony2.com/c2/jobs/C23NWpgBBKHBnSIqEfDTheI6vDIKl) | cortex | 2026-12-15 22:13:06 | 2026-12-15 22:21:36 | success | 44f2014 | 0 / 0 |
| [best effort package request, take 2](https://jobs.colony2.com/c2/jobs/C23NWgG5CIy9H4N5CPCEgF7iMTysR) | root | 2026-12-15 20:55:38 | — | ready | 44f2014 | 10 / 9 |
| [Parallel branch: target_scenarios](https://jobs.colony2.com/c2/jobs/3wkE5xxbZpRgyTEQcNDOAGIhItJ) | c2j | 2026-12-15 20:50:15 | 2026-12-15 21:54:18 | success | — | 0 / 0 |
| [Parallel branch: target_runtime](https://jobs.colony2.com/c2/jobs/LzA9oLXAgoY9bmAlEGOl4eZ0K0z) | c2j | 2026-12-15 20:50:15 | 2026-12-15 22:05:21 | success | — | 0 / 0 |
| [Parallel branch: targeted](https://jobs.colony2.com/c2/jobs/YOIJ1CebQTjbVOleZBzCdAmn6MJ) | c2j | 2026-12-15 20:49:52 | 2026-12-15 22:05:28 | success | — | 0 / 0 |
| [Parallel branch: macos_arm64_packages](https://jobs.colony2.com/c2/jobs/I2byxX0Rz09Vzam7CmShJwVLHKd) | c2j | 2026-12-15 20:49:52 | 2026-12-15 22:08:23 | success | — | 0 / 0 |
| [Parallel branch: macos_arm64_complement](https://jobs.colony2.com/c2/jobs/G6VSzYIA50o5mS6ABTGPSbtQ0No) | c2j | 2026-12-15 20:49:52 | 2026-12-15 22:17:59 | success | — | 0 / 0 |
| [Parallel branch: macos_arm64_heavy](https://jobs.colony2.com/c2/jobs/3hqvGgTrLVYSkUMNIneMxxSOw6E) | c2j | 2026-12-15 20:49:52 | 2026-12-15 20:56:02 | success | — | 0 / 0 |
| [Parallel branch: ubuntu_amd64_packages](https://jobs.colony2.com/c2/jobs/RYrtUOBojKXkjw9XNNMuQpbGTTx) | c2j | 2026-12-15 20:49:52 | 2026-12-15 22:00:32 | success | — | 0 / 0 |
| [Parallel branch: ubuntu_amd64_compiler](https://jobs.colony2.com/c2/jobs/GESLGtNVrhDGYGoV47lXYMnybaJ) | c2j | 2026-12-15 20:49:52 | 2026-12-15 22:02:24 | success | — | 0 / 0 |
| [Parallel branch: ubuntu_arm64](https://jobs.colony2.com/c2/jobs/U2gIkiO2UP7x2BUbRIdPRMpH6Oy) | c2j | 2026-12-15 20:49:52 | 2026-12-15 22:11:45 | success | — | 0 / 0 |
| [Build c2j-owned Stage 2 hook-policy integration tests. &#91;local-2&#93;](https://jobs.colony2.com/c2/jobs/85ZQXmbzaZ0uKFVv4SZyUK4qsPS) | c2j | 2026-12-15 20:26:38 | 2026-12-15 23:35:28 | success | 44f2014 | 0 / 0 |
| [Document independent c2j restarts in the operator playbook &#91;9785f9a813924e5d9fa56f72d5f116d4&#93;](https://jobs.colony2.com/c2/jobs/3NWazb9qmIIDJO1jKtKo8GYDOnS) | recipes | 2026-12-15 20:12:20 | 2026-12-16 00:01:52 | success | 44f2014 | 1 / 1 |
| [Probe Docker and signed Codex on one Ubuntu 26.04 AMD64 allocation](https://jobs.colony2.com/c2/jobs/3NPx1TAUpQKhIC8KhxEzuuQch7T) | root | 2026-12-13 11:44:48 | 2026-12-16 08:18:11 | cancelled | — | 0 / 0 |
| [Staged c2j delivery: owning-repository hooks and cell-ID policy &#91;57984abca2574671b74cac6e6ee3be0a&#93](https://jobs.colony2.com/c2/jobs/MCTd5AEi7FlDecTCUqEzZFHL28W) | c2j | 2026-12-02 10:33:49 | 2026-12-16 00:54:50 | success | 84d249b | 0 / 0 |
| [Repair Recipes verification baseline at c2j 4633d0e (Go release prerequisite)](https://jobs.colony2.com/c2/jobs/3Msxd6B286dK9ALDjAalsXwwlKu) | recipes | 2026-12-01 19:26:00 | 2026-12-16 04:34:25 | success | f2cf40e | 3 / 4 |
| [new go release recipe](https://jobs.colony2.com/c2/jobs/C23MoFTSxsCFuhXm7L48hHpcFGdiO) | recipes | 2026-11-30 03:23:40 | 2026-12-16 06:50:17 | appError | a50fe4b | 1 / 1 |
| [codex op stability and eagain](https://jobs.colony2.com/c2/jobs/3McLeFBVnmC8GJQNkRJi3LeFho9) | c2ops | 2026-11-25 22:16:42 | 2026-12-16 02:36:37 | success | f494865 | 5 / 5 |
| [Add Useful Metrics to Ops](https://jobs.colony2.com/c2/jobs/3MaNfJeOAPedewlJYpCTn1WLCmr) | c2ops | 2026-11-25 05:33:40 | 2026-12-16 00:44:25 | cancelled | f494865 | 0 / 0 |
| [Remove Goals](https://jobs.colony2.com/c2/jobs/3MaNDEVLudVOluo964MsstJ1UcK) | root | 2026-11-25 05:29:56 | 2026-12-16 07:07:06 | success | f494865 | 2 / 2 |

## Older open jobs checked for activity

| Job | Cell | Started UTC | Finished UTC | Status | Recipe pin | Forms / replies |
|---|---|---|---|---|---|---:|
| [alternative cloud-hv store](https://jobs.colony2.com/c2/jobs/C23MtafjJ7CS8QrFJgokyC8y9slLD) | pulse-cloudhypervisor | 2026-12-02 00:47:02 | — | ready | cda950e | 0 / 0 |
| [alternative prepare](https://jobs.colony2.com/c2/jobs/C23MtaUSVjZT1eiavFUJgjzTRcB6C) | pulse-docker | 2026-12-02 00:45:32 | — | ready | cda950e | 0 / 0 |
| [Guard authorized fresh Adaptive3 queue admission after a terminal receiver](https://jobs.colony2.com/c2/jobs/3M0cb5k2GT8pPeq9Ml1DxJTtmOP) | recipes | 2026-12-01 14:48:51 | — | pending_jobs | f2cf40e | 10 / 10 |
| [Verify c2ops b1f0ce157506 on aarch64-darwin](https://jobs.colony2.com/c2/jobs/verify-e4db142b2cee7667f89a61482ca1b8ac) | c2ops | 2026-12-01 03:11:57 | — | pending_jobs | — | 0 / 0 |
| [Verify c2ops b1f0ce157506 on aarch64-darwin (packages)](https://jobs.colony2.com/c2/jobs/verify-9457ec1b3a711564208e065e501a06c6) | c2ops | 2026-12-01 03:11:57 | — | crash_concern | — | 0 / 0 |
| [switch to parallel verify steps, fix hash mismatch bug](https://jobs.colony2.com/c2/jobs/C23MqKQswXcwnj8F62txiq0z998iO) | c2ops | 2026-11-30 21:04:04 | — | pending_jobs | a50fe4b | 0 / 0 |
| [improve cell's basic agent guidance](https://jobs.colony2.com/c2/jobs/C23MnWgwrzZRd10ZJkicmfPiDp06P) | jobdb | 2026-11-29 21:15:26 | — | ready | 36b96d7 | 0 / 0 |
| [Return cyclic job waits as catchable recipe errors](https://jobs.colony2.com/c2/jobs/3MnPVn3ummuKg5USQTDC6ZrugvE) | c2j | 2026-11-29 20:16:24 | — | pending_jobs | aeceeb1 | 0 / 0 |
| [Archive and unarchive Cortex cells with confirmation](https://jobs.colony2.com/c2/jobs/Tgx6KjxqYhmBzMkiDvy7OchoPHm) | cortex | 2026-11-27 18:19:26 | — | crash_concern | 00b5dde | 0 / 0 |
| [enhance and expose cell retirement](https://jobs.colony2.com/c2/jobs/3MfW3JjtVtpnWLkquggS0ai0QYa) | root | 2026-11-27 01:11:41 | — | pending_jobs | 00b5dde | 0 / 0 |
