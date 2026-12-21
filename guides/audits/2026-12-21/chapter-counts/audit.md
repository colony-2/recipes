# Why a job has hundreds of chapters

**A typical job on the latest Adaptive4 revision had 270 chapters, eight owner calls and eight activity decisions.** The chapter number is a position in the durable execution history. It overstates how often the owner paused. There is also real wasted work. The worst older jobs repeatedly chose unavailable actions. On the current revision the more common problem is sending work back through implementation to fix review attachments.

The [inventory](inventory.md) covers 64 Adaptive jobs with activity in the 48 hours ending December 21, 2026 at 19:12:10 UTC. They added 17,751 chapters during that window, of which 13,349 (75%) were status records. The previously cited chapter numbers include earlier work too. Across these jobs, lifetime histories through the cutoff contained 35,982 chapters. Ten exceeded 1,000. All ten had run Adaptive3.

## What the owner actually did

These 15 jobs used Adaptive4 `b0904750` throughout. All recorded c2j `ecded07f`. Each retained one owner session ID. Counts are per-job medians through the cutoff, with children counted separately.

| Jobs | Chapters | Excluding status | Activity decisions | Owner calls | All Codex calls | Form waits |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| All 15 | 270 | 88 | 8 | 8 | 10 | 0 |
| 4 completed | 254 | 69.5 | 9 | 10 | 12 | 0.5 |
| 10 still open | 314.5 | 91 | 9.5 | 9.5 | 11 | 0.5 |
| 1 cancelled | 67 | 22 | 4 | 4 | 4 | 2 |
| 8 with no rejected choices | 201 | 61 | 6 | 6.5 | 9.5 | 0 |

All four completions were child jobs. The table describes the sample so far. It cannot forecast the final size of a typical top-level job. Medians in different columns need not add up.

Of 4,026 chapters, **2,897 (72%) were status tasks**. Of those, 2,758 repeated the preceding status value in the same job, comparing only status records. The remaining 1,129 chapters included 193 Codex results, 238 command records, 156 hook records, 176 parallel launch, pin and collection records, and 366 other records such as workspace operations, activations and inputs. There were 34 runtime checkpoints, mostly for collecting parallel work or awaiting other jobs, and 11 form waits across seven jobs. A wait can last hours in one chapter.

The [owner decision](../../../../recipes/adaptive4/owner/decide.yaml) sets a progress label. In the observed engine, [completing a scope](https://github.com/colony-2/c2j/blob/ecded07f58011f1b6f85132bbce87d4c6c45f478/pkg/worker/compiler/execution_scope.go#L375-L392) calls [the status recorder](https://github.com/colony-2/c2j/blob/ecded07f58011f1b6f85132bbce87d4c6c45f478/pkg/worker/compiler/status_history.go#L28-L69). Once a status exists, it records a task even when the completed scope has no new declaration. That includes nested states, sequences and operations. Of the 2,897 records, 2,779 landed in the same UTC second as the preceding chapter. This explains the volume. It does not measure persistence or replay cost.

**The owner does spend time deciding.** Of 133 decisions, 49 used the next activity already supplied with work. The other 84 invoked the owner separately. Of 143 owner calls, 84 were for choosing and 59 for other work. The 84 calls accounted for 18% of recorded owner execution time, with a median of 32 seconds against 266 seconds for implementation. The other 50 Codex calls were 32 consultation or negotiation replies and 18 independent assessments. These are operation results, which can include many internal model steps. All 193 reported schema-valid output with zero output repair attempts. No non-status task path showed a runtime attempt above one. A recipe can still repeat an activity at attempt one.

## When repetition was real

Across all versions with status history, 287 of 796 decisions in the window went directly to the dispatch policy's rejected state. **Three older jobs account for 223 of those 287 rejections (78%).**

| Job and recipe at the time | Rejected / decisions | Longest consecutive run | What happened |
| --- | ---: | ---: | --- |
| [Pulse SDK](https://jobs.colony2.com/c2/jobs/7pdNMG58ZWligKUOzQ9v9FGAh4J/chapters/14) · A3 `1e435a95` | 102 / 112 | 64 | The delegate repeatedly requested withdrawal without a human withdrawal, then repeatedly tried to ask. |
| [Cortex recovery](https://jobs.colony2.com/c2/jobs/KYQDKBHL1Le1Ldmy6JquslppVVh/chapters/23) · A3 `1e435a95` | 67 / 69 | 64 | Requests to ask for release or withdraw failed their prerequisites. |
| [Cortex build](https://jobs.colony2.com/c2/jobs/C23NiaHDyP8m78HH4R1CnDxZVw5Tb/chapters/56) · A4 `e0f597c6` | 54 / 60 | 24 | The owner received the missing withdrawal instruction correction and kept choosing withdrawal. |

On A4 `b0904750` there were **8 direct rejections in 133 decisions** in the 15 single-revision jobs, with no consecutive rejections. Five involved selecting documents that did not exist yet. Including the post-upgrade portions of eight additional jobs gives 9 in 206 decisions. These rates use observed outer-loop state completions, excluding three jobs without status history. The comparison is observational and the assignments differ.

The largest job, [pgjobdb](https://jobs.colony2.com/c2/jobs/6KkmBg7vJkq9jM8Ol8VMiIGoPAo/chapters/2753), had 3,031 chapters including 2,386 status records and 141 decisions across five revisions. Only 426 chapters were new in the window. Just ten decisions used current Adaptive4, with no direct rejections. The same distinction matters for [Pulse GCE](https://jobs.colony2.com/c2/jobs/C23NZRXan05tWlLCUR2rbpub8mDAr/chapters/1549), where all 12 direct rejections preceded Adaptive4.

## The current source of avoidable work

In the 15 current jobs, owners selected review 41 times. Five were in progress. Of the 36 results returned to the owner, five passed or were covered, one was stuck and **30 requested changes**. I classified each by the reason in the next owner input. Thirteen involved the review package (12 file failures in seven jobs and one missing commit message), 11 reported failed checks and six came from assessments. The 13 package failures led to ten implementation selections, two review retries and one negotiation. The dispatch policy had accepted these reviews, so a counter of rejected actions misses them.

- **The set of files can grow unexpectedly.** [Client #14](https://jobs.colony2.com/c2/jobs/3Bmp2vjfZbJmJ55t6SbmHEvSd6J/chapters/14) selected and described four files but emitted 25 under `review/`. The [work recipe](../../../../recipes/adaptive4/owner/work.yaml) captured all 25. [#24](https://jobs.colony2.com/c2/jobs/3Bmp2vjfZbJmJ55t6SbmHEvSd6J/chapters/24) reported 21 missing descriptions. The repair omitted the structured commit message and [#86](https://jobs.colony2.com/c2/jobs/3Bmp2vjfZbJmJ55t6SbmHEvSd6J/chapters/86) requested another implementation. Later [#147](https://jobs.colony2.com/c2/jobs/3Bmp2vjfZbJmJ55t6SbmHEvSd6J/chapters/147) caught seven missing assertions, a substantive reason to return to implementation.
- **Diagnostic inputs can become review attachments.** In [Cortex #95](https://jobs.colony2.com/c2/jobs/I99k6unVDoRbo2oWV9jcwOBpdDP/chapters/95) and [c2j #174](https://jobs.colony2.com/c2/jobs/7jSr8ZbiObvuoqxCxiY3WvF0rn1/chapters/174), the owner selected the previous validator log to inform a repair. No new review files were emitted. The fallback reused the input files, so the validator demanded a description for its own `error/review-files.log`.
- **A different instruction can still check identical evidence.** In [c2j #35](https://jobs.colony2.com/c2/jobs/QZuTG47uPCd0cQI3Nf9471I7pPG/chapters/35) the owner requested just two implementation files. At [#52](https://jobs.colony2.com/c2/jobs/QZuTG47uPCd0cQI3Nf9471I7pPG/chapters/52) it explicitly added a negotiation report and transcript. [Implementation assessment](../../../../recipes/adaptive4/processes/assess.yaml) validates the saved implementation documents. At #24, #41 and [#58](https://jobs.colony2.com/c2/jobs/QZuTG47uPCd0cQI3Nf9471I7pPG/chapters/58) it received the same three names, including the report without its linked transcript. The three retrieved error logs had identical digests. After negotiation and rebuilding the saved package, [#132](https://jobs.colony2.com/c2/jobs/QZuTG47uPCd0cQI3Nf9471I7pPG/chapters/132) passed the file check.

For comparison, [Auth](https://jobs.colony2.com/c2/jobs/Gbj6FpadRofgeUCWGpDBnsNgnBS/chapters/14) went straight through implementation, review and finish. It still took 114 chapters, with 83 status records, four owner calls, two independent assessments and no human waits. [Client](https://jobs.colony2.com/c2/jobs/3Bmp2vjfZbJmJ55t6SbmHEvSd6J/chapters/540) finished with 557 chapters, 439 status records, 18 owner calls, ten consultation calls, three assessments and one rejected choice. The two form waits (#272–273 and #482–483) accounted for 9 hours 41 minutes of its 11 hours 13 minutes. Its first implementation alone ran about 18 minutes, followed by eight records repeating the same progress label in the same second.

## What I would change first

1. **Recipes** should separate working inputs, diagnostics and published attachments. Validate the exact saved set and commit details together before expensive checks. Allow correction of that set while preserving the candidate and valid metadata. If the same check would receive unchanged inputs, tell the owner what must change before repeating it. Keep independent findings and failed tests visible.
2. **Cortex and c2j** should show an activity timeline with results, waits, changes of direction and retries grouped under the corresponding activity. Keep the full trace available. A target of 20–50 readable entries makes sense for that view. Changing how c2j records status tasks needs replay compatibility checks.
3. **Recipes verification** should track consecutive rejected choices separately from repeated validation of unchanged evidence. Include the three historical loops, the attachment failures above, the clean Auth path and the genuine missing-assertion finding. Keep the result-plus-next-activity handoff and regular checkpoints.
