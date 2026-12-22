# Document reviews, Q&A and AskMe

**On Adaptive4 `b090475`, 22 of 25 substantive reviews with a human reply included documents. Eight had a question board. All eight asked one question.** No job on this revision selected AskMe generation.

The [inventory](inventory.md) covers December 19, 2026 at 18:33:17 UTC through December 21 at 18:33:17 UTC. Of 421 retained job histories reviewed, 380 had activity in that interval. There were 114 new forms in 45 jobs. I excluded 24 workflow switches, six progress or withdrawal decisions, one tools request and one cell creation review from the substantive counts. The table includes unanswered forms and assisted replies. The opening figures use only matching human submissions excluding the recorded upgrade assistant.

| Recipe at presentation | Jobs | Substantive forms | With documents | Documents without Q&A | One question | Two questions |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Adaptive3 | 15 | 31 | 15 | 15 | 0 | 0 |
| Earlier Adaptive4 | 14 | 22 | 15 | 11 | 5 | 1 |
| Adaptive4 `b090475` | 13 | 29 | 25 | 18 | 8 | 1 |
| All revisions | 35 | 82 | 55 | 44 | 13 | 2 |

Jobs can cross revisions. Q&A counts the actual structured choice questions on each form. The introduction, free-text reply, Other field and merge or revision buttons do not count. All 15 boards matched the questions in the owner's structured response, including 11 boards that also carried documents. No board had more than two questions. A document attachment alone tells us little about reading effort. The records show what C2 offered and how people replied, without tracking document views.

## Why documents dominate

On `b090475`, the [form builder](../../../../recipes/adaptive4/processes/present.yaml) supplies question cards only for Align. All 12 Result forms and four Document reviews carried documents without cards. Two Question forms took a text reply. Of 11 Align forms, two invited open feedback, eight asked one question and one asked two. The only two-question form, [Auth 65](https://jobs.colony2.com/c2/jobs/C23NluLGFGhqwpug2vlwuoNzN602u/chapters/65), has no recorded response and the job was later cancelled.

- Top-level jobs used boards on 7 of 14 forms. Children used them on 2 of 15. The [Client handoff](https://jobs.colony2.com/c2/jobs/3Bmp2vjfZbJmJ55t6SbmHEvSd6J/chapters/271) illustrates the risk of using Result for a scope discussion. Its question concerned private sharing, while its buttons offered revision or merge.
- [Root 39](https://jobs.colony2.com/c2/jobs/C23NlrBjleivoeBN1WlX0PR4LXmvO/chapters/39) asked about import compatibility. The requester raised the CLI in feedback, leading to a [second single-question board](https://jobs.colony2.com/c2/jobs/C23NlrBjleivoeBN1WlX0PR4LXmvO/chapters/62). Group related decisions when the owner already knows both. Leave room for follow-ups when the reply changes the problem.
- [c2j 104](https://jobs.colony2.com/c2/jobs/C23Nl8huuTQXkyOfaSR287QC45ATE/chapters/104) paired two independent release decisions. The requester selected a trigger and used Other to explain their preference on provenance. That is the only answered two-question board in the window.

## Did AskMe run?

**Zero successful generations.** Across 38 Adaptive4 jobs, 441 recorded choices offered `generate_questions` in the actual owner schema, including 193 in 22 jobs on `b090475`. No owner selected it. This counts decisions and work continuations, including many tasks with no reason to ask anything. More directly, all 17 Align forms had the generator available at selection time. The owner supplied question objects or an empty list every time. No generated IDs were selected. The one-question pattern was already present in the owner output before form construction.

One older [Cortex job](https://jobs.colony2.com/c2/jobs/C23Nhu04TqCjfTEO56vnP3yKkScO1) used the previous `interview` activity four times. Three requests were actually instructions to submit a merge. Tasks 148, 163 and 178 stopped before provider execution because the required secret `ask_api_key` was unavailable. The fourth stopped at Markdown validation. This establishes a historical failure. The [current provider configuration](../../../adaptive4/ASKME.md) remains untested by this cohort.

This is a short, uneven sample. The latest revision first presented a form in this window on December 21 at 04:26 UTC. The second 24 hours account for 77 of the 82 substantive forms. This limits what we can infer about changes over time.

## What to test next

**Use Align for human review throughout the job.** Scope, design and the finished result are subjects of alignment. Internal verification and independent assessment supply evidence. The [Refine proposal](../../../FEATURE_REQUEST_ASKME_REFINE.md) describes how a person can explore that evidence through a branching interview.

1. The owner supplies the work, relevant evidence, prior decisions and a paragraph explaining the recommendation and its implications. The framework invokes AskMe by default, even when the owner is confident in the recommendation. AskMe generates the dependent questions, including challenges to assumptions the owner may have missed. Remove the owner step that selects individual cards.
2. Give Cortex the validated tree for one review. Start with the paragraph and the first relevant question. Keep documents and evidence one click away. Let the reader follow branches, go back and change answers without another owner turn. Preserve independent answers when a change makes one branch irrelevant.
3. Return the submitted answers and comments together to the owner. Show any required authorization for a specific effect within that exchange. Keep it explicit and bound to the reviewed revision. A preference, skipped question or saved draft grants no authority.
4. Run a separate provider check using non-sensitive Markdown. Then test the full path with two answers that lead to different follow-ups. Measure whether a reader can understand the tradeoffs without opening a document, whether answers change the work, and how many times the person is interrupted. A single opening question can lead to a useful interview. Count the reachable path and completed exchange separately from questions visible at once.
