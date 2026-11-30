# November 30 qualification

## Recorded typing-fix incident

A read-only replay of the retained JobDB tasks confirmed that both receivers admitted the same Cortex contribution. The replacement receiver installed commit `d29d3275c6174475238ba6dfb130285d38e28e84` on `refs/heads/main`. The caller's receipt check accepted that replacement as the owner, returned the matching Change-ID as successful and read publication as skipped. This replays the previously failing evidence checks. It leaves the original jobs untouched. [Parent](https://jobs.colony2.com/c2/jobs/C23MiKycs9fZznroKWPM42okCsYhK) · [Original receiver](https://jobs.colony2.com/c2/jobs/C26Q3Eog7gZ0FAm2NYXFDq6t4OTMW) · [Replacement](https://jobs.colony2.com/c2/jobs/C23Mo9p4PscYFnlLob2iUkpbXiTER)

## Regression checks

| Behavior checked | Level, importance and evidence |
|---|---|
| A missing image in a message or attached document returns a diagnostic to the delegate and opens zero human forms. | Critical, native integration. Both tests use the actual Markdown checker. One deliberately leaves the image in job history and omits it from the form. [Review submissions](../../../recipe-tests/adaptive3/dispatch-record.test.yaml) |
| The corrected review delivers the selected document and both real image files. | Critical, native integration. The test opens the two stored references from the emitted form and compares each byte for byte with its corresponding PNG fixture. [Form and file checks](../../../recipe-tests/adaptive3/dispatch-record.yaml) |
| A final UI review needs two distinct selected image attachments when the author identifies a UI change. | Critical, native integration. Tests with both views and with the mobile capture omitted exercise the actual dispatch decision. [Dispatch checks](../../../recipe-tests/adaptive3/dispatch-check.test.yaml) |
| Reverification preserves acceptance for the same work and clears it for a changed candidate, changed verification settings or failed check. | High, unit, jq. Exercises the recipe's record update with and without the queue. [Decision record cases](../../../recipe-tests/adaptive3/test_dispatch_record.py) |
| Only a replacement with matching intake and merge evidence can supply a landing receipt. | Critical, unit, Python and Git. Includes mismatched bundle, Change-ID, commit, branch, receiver and claimed publication hash. [Merge queue cases](../../../recipe-tests/test_merge_queue.py) |
| Failed required publication remains open. An explicitly requested patch can finish without landing. | Critical, native integration. [Queue caller](../../../recipe-tests/adaptive3/merge-queue-caller.test.yaml) · [Publication recovery](../../../recipe-tests/adaptive3/publication-routing.test.yaml) · [Patch handoff](../../../recipe-tests/adaptive3/finish-patch.test.yaml) |

The local run used the repository's pinned c2j runtime, real command and form operations for the attachment checks, and scripted agent decisions for workflow routing. The dispatch checks, review submissions, delegate, queue caller, publication routing and requested-patch suites passed. Three public build cases also passed, covering a normal merge, verified no-change completion and Take to Completion with a fresh-consumer check. The last fixture initially selected a 1P while omitting the negotiation it linked. Selecting both the report and its transcript let the original flow finish with one human review. The Python suites passed 45 Adaptive3 tests and 22 merge-queue tests. Several native cases exceeded the initial one-minute test timeout under concurrent load and passed with a longer local test deadline.

The effect of the prompt changes on real delegate decisions is still unmeasured. Older jobs retain the recipe they resolved. Use the [next 30 jobs and measures](implementation.md#check-the-next-30-jobs) for the production comparison.
