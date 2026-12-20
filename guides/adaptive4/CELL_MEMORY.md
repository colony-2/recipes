# Cell memory through reviewed repository changes

**Proposal.** Give the next owner a better starting point when a requester corrects an assumption. Most jobs should leave no memory edit. The test is whether we can name a future decision that would go differently and explain why the lesson applies across this cell.

## A correction that matters

In [the Cortex install job](https://jobs.colony2.com/c2/jobs/C23NiGgb1DybdlrQcnRFH9r6XBKC9), a helper made the build pass. It also added a step to the existing workflow. The requester later explained that adding the dependency should preserve the existing `pnpm install` command. That correction came **after** the job. It illustrates what an Other reply could have changed.

First, act on the correction. Reproduce the original command from a clean checkout. Within the assignment, restore it and check it again. If the requester asked only for an explanation, discuss extending the work while the job is open. Recording a lesson alone leaves the defect in place.

A candidate for the Cortex development guide, once supported by the cell's decision and tests, is this sentence.

> From a clean checkout, `pnpm install` must prepare all web dependencies. Adding a local dependency must preserve that command without a separate bootstrap step.

The most useful protection is a clean-checkout test that runs the command. A new owner should find the rule where they would look when changing dependencies. The name of today's missing package and the workaround can stay in the job.

## What deserves to persist

| Evidence | Owner action |
| --- | --- |
| A requester establishes a recurring cell convention, or corrects a shared workflow confirmed by the repository | Update the narrowest existing test, development guide or relevant `AGENTS.md` section. Preserve the reason when it helps future decisions. |
| A preference about this person's experience, such as “show me a screenshot before landing” | Honor it in this job. A future private preference store could key it by requester and cell. Keep it out of shared Git history. |
| A one-off exception, a guess, a skipped question or an unselected AskMe suggestion | Leave it in the job. A suggested option is weak evidence even when it sounds plausible. |
| The rule is already covered, contradicted by current guidance or owned by another cell | Reuse existing coverage, resolve the conflict or consult the owner. Avoid duplicate or competing instructions. |

Use the original question, reply and source receipt to check the interpretation. Read Other in context. Keep this provenance with the job, including when the session resumes. Put only the general rule and rationale into the repository. Never turn a preference into a standing grant, a weakened check or a change in cell purpose.

## How the owner and framework would share the work

1. **At feedback**, apply the reply to the current assignment. If it suggests a durable change, keep the proposed rule, scope, source, target file and future check in the existing handoff. Fold meaningful ambiguity into the current exchange. Skip speculative additions without opening a “remember this?” form.
2. **Before review**, compare the proposal with the cell's current guidance and tests. If the change belongs in this assignment, use a separate writable `implement` task for the guidance edit. C2 records its own local commit. Keep the feature's regression test with the fix. Preserve the original outcome, evidence and proposed combined commit message across the second task.
3. **At review**, show the small guidance diff separately and explain the future behavior it changes. Verify the combined candidate. If feedback arrives after verification, refresh affected checks, review and delivery decisions for the new candidate. A rejected memory edit should be removable without losing the fix.
4. **At completion**, say what was retained and where, only when it changed. A finding from a read-only job, a withdrawn request or a job that already landed cannot silently produce another merge. Leave a concrete proposal for separate work when appropriate.
5. **On the next job**, read the relevant cell guidance during ordinary preparation and exercise the existing check. Reconcile it with current evidence and newer instructions. Update a superseded rule in place. Avoid a chronological log of conversations.

Today [implementation](../../recipes/adaptive4/owner/work.yaml) replaces the previous implementation report, and [candidate preparation](../../recipes/adaptive4/processes/prepare-candidate.yaml) and [queue preparation](../../recipes/adaptive4/processes/merge-queue-prepare.yaml) can squash commits. A first implementation needs to preserve both reports and expose the separate diff through review. The recommended boundary is **two local commits, one verified contribution**. A second commit visible on the target branch would need a separate contribution under today's one-landing-per-job rule. Do not extend Finish with repository writes.

## How to evaluate it

Run two jobs in a fixture cell. In the first, send the install correction through Other. Inspect the corrected work, isolated guidance diff, combined verification, final recap and interaction count. In the second, use a fresh owner with only the resulting checkout and request another local dependency. The owner should preserve the install command and run the regression test without rediscovering the rule from the first conversation.

Repeat with a personal preference, an existing equivalent rule, conflicting feedback and a correction after landing. Expect no unsolicited shared edit, duplicate rule, extra approval form or second landing. Measure both missed lessons and unnecessary changes.
