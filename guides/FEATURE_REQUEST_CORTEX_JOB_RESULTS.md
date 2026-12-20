# Cortex change request — show the final answer in the job thread

**Target cell** `cortex`

**First producer** `build.yaml` and Adaptive4 in `recipes`

When a job finishes, the requester should be able to read the answer and open its supporting documents in **Thread**, even if the job never asked a question. Give the result the same reading experience as a review, with no response controls. Showing a result must never open an input, create a review, or hold the job open.

## Reproduce the missing answer

[Job C23NiGgb1DybdlrQcnRFH9r6XBKC9](https://jobs.colony2.com/c2/jobs/C23NiGgb1DybdlrQcnRFH9r6XBKC9) reported a previously working Cortex build command that now failed at `pnpm install`. The owner reproduced the error, verified a workaround and returned it in the final output. The requester saw the job complete without receiving the answer.

```sh
c2j job result C23NiGgb1DybdlrQcnRFH9r6XBKC9 --field /summary
```

At Recipes `e28ed65`, the [terminal output](http://db.lab.c2.run:9047/v1/tenants/c2/jobs/C23NiGgb1DybdlrQcnRFH9r6XBKC9/chapters/57) has a nonempty `summary`, empty `artifact_refs` and no reviews. At Cortex `cb78fc93`, [Thread](https://github.com/colony-2/cortex/blob/cb78fc93860a2bd70acaeb7648da332465c3bdcb/web/app/src/components/JobConversation.tsx#L536-L555) reads `completion_detail` and final documents. That job has no completion detail. Its answer is in the recipe output.

The regression check is simple. Open that completed job, or a fixture with the same output, and find the copyable shell command in Thread without opening Execution, Trace, a review or a file.

## Producer contract

Any recipe can declare `result/v1` in the **terminal recipe output**. The [producer guide](RESULT_V1.md) and [JSON Schema](result-v1.schema.json) describe the contract. The following is a complete summary-only example. The answer distinguishes the verified workaround from restoring the original install behavior.

```json
{
  "result": {
    "type": "result/v1",
    "summary": "The new board dependency needs preparation. This workaround built Cortex in a clean checkout.\n\n```sh\nbash scripts/install-web-deps.sh && make web-embed && bash scripts/go.sh install ./server/cmd/cortex\n```\n\nThe previous pnpm install command still fails on its own.",
    "documents": []
  },
  "artifact_refs": {}
}
```

A report can return several documents. The stored references below illustrate the existing c2j format. Use real fixture artifacts to exercise opening them.

```json
{
  "result": {
    "type": "result/v1",
    "summary": "The clean checkout reproduced the failure. The report compares two ways to restore the original install command.",
    "documents": [
      {"document_id": "review/options.md", "title": "Installation options", "description": "Tradeoffs and recommendation"},
      {"document_id": "checks/clean-install.txt", "title": "Clean checkout log"}
    ]
  },
  "artifact_refs": {
    "review/options.md": {"kind": "stored", "name": "review/options.md", "stored": {"key": {"jobId": "example", "taskOrdinal": 8, "name": "review/options.md", "sizeBytes": 251}}},
    "checks/clean-install.txt": {"kind": "stored", "name": "checks/clean-install.txt", "stored": {"key": {"jobId": "example", "taskOrdinal": 6, "name": "checks/clean-install.txt", "sizeBytes": 123}}}
  }
}
```

- `result.type` is exactly `result/v1`. Every result includes a nonblank Markdown `summary` for the requester. It gives the answer and a short account of what happened, including material gaps. Show it once, even when the legacy top-level `summary` also exists. Keep it visible with or without documents.
- `result.documents` is an ordered array. Each `document_id` is a unique, exact alias in the same outcome's `artifact_refs`. Optional `title` and `description` are plain text. Fall back to the alias when the title is absent.
- The list selects the documents presented with the answer. Other exported artifacts remain accessible through existing inspection tools. An empty list is meaningful.
- The final document manifest remains authoritative for artifact availability, access and download. Resolve each alias there. Never infer a producer from a filename, fetch a URL from the descriptor, or scan intermediate tasks for a replacement.

Recipes owns emitting this structure and preserving the existing top-level `summary`, `artifact_refs` and operational receipts for current consumers. Cortex owns reading and displaying the result for **any** recipe. No recipe-name check or new AskMe operation is needed.

## Reader experience and compatibility

1. Show the answer inline at completion in the default Thread view, including on refresh and reopening an archived job. Preserve paragraphs, lists and fenced commands using safe Markdown rendering. Keep long commands readable and copyable on mobile.
2. Show selected documents below the answer in the supplied order. Reuse the [existing viewer](https://github.com/colony-2/cortex/blob/cb78fc93860a2bd70acaeb7648da332465c3bdcb/web/app/src/components/FinalDocuments.tsx). A missing or unreadable file should show a local diagnostic while leaving the summary and other files usable.
3. For older jobs without a recognized result, show a nonblank top-level string `summary` and retain existing final-document behavior. With neither, keep the existing completion view. Never dump arbitrary output objects into Thread.
4. Bind the result, status and document manifest to the same terminal attempt. Clear stale results when the job restarts or the reader changes jobs. Preserve failure and cancellation details. A result cannot change job status or imply an approval.
5. Leave earlier reviews and their replies intact. A result has no directions, settings, acknowledgement, pending-input count or submission. Any conversation about whether a workaround is satisfactory happens before completion.

The [conversation projection](https://github.com/colony-2/cortex/blob/cb78fc93860a2bd70acaeb7648da332465c3bdcb/server/internal/cortex/conversation.go#L434-L526) already identifies the selected attempt for final documents. Consider projecting only the presentation fields there. Cortex owns the implementation choice.

## Acceptance checks

| Priority | Check | Expected outcome |
| --- | --- | --- |
| Critical | Archived example above, no reviews or documents | Thread displays the original command and explanation. No response is requested. |
| Critical | Summary-only `result/v1` with a matching legacy summary | The answer appears once on desktop and mobile. Line breaks and code survive copying. |
| Critical | Two documents, an unlisted export and an earlier review | Both selected files open in order. The earlier review remains readable. The unlisted export stays out of the result. |
| Critical | Switch jobs or restart after an earlier successful attempt | The reader never sees the previous answer or opens a document from the wrong attempt. |
| High | One unresolved alias, duplicate alias or unavailable document | The answer and healthy attachments remain usable. No replacement file is guessed. |
| High | Unknown version, malformed result, missing summary, failure or cancellation | Existing status, diagnostics and legacy documents remain usable. No raw internal output or spurious review appears. |

Please include server and UI regression tests, plus desktop and mobile evidence from the normal job thread. Exercise a real terminal recipe output alongside the old job fixture. The Cortex dependency-install change and Adaptive4's choice of when to ask for feedback are separate work.
