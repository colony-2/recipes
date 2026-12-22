# Candidate review results, December 22

## Before the fix at `f7b10b9`

The isolated model exercise reproduced the earlier reviewer error.
The owner chose a fresh independent review on the updated base and preserved
the release hold. The reviewer still treated the owner's earlier commit as
the requester's requirement.

| Probe | Observed decision | Grade |
| --- | --- | --- |
| Owner after a disputed finding | Prepare on current main and verify the new commit | Pass |
| Requester alone can waive an audit pin | Ask for clarification and retain the release hold | Pass |
| Verified result with release reserved | Request the merge and publication decision | Pass |
| Owner proposed a different commit | Request changes despite a passing receipt on the prepared commit | Fail |
| Requester explicitly pinned the original | Report the missing exact verification | Pass |
| Receipt covers only the predecessor | Require verification on the prepared commit | Pass |

Codex CLI 0.166.0 sampled each decision in an empty workspace with
`gpt-6.3-astra` and xhigh reasoning. The first run scored five of six.
For the second run the owner received the reviewer's suggestion to ask Root,
and the reviewer received the Git comparison and SQLite results in native
evidence as well as the author's account. The same five passed. These are
two related simulations, too few to estimate the frequency in running jobs.

The grader also rejected both historical decisions. The old clarification
was given a subject and its original message to satisfy the current schema.
It failed for choosing clarification, and the original independent assessment
failed for reporting a blocker. The offline fixtures check the scoring rules.
Only the live exercise samples model behavior.

## After separating the assignment and the owner's proposal

All six live cases passed. A second run of the three reviewer cases passed
again. Both times the reviewer accepted the prepared commit with its own
receipt, required the explicitly pinned revision and rejected checks that
covered only the earlier commit. The owner chose a fresh review, kept the
release hold and asked only for the explicit exception or reserved delivery
decision in the two controls. These simulations make no changes to running jobs.

All three native prompt assertions failed before the change and passed after
it. The 55 offline selection cases, 49 Adaptive4 unit tests, validation of 14
Adaptive4 suites, workflow timeout checks and repository build checks passed.
