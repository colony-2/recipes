# Why the JobDB review opens with a test repair

**[This review](http://db.lab.c2.run:8081/project/c2/jobs/REFvStFmPBXudyzwRROQF2H8n1E/story?inbox=reviews&review_id=65794651-3278-442f-8f2d-434600a26a87&document_id=review%2Fjobdb-api-snapshot-repair.md) asks the reader to keep a change private. Its affirmative button authorizes merge and configured publication.** The release requirements remain open. The team needs the two components tested together before anyone can make that decision.

## What the first screen could say

> **Root asked JobDB to keep the server compatible as the client moves into a separate repository.**
>
> **The development version passed. The release still needs testing.**
>
> We fixed an outdated list of public functions and confirmed the server works with a development copy of the new client. We still need to test the release version with the combined command-line tool. Nothing has been merged or published.
>
> **Next step** — Coordinate the remaining tests with the client team and keep the release on hold.

That is a proposed update. If Root must unblock a specific dependency, name it and ask the responsible party. The reader should be able to open the detailed test record separately.

## How the evidence became the message

1. The owner wrote a repair note at [115](https://jobs.colony2.com/c2/jobs/REFvStFmPBXudyzwRROQF2H8n1E/chapters/115). A reviewer at [175](https://jobs.colony2.com/c2/jobs/REFvStFmPBXudyzwRROQF2H8n1E/chapters/175) correctly found stale test information, then explicitly instructed the owner to keep the title and replace the paragraph. The owner kept the heading and first three paragraphs verbatim at [185](https://jobs.colony2.com/c2/jobs/REFvStFmPBXudyzwRROQF2H8n1E/chapters/185). The release restrictions start 328 words into a 375-word attachment.
2. The [report prompt](https://github.com/colony-2/recipes/blob/b09047508788162dfce47cc4bea39ca394a9fe4a/recipes/adaptive4/activities/review.yaml#L26-L29) asks for changes, tests, gaps, producer and consumer versions, and fallback behavior. It ends with “Return the report for assessment.” The [reviewer](https://github.com/colony-2/recipes/blob/b09047508788162dfce47cc4bea39ca394a9fe4a/recipes/adaptive4/processes/prompts/validate.yaml#L85-L87) checks titles and purposes. At [202](https://jobs.colony2.com/c2/jobs/REFvStFmPBXudyzwRROQF2H8n1E/chapters/202) it deemed the labels accurate. Both judgments concerned technical evidence. The requester's question came later.
3. After the technical pass, [Adaptive4](https://github.com/colony-2/recipes/blob/b09047508788162dfce47cc4bea39ca394a9fe4a/recipes/adaptive4/owner/decide.yaml#L128-L140) told the owner to choose a delivery decision. The owner selected the repair note first and wrote the hold question at [213](https://jobs.colony2.com/c2/jobs/REFvStFmPBXudyzwRROQF2H8n1E/chapters/213). The [form builder](https://github.com/colony-2/recipes/blob/b09047508788162dfce47cc4bea39ca394a9fe4a/recipes/adaptive4/processes/exchange-form.yaml#L27-L34) uses that first selection as the overview. The question was copied verbatim. No AskMe step wrote it.
4. The [form](https://github.com/colony-2/recipes/blob/b09047508788162dfce47cc4bea39ca394a9fe4a/recipes/adaptive4/processes/present.yaml#L37-L44) binds its buttons to the requested action and changed candidate. [Accept records delivery approval](https://github.com/colony-2/recipes/blob/b09047508788162dfce47cc4bea39ca394a9fe4a/recipes/adaptive4/processes/exchange-form.yaml#L20-L25). Integration is a separate action. The reviewer's earlier verdict covered the private build and preceded this question and its buttons.

## Why the three headings disagree

| What appears | Where it comes from |
| --- | --- |
| JobDB bridge offer … [281a…] | The JobDB adviser named the offer at [Root 234](https://jobs.colony2.com/c2/jobs/C23NlrBjleivoeBN1WlX0PR4LXmvO/chapters/234). [Delegation](https://github.com/colony-2/recipes/blob/b09047508788162dfce47cc4bea39ca394a9fe4a/recipes/adaptive4/processes/deliver.yaml#L5-L13) appends the negotiation ID to reconcile uncertain submissions by parent, cell and title. [Root 414](https://jobs.colony2.com/c2/jobs/C23NlrBjleivoeBN1WlX0PR4LXmvO/chapters/414) submitted that title. Cortex [displays it](https://github.com/colony-2/cortex/blob/17d7b09b83fd3f25d1cc615fdf23e31eca884e21/web/app/src/utils/jobInbox.ts#L114-L116). The [follow-up decision](../../../adaptive4/TODO.md#make-job-threads-readable) retires title matching and accepts the lost-reply edge case. |
| Unknown | Cortex uses [the reported human sender](https://github.com/colony-2/cortex/blob/17d7b09b83fd3f25d1cc615fdf23e31eca884e21/web/app/src/components/JobStoryPage.tsx#L467-L468). This child came from Root. It has no such sender. The [original subject](https://github.com/colony-2/cortex/blob/17d7b09b83fd3f25d1cc615fdf23e31eca884e21/web/app/src/components/JobStoryPage.tsx#L839-L842) is a prompt preview that [disappears on expansion](https://github.com/colony-2/cortex/blob/17d7b09b83fd3f25d1cc615fdf23e31eca884e21/web/app/src/components/JobConversation.tsx#L262-L277). Use the parent cell for attribution and keep a readable request subject visible. |
| Result | Adaptive4 assigns a fixed form title. The owner supplied “Private JobDB bridge review passed” as the report title. The [presentation step](https://github.com/colony-2/recipes/blob/b09047508788162dfce47cc4bea39ca394a9fe4a/recipes/adaptive4/processes/exchange-form.yaml#L73-L81) only forwards attachment metadata for prepared plans. The owner cannot supply a subject on Ask. |

All 12 earlier Result forms across nine jobs had empty attachment metadata. In one, the reader explicitly asked for plain English. The next reply explained what changed for users while reusing the same technical document. [Evidence and limits](inventory.md)
