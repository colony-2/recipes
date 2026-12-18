# Infra deployment family

The configured c2 JobDB returned a complete recorded submission family for `c2j job dag 1FTcI78DoJTylGWbZyOT3coodXd --json` at 08:33 UTC on December 18, 2026. The inspection CLI was `ac10292f46e4`. I inspected retained JobDB chapters for all 15 jobs, focusing on requests, replies, child results and the open renewal. Times below are UTC. Parent prefixes refer to the linked jobs. Revisions come from chapter 4. Inline verification jobs have no resolved root commit there.

| Job | Parent | Cell | Created | Recipe | State | Replies | What it established |
|---|---|---|---|---|---|---:|---|
| [C23NZXVYxCu4yOBx0tfnh56BmJmdM](https://jobs.colony2.com/c2/jobs/C23NZXVYxCu4yOBx0tfnh56BmJmdM) | — | infra | 12-16 21:13 | `37f606f` | PENDING_JOBS | 7 | Coordinator waits for the VM child. Passed on the exact-revision condition. |
| [1XKdJ0jmjGKUfhyw4BeCzbSPxYu](https://jobs.colony2.com/c2/jobs/1XKdJ0jmjGKUfhyw4BeCzbSPxYu) | C23NZX | infra | 12-16 21:50 | `37f606f` | success | 0 | Google Cloud CLI probe succeeded. This established tool availability. |
| [J8Xj4ox7vU0pFoLm36kPaS4Zhud](https://jobs.colony2.com/c2/jobs/J8Xj4ox7vU0pFoLm36kPaS4Zhud) | C23NZX | infra | 12-16 22:32 | `37f606f` | success | 0 | Returned an access blocker. Zero of six live checks confirmed. |
| [1FTcI78DoJTylGWbZyOT3coodXd](https://jobs.colony2.com/c2/jobs/1FTcI78DoJTylGWbZyOT3coodXd) | C23NZX | infra | 12-17 02:15 | `37f606f` | READY | 14 | Deployment. Renewal form at 1641. No deployment merge or publication. |
| [Pfnocc20jLHdwMPFzoS9TzTov6O](https://jobs.colony2.com/c2/jobs/Pfnocc20jLHdwMPFzoS9TzTov6O) | 1FTcI7 | recipes | 12-17 02:53 | `37f606f` | cancelled | 0 | Proposed exact-SHA promotion. Cancellation returned at deployment chapter 322. |
| [RXwUjguOOYk5NxZSkCe4rJKc6BO](https://jobs.colony2.com/c2/jobs/RXwUjguOOYk5NxZSkCe4rJKc6BO) | 1FTcI7 | infra | 12-17 20:02 | `86430dc` | success | 0 | Returned 403s from the worker identity. No publisher test. |
| [7rjZRDXsukTaxmxK0MqnClqTMze](https://jobs.colony2.com/c2/jobs/7rjZRDXsukTaxmxK0MqnClqTMze) | 1FTcI7 | infra | 12-17 21:53 | `86430dc` | success | 4 | Verify wiring withdrawn by agreement at 418. No merge. |
| [B91q01a1IOoOSAULUaThK8UWJWT](https://jobs.colony2.com/c2/jobs/B91q01a1IOoOSAULUaThK8UWJWT) | 7rjZRD | infra | 12-17 21:54 | `86430dc` | success | 0 | Retained the wiring candidate. |
| [0fYXgLwPUfc82F51Y7NyIDhvYvs](https://jobs.colony2.com/c2/jobs/0fYXgLwPUfc82F51Y7NyIDhvYvs) | 7rjZRD | infra | 12-17 22:01 | `86430dc` | success | 0 | Returned check-only assembly and verification evidence. |
| [3NcSrVd5VUsOJ2tOcnyhIZQWihs](https://jobs.colony2.com/c2/jobs/3NcSrVd5VUsOJ2tOcnyhIZQWihs) | 0fYXgL | infra | 12-17 22:04 | `86430dc` | success | 0 | Check-only assembly of retained wiring. |
| [L7BlU5wBIwRCD0lg3thPTPbeoSv](https://jobs.colony2.com/c2/jobs/L7BlU5wBIwRCD0lg3thPTPbeoSv) | 7rjZRD | infra | 12-17 22:23 | `86430dc` | success | 0 | Returned evidence for the registered wiring candidate. |
| [3NcVVUbVVc8zQPOHCMvq7Pf7cAe](https://jobs.colony2.com/c2/jobs/3NcVVUbVVc8zQPOHCMvq7Pf7cAe) | L7BlU5 | infra | 12-17 22:26 | `86430dc` | success | 0 | Check-only assembly of registered wiring. |
| [3NcVe4qOs42mg0pUtIqnrKVxv23](https://jobs.colony2.com/c2/jobs/3NcVe4qOs42mg0pUtIqnrKVxv23) | L7BlU5 | infra | 12-17 22:27 | `inline` | failed_app | 0 | Install resolved the extension in Infra and found no op.yaml. |
| [3NcVhj3KfqYrFM3gfR6jfm545ta](https://jobs.colony2.com/c2/jobs/3NcVhj3KfqYrFM3gfR6jfm545ta) | L7BlU5 | infra | 12-17 22:27 | `inline` | success | 0 | Replacement assembly Verify passed. No live effects. |
| [1ir3V1gNF2StI8njAtwEEYq0p8D](https://jobs.colony2.com/c2/jobs/1ir3V1gNF2StI8njAtwEEYq0p8D) | 1FTcI7 | recipes | 12-18 04:23 | `86430dc` | cancelled | 0 | Proposed mixed-path exception. Cancellation returned at deployment chapter 1502. |

A reply is a submitted input result. The two cancellation messages and the unanswered renewal are separate. Job success describes the returned assignment result. It includes a requested withdrawal and reports of unavailable evidence. The count covers this family only. No live cloud checks were performed for this audit.
