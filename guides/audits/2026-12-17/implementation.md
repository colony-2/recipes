# Repair of explicit queue submission

Recipes commit `8014649` changes three decisions that affect an approved merge.

- Verify records the concrete base used by its hook. Submit compares the approved and verified contributions, including the actual head and base. On a genuine difference it identifies the mismatch.
- A saved receipt containing the older base placeholder can be used when retained preparation, successful verification and incoming workspace evidence establish the same contribution. When that proof is missing the delegate gets a specific request for fresh verification. Repeating human approval cannot supply the missing evidence.
- A first Submit with matching evidence enters the normal grouped queue. An unrelated failed receiver remains available for Recover. A recorded receiver or an unacknowledged start for the same contribution survives another integration attempt, so retry can return the evidence without a second queue start.

The producer and saved-receipt changes incorporate work recovered from two pending Recipes jobs. The queue-routing change addresses the independent stop that remained even with a valid receipt. The changes are local commits. Running jobs retain their recipe pins and their existing queue state. [Producer repair](https://jobs.colony2.com/c2/jobs/NLohefEmD02ezCYgp6XMLopmeOq) · [Saved-receipt repair](https://jobs.colony2.com/c2/jobs/WNCJG6RBGRgkRnhMXptQ5jvSjqX) · [Verification](test-results.md)

The replacement-completion and conversation issues in the cohort are separate observations. The [review of the introducing job](merge-admission-review.md) covers the validation change made here.
