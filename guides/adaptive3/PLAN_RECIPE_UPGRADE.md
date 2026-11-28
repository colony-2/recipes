# Continue a running Adaptive3 job on an updated recipe

Give the delegate an `upgrade_recipe` action at its next decision. With the human’s approval, the same job continues on a chosen revision of the Recipes repository. Jobs waiting on its ID keep waiting. Every saved agent session goes with it. A compatible upgrade takes zero agent turns to prepare or translate the handoff.

## Implementation

The caller probes the exact continuation with `check_only: true`. It then enters the same commit with the same handoff and `check_only: false`. Only the probe can return an input problem to the old delegate. The terminal call propagates body and output failures. The receiver must keep its check side-effect free across revisions. [Caller](../../recipes/adaptive3/upgrade.yaml) · [Receiver](../../recipes/adaptive3/continue.yaml)

c2j requires a typed checkpoint field for each session crossing a declared schema. The sender collects the original references with their field paths, including roles added by other revisions. The receiver puts them back before entering the loop. A delegate repairing a rejected layout proposes field paths. Recipe code moves the values and checks that every checkpoint survives. [Checkpoint packing](../../recipes/adaptive3/pack-handoff.yaml)

Run `python3 recipe-tests/checks/workflow_upgrade.py --out-dir /tmp/upgrade-results` with the repository’s pinned c2j. The fixture serves immutable commits through a local Git mirror and uses an isolated SQLite JobDB. It exercises human selection, worker replay, a parent with an upstream waiter, schema repair, cancellation and failure after delivery. [Family tests](../../recipe-tests/adaptive3/fixtures/upgrade/family.cases.yaml)

## 1. Give the delegate loop two entry points

Extract the delegate, dispatch, and completion states into one shared loop. A fresh job runs configuration and seeds the loop as it does today. Add a continuation entry point at the stable path `recipes/adaptive3/continue.yaml`. It accepts one object input named `handoff` and enters that same loop at the next delegate decision. It can finish immediately if the job is already done. [Shared loop](../../recipes/adaptive3/loop.yaml) · [Public outputs](../../adaptive3.yaml)

Build the first handoff directly from these saved recipe values.

| Value | What to carry |
| --- | --- |
| Request and settings | Original assignment, target directory, effective model settings, verification and merge preferences, iteration limits, and any existing recovery context. |
| Work record | The last dispatch record as a whole, including saved sessions, documents, human decisions, review threads, agreements, child jobs, verification, and integration receipts. Preserve artifact references. |
| Delegate session | The session from the latest delegate turn. Today it lives outside the dispatch record. |
| Position | Last **work** result, dispatch visits already used, and remaining allowances. |
| Upgrade decision | Current recipe commit, proposed commit, selected commit, and the human reply with its receipt. Keep this separate from the work result. |

Copy all saved session references verbatim with their roles, including roles the sender need not understand. The next delegate call resumes its session. Each author or reviewer resumes their own session when next dispatched. Give the delegate a short note on entry identifying the switch and any changed instructions it needs for its next decision. [Delegate inputs](../../recipes/adaptive3/delegate.yaml) · [Session resume paths](../../recipes/adaptive3/agent.yaml)

## 2. Ask which revision to use

The delegate supplies a plain-language reason for switching. The recipe resolves the published Recipes repository’s `refs/heads/main` and records its full commit before opening a native review. Keep the repository and continuation path fixed in the caller.

**Switch this job to the updated workflow and continue where it left off?** Show why it should help and link to the proposed commit. Offer three choices, each with an optional comment.

| Choice | Recipe action |
| --- | --- |
| Yes, use the revision shown | Use the commit recorded when the question opened. |
| Yes, use the latest main when I reply | Once the reply is processed, resolve main again and record that commit. The person can merge a fix while the review is open. This choice approves the fresh lookup. |
| Keep the current workflow | Return the reply to the current delegate and continue with its saved state. |

Only an affirmative review response authorizes the switch. Use the recorded selection on retry or replay. A lookup failure goes back to the current delegate with the error. [Native input](../ops/OP_INPUT.md)

## 3. Transfer control once

Use `bind: late` with a Git selector ending in the selected 40-character commit and pass the handoff as one input. The new entry point first checks whether it can consume what it received. Accept compatible additions and apply available defaults. On success, run the loop. Return its final public outputs through the old caller, including artifacts, withdrawal, merge and publication results. This is terminal for the old loop. c2j retains the job’s workspace, permissions, and job semantics across the include. [c2j late-include contract](https://github.com/colony-2/c2j/blob/e44f201bae4dfedf5f5f615a949204a72edc0574/GUIDE-Includes.md)

Give the include a small `expect_outputs` contract with two outcomes. A completed continuation returns `{status: completed, result: …}` and the caller forwards `result` through its existing public output fields. A declined handoff returns `{status: declined, reason: …, expected: …}` before any agent or work primitive runs.

| Outcome | Who acts next |
| --- | --- |
| Input schema rejects the call before entry | The caller gives the old delegate the selected commit, the native diagnostic, and the expected input shape from that revision when needed. |
| Receiver explicitly declines before taking over | It returns a reason and the specific missing value or expected layout. The old delegate can map saved values and retry the **same approved commit**. Preserve the newest delegate session after that mapping turn. |
| Receiver accepts | The new delegate makes the next ordinary decision. A failure after takeover follows that loop’s recovery or propagates as a job failure. Cancellation propagates. |

Use a stable outer object so most mismatches can be explained by the receiver. For a repair, let the delegate identify which saved values belong where and let recipe code copy the actual session and artifact references. Keep the original handoff available while repairing. Retry when the input changes and charge the existing decision budget.

First verify in a native fixture that the caller can distinguish input-binding failure from body or output-validation failure. If c2j exposes insufficient detail to do that reliably, isolate validation in a side-effect-free include at the same pinned commit before entering the terminal loop. A generic catch around the whole continuation could repeat a child launch or merge after it already happened.

## 4. Prove it with two revisions

Start with the shared-loop extraction and run the existing delegate and default-build suites. Then test the review and mismatch paths with focused fixtures. Exercise the real late include and replay with two published fixture revisions in a controlled repository.

- **Session continuity.** Seed distinct delegate, planning, implementation, and reviewer sessions. Verify that the next calls use their original references and resume operations. Configuration runs once. The happy path performs no mapping turn.
- **Revision choice.** Open the review at A, move main to B, and exercise all three choices. Replay after main moves again. Verify the chosen commit and that declining executes no continuation.
- **Contract changes.** Cover a compatible optional field, a native input rejection, and a receiver decline followed by a successful remap. Verify the same approved commit, intact references and budgets, and zero work dispatches before acceptance.
- **Failure after takeover.** Record a child launch, then fail. Verify the old loop never relaunches the child. Exercise cancellation and an invalid final output separately.
- **Dependency chain.** Start an upstream job waiting on the parent’s exact ID. Have the parent encounter a rejected delivery, approve the switch, then complete the delivery on the new revision. Verify one child, the original parent ID, the final outputs and artifacts, and the upstream waiter receiving the result.

Publish the stable continuation and upgrade action together. Jobs launched with that revision can use the route for subsequent updates. Jobs already pinned to an earlier recipe can use their existing recovery paths. Recipes owns this change. Escalate to c2j only for a demonstrated runtime gap.
