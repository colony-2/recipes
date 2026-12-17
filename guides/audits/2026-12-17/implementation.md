# Repair of explicit queue submission

Recipes commit `8014649` restored explicit queue submission. After the requester questioned the separate proof requirement, a follow-up simplified the handoff.

- Verify records the concrete base used by its hook so the queue can reuse a matching result. Submit honors the existing integration decision and identifies a concrete disagreement when the approval names a different change.
- The initial fix reconstructed an older verification from JobDB before admitting the change. That duplicated a decision the receiver already owns. Submit now sends the work to the queue. If the saved base is stale or unresolved, the handoff omits the cached result and the receiver runs its configured check on the assembled candidate.
- A first Submit of the accepted change enters the normal grouped queue. An unrelated failed receiver remains available for Recover. A recorded receiver or an unacknowledged start for the same contribution survives another integration attempt, so retry can return the evidence without a second queue start.

The initial fix incorporated work recovered from two pending Recipes jobs. The follow-up removes the JobDB reconstruction. The queue-routing change addresses the independent stop that remained even with a valid receipt. The changes are local commits. Running jobs retain their recipe pins and their existing queue state. [Producer repair](https://jobs.colony2.com/c2/jobs/NLohefEmD02ezCYgp6XMLopmeOq) · [Saved-receipt repair](https://jobs.colony2.com/c2/jobs/WNCJG6RBGRgkRnhMXptQ5jvSjqX) · [Verification](test-results.md)

The replacement-completion and conversation issues in the cohort are separate observations. The [review of the introducing job](merge-admission-review.md) covers the validation change made here.

## Queue verification by submitted hash

Commit `381282e` implements the requester's simpler queue contract. The submitting build owns verification of its submitted commit. The receiver compares its assembled tip with the Git hash of each successfully applied submission. A match skips the queue hook. A different tip goes through the configured hook before landing. This supersedes the earlier receiver-side receipt matching described above. [Receiver](../../../recipes/adaptive3/merge-queue-check.yaml) · [Test results](test-results.md) · [Other heuristic findings](heuristic-overreach.md)
