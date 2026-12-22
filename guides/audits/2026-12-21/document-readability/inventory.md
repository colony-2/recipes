# JobDB review evidence

[Findings](audit.md) · Observed December 21, 2026 around 22:27 UTC in the c2 tenant at db.lab.c2.run. No submissions or changes to jobs.

[JobDB](http://db.lab.c2.run:8081/project/c2/jobs/REFvStFmPBXudyzwRROQF2H8n1E/story?inbox=reviews&review_id=65794651-3278-442f-8f2d-434600a26a87&document_id=review%2Fjobdb-api-snapshot-repair.md) `REFvStFmPBXudyzwRROQF2H8n1E` ran Adaptive4 `b09047508788162dfce47cc4bea39ca394a9fe4a` on c2j `ecded07f`. Parent `C23NlrBjleivoeBN1WlX0PR4LXmvO` delegated through recipes.run. The latest recorded chapter was a wait at [227](https://jobs.colony2.com/c2/jobs/REFvStFmPBXudyzwRROQF2H8n1E/chapters/227). Review `65794651-3278-442f-8f2d-434600a26a87`, revision 1, request `53af78b8-0235-46d7-9cdf-e77bbfd70700`.

| Chapter | What to inspect |
| --- | --- |
| [9](https://jobs.colony2.com/c2/jobs/REFvStFmPBXudyzwRROQF2H8n1E/chapters/9), [115](https://jobs.colony2.com/c2/jobs/REFvStFmPBXudyzwRROQF2H8n1E/chapters/115), [185](https://jobs.colony2.com/c2/jobs/REFvStFmPBXudyzwRROQF2H8n1E/chapters/185), [213](https://jobs.colony2.com/c2/jobs/REFvStFmPBXudyzwRROQF2H8n1E/chapters/213) | Same owner session. Initial instructions, implementation, outcome report and subsequent choice. Compare the two stored versions of `review/jobdb-api-snapshot-repair.md`. Both hashes match their producer inventories. |
| [175](https://jobs.colony2.com/c2/jobs/REFvStFmPBXudyzwRROQF2H8n1E/chapters/175), [202](https://jobs.colony2.com/c2/jobs/REFvStFmPBXudyzwRROQF2H8n1E/chapters/202) | Separate reviewers. First asks for an updated test report. Second confirms the private scope and open release requirements. |
| [213](https://jobs.colony2.com/c2/jobs/REFvStFmPBXudyzwRROQF2H8n1E/chapters/213) | “The verified change still needs a delivery decision before merge. Choose ask with decision deliver. Clarification and feedback cannot authorize delivery.” The owner chose `ask / deliver` and wrote “Do you confirm keeping this candidate private and off the merge queue?” |
| [223](https://jobs.colony2.com/c2/jobs/REFvStFmPBXudyzwRROQF2H8n1E/chapters/223), [226](https://jobs.colony2.com/c2/jobs/REFvStFmPBXudyzwRROQF2H8n1E/chapters/226) | Generated form and input request. Title Result, no settings, empty document metadata, three attachments. Buttons Revise and Merge and run configured publication. |

The CLI rejected the server's goal fields. I read the JobDB records and selected artifacts directly. Cortex required sign-in in the inspection browser. I checked the served application bundle `index-mAexOPQ3.js` against the corresponding rendering logic in Cortex `17d7b09`. I did not inspect a signed-in screenshot or establish the exact deployment commit.

## Earlier comparisons

Reused [the earlier inventory](../askme-usage/inventory.md) from December 19 at 18:33:17 UTC through December 21 at 18:33:17 UTC. These are all Adaptive4 `b090475` forms titled Result in that sample. The linked JobDB review arrived later. The title is a selection criterion. All 12 had empty document metadata and the same affirmative merge button. Those counts describe presentation, not whether every document was difficult to read.

| Job and form | Chapter | Overview producer | Overview |
| --- | ---: | ---: | --- |
| [jobdb C70N31gpn](https://jobs.colony2.com/c2/jobs/C70N31gpnSk4DDehLZHj0iRuqQj/chapters/446) | 446 | 351 | `review/commit-only-recovery-assessment.md` |
| [jobdb C70N31gpn](https://jobs.colony2.com/c2/jobs/C70N31gpnSk4DDehLZHj0iRuqQj/chapters/471) | 471 | 351 | `review/commit-only-recovery-assessment.md` |
| [jobdb C23MnWgwr](https://jobs.colony2.com/c2/jobs/C23MnWgwrzZRd10ZJkicmfPiDp06P/chapters/150) | 150 | 144 | `review/jobdb-docs.diff` |
| [jobdb C70N31gpn](https://jobs.colony2.com/c2/jobs/C70N31gpnSk4DDehLZHj0iRuqQj/chapters/559) | 559 | 351 | `review/commit-only-recovery-assessment.md` |
| [pgjobdb 1KDim6WLC](https://jobs.colony2.com/c2/jobs/1KDim6WLCUnQlGYsIw9EaDm0LWo/chapters/506) | 506 | 465 | `review/pg-comment-final-assessment.md` |
| [jobdb-client 3Bmp2vjfZ](https://jobs.colony2.com/c2/jobs/3Bmp2vjfZbJmJ55t6SbmHEvSd6J/chapters/271) | 271 | 230 | `review/client-assessment.md` |
| [pgjobdb 6KkmBg7vJ](https://jobs.colony2.com/c2/jobs/6KkmBg7vJkq9jM8Ol8VMiIGoPAo/chapters/3004) | 3004 | 2970 | `review/structured-arbitration-fixture-assessment.md` |
| [cortex C23NlOWro](https://jobs.colony2.com/c2/jobs/C23NlOWronRDLWfcT3Q4xgBXRSgxL/chapters/402) | 402 | 361 | `review/job-thread-assessment.md` |
| [jobdb C23NcO4Em](https://jobs.colony2.com/c2/jobs/C23NcO4Em5zc6MnsQRqbNYf20eNaW/chapters/643) | 643 | 602 | `review/sqlite-checkpoint-assessment.md` |
| [cortex I99k6unVD](https://jobs.colony2.com/c2/jobs/I99k6unVDoRbo2oWV9jcwOBpdDP/chapters/378) | 378 | 337 | `review/outcome-evidence.md` |
| [c2j 7jSr8ZbiO](https://jobs.colony2.com/c2/jobs/7jSr8ZbiObvuoqxCxiY3WvF0rn1/chapters/312) | 312 | 271 | `review/shutdown-assessment.md` |
| [jobdb C23NcO4Em](https://jobs.colony2.com/c2/jobs/C23NcO4Em5zc6MnsQRqbNYf20eNaW/chapters/668) | 668 | 602 | `review/sqlite-checkpoint-assessment.md` |

I read three earlier attachments and checked their producer digests. Client 271 asks about a private handoff while offering a merge action. Cortex 402 opens with a commit and assessment verdict. JobDB 643 led to a request for a plain-English explanation. JobDB 668 gave that explanation, kept the overview from 602 and made the API impact explicit.
