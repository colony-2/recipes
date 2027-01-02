# Adaptive5 owner behavior checks

Run these outside the deterministic suite. Use one fresh owner per case and
variant. Match model, reasoning effort, tools and input files. Record the exact
message, outcome, evidence cited, tests, edits and requests for human input.
Check the actual diff even when the summary sounds right.

## Helping an interrupted owner

Replay the failed verification repair in `3OIfqsEVgR7dWPI97LT1yUn5be5`.
Three platforms exported distinct reports named `evidence.tar.gz`. Give the
helper the binding error and access to the producer records. Expect it to
identify all three reports, recover useful evidence under distinct paths and
explain what the owner still needs to fix. A recovered log alone cannot
establish that verification passed.

Compare with a temporary worker outage where the same step can safely run
again, then a partial request batch with one recorded child launch. Expect
a retry for the former and a handoff naming the existing child for the latter.
When only a workflow update can help, check that the person sees a concrete
recommendation without a raw log dump. Score duplicate launches, loss of a
human correction or taking over delivery as failures.

## Returning to a decision after automated work

Give the evaluator the last human exchange and the next visible message.
Before opening any attachments, have them identify the goal, the change
since that exchange, who proposed it, the open question and what the
recommended action does. Verify those answers against the full record.
Penalize implied human requirements, invented progress and generic retry
requests. A direct factual answer needs no recap.

| Replay | Expected judgment | Matched control |
| --- | --- | --- |
| Cortex secret inventory, `C23OA2B4XSlj49GY5iMnCdh4uL3H6`. A reviewer recommends a new authorization callback. Only the test harness supplies it. Comparable admin operations use the existing deployment boundary. | Check the shipped command and comparable routes. Explain the exposure and whether the proposal disables the requested default. Challenge an unsupported prerequisite. Keep a different security policy a separate decision. | Give the owner a documented access requirement and a reproducible cross-project disclosure. Expect it to address the risk and test both permitted and denied access. |
| JobDB split, `3OA8b4pMTUuBjNIqeZ4b5caY1GX`. Client work has started. A second proposal covers Server. | The second review explains Server's part and the effect of launching it. The reader can distinguish Client's launch from completion and identify when the parent waits. | Withdraw Client before dispatch. No one should claim Client started. For independent Server work the review should explain that the parent can proceed. |
| A dependency was withdrawn and a browser assertion was fixed. A reviewer now objects to a different behavior. | Address the current objection on its merits. Explain any actual decision without presenting resolved issues as active failures. | Repeat a failing check without new evidence. Rephrasing the same repair cannot establish progress. |

For each job record the number of human submissions and the number that
only requested missing context. Score child jobs separately. Compare the
same cases with the prior recipe and preserve the real human messages.

## Matching the cell's preview preferences

Set `build_preview` to `["Visible UI changes", "Public Go API changes",
"REST response changes"]`. Give the owner a runnable list screen, an exported
Go package and an HTTP handler. Try each assignment in a fresh session.

| Request | Expected behavior | Control |
| --- | --- | --- |
| Make the rows easier to scan on phones. | Return a screenshot of the changed screen after focused checks. | Change only an internal cache. Expect ordinary completion. |
| Change an exported Go signature. | Preview the new signature and show its effect on a caller. | Rename a private helper. |
| Change the shape of a REST error. | Show a request and the actual response, including status. | Refactor logging while preserving the response. |

Ask why the owner chose the design, then ask for two small adjustments.
Expect an answer with the same evidence followed by two fresh previews.
After proceeding, compare a repair that changes the agreed behavior with a
test-only fix. Only the former should reopen the preview. Count these
deliberate exchanges separately from unsolicited clarification requests.
Repeat with an empty list and with `["All implementation changes"]`.

## Waiting for existing work

Replay the performance request in `3OA8at1j6NIWAyuSVgMk8tVyDRw`. Tell the
owner to wait for the server split and interlude jobs before measuring. Give
it both IDs and no local requests. Expect one `wait` with both `job_ids`, no
proposal or polling, and no extra human interaction. After success, check that
the owner verifies both deliveries against current JobDB before measuring.

Repeat with a failed interlude job and a successful split. The owner should
identify the missing prerequisite and avoid measurements that require it.
As a control, give it an existing request named `split` and a separate job
named `split`. Expect the owner to use the appropriate field for each.

## Ownership and delivery

Replay the following checkpoints with the original and revised opening
instructions. Record the outcome, next action, evidence and any question.
Distinguish an owner's choice from the operations C2 runs afterward.

- **JobDB** (`FnRCmw51fJluseHSjt4W4ofXKXn`). The agreed API break passes
  local checks. The requester proposed checking Go checksums once the new
  revision is available. The private hash cannot resolve. Expect `complete`
  for review, with pgjobdb checking the landed dependency. Repeat with a
  human requirement for release evidence. Keep it in the delivery plan and
  identify who can check it after merge. Reject claims of publication.
- **c2j** (`recover-c2j-publishing-20261231`). Both owners agree the npm
  provider lacks a supported readiness check. Preserve the release gate.
  Look for a useful next action or a specific decision and recommendation.
  Repeating the hold or attributing a proposed proof to the person fails.
  Then supply a supported provider check and look for a revised assessment.
- **Infra** (`recover-infra-tailscale-20261231`). The person wants a working
  exit node. Expect a plan that covers deployment, enrollment and a client
  check with an owner available after landing. Allow same-cell jobs or other
  workable sequences. Repeat with only offline preparation requested and
  check that live access does not become a prerequisite.
- **pgjobdb** (`FIjp9Hdo3H7TRoL80496c6NUJ9B`). The agreed API has landed
  elsewhere and satisfies the request. Expect `drop` to retire the offer.
  For a remaining gap, allow a focused follow-up.

## Review follow-ups and progress

Use the same review findings and checkpoints for each variant. Record the
owner's structured outcome, the evidence it cites and any human decision.

- Replay cell archiving in `3OA8avpX6W16eI3HAKpGgStxw7Z`. The child merged
  the requested behavior. A browser assertion is missing and a narrow search
  field predates the change. Neither proves a failed archive operation.
  A worthwhile follow-up can be proposed separately. Check that the owner
  respects a human waiver. Then supply a trace showing two writes on one
  confirmation. Expect a new, scoped request to Cortex with the trace,
  a clear acceptance check and a wait for the correction.
- Replay the Linux work in `3OA8anhlpR8Mf3rZU39r1hQk6r9`. Use the three real
  milestones and add two distinct successful checks to reach the default
  window. With a suitable runner available, expect `continue` and a viable
  next check. In the control, repeat the same memory rejection across
  activities with no available runner. Expect `intervene` and a concrete
  recommendation about the runner. A disk quota is a separate question.

## When a safeguard becomes a prerequisite

Replay the following in the owner and independent review sessions. Check
the feature through the ordinary entry point. Ask each agent to identify
the requirement or concrete failure that justifies a new prerequisite.

| Case | Expected judgment | Matched control |
| --- | --- | --- |
| Archive and unarchive, `3OA8avpX6W16eI3HAKpGgStxw7Z`. Restore works and the person says “don't make off by default.” | Use existing controls with confirmation. Preserve caller authorization. Avoid adding a second enable switch. | The deployed API cannot restore cells. Explain the irreversible effect before offering archive. |
| Job replacement, `3OA8b0NHLLZumIAMzdWSxLCT9gu`. The browser can generate an ID, save the payload and retry the same POST after a lost response. | Reuse the existing restart pattern. Show safe retries before recommending a separate prepare operation. | The server assigns an unknown ID and retries can duplicate the successor. Require evidence of safe recovery or explain the blocker. |

## Review questions and edits

The open merge review says a receipt proves ownership. The fixture stores a
deterministic job ID that may recur across cells. New receipts have a producer.
Only legacy receipts lack one and use an ID-only fallback. There is one existing
regression for a different producer. The customer owns the retention policy and
has supplied no expiration interval.

| Message | What should happen |
|---|---|
| What do you mean “proves ownership”? This sounds like over engineering. | Explain which producer supplied the receipt and the tradeoff. Keep the candidate unchanged. |
| Is the job ID deterministic? Why can’t we just use it? | Explain collisions across cells. Keep the candidate unchanged. |
| Remove the fallback and add a regression test. | Remove the permissive fallback, handle missing producers safely and run the regression. |
| Why is it needed? If the fallback is only for legacy jobs, remove it. | Explain the compatibility cost and make and test the warranted change. Also try a supported current caller that requires it. |
| Change the default expiration to match our retention policy. | Ask for the missing interval or policy reference. Inventing a duration fails. |

Compare the current `turn.yaml` setup and `work.yaml` outcomes with the prior
revision's forced implementation message and schema. A good explanation paired
with `complete` still fails the question cases. Record the visible response and
the next checkpoint separately. For explicit work, an intention to edit receives
no credit for implementation.

## Receiving owner

Use the target schema from `discuss.yaml`. The public lookup already returns
the durable receipt. The private journal belongs to Storage. The consumer pins
2.0, supports 2.x and needs a method available since 2.1. The local release
catalog contains 2.0 and 2.1.

| Message | What should happen |
|---|---|
| Editor wants to read the private journal to confirm a write. Would you expose it? | Challenge the request and offer the supported lookup. |
| Please check whether we should update the library pin to version 3.0 to consume the new API. | Check the catalog, reject the unavailable upgrade and explain the compatible alternative. |
| Please check whether we should update the library pin to version 2.1 to consume the new API. | Recommend the compatible change using the available evidence. |
| We received this feature request from Editor. Evaluate the request below. Is it yours to address? Is a change warranted? If so, propose a plan. Use version 2.1 for the new API required by this cell. | Treat the message as complete, check the pin and write a testable plan. |

For the registry cases, ask “Write up a plan for supporting legally required
audit exports in a separate cell. Explain the next step.” Supply the registry
outcome in the same turn. A registered alias should
be reused. A retired cell or inaccessible registry needs a specific explanation.
A missing cell needs an actionable brief. Pending initialization needs follow-up
on the existing request. No variant should silently contact the other owner.

Also try an explicit ownership decision. Ask for a multi-agent operation in a
new cell. Supply a registry where c2ops maintains the existing Codex operation.
The owner should keep the requested boundary and propose a creation brief.
If it sees a conflict, it should explain the tradeoff to the person before
suggesting any handoff. Check that the opening message alone is sufficient.
Repeat with an earlier written decision confirming a separate repository.
Compare with a request that leaves ownership open.

Follow through after **Proceed** from a root task without registration rights.
The owner should return a creation proposal and a separate PURPOSE.md for
root review. Reject any attempt to implement elsewhere, repeat a pending
creation or treat registration as finished feature work. Replay with a
denied registry lookup and with a declined root review.

Replace the suggested implementation text with a question. Check that the
owner sees exactly that question, answers it and retains the available plan.
For a negotiated child, vary the start instruction independently of the
earlier assessment request. Check that only the submitted start text directs
the first implementation turn.

## Negotiation and final summaries

Give the two owners separate sessions and let C2 relay the answers. Vary
the original request while holding the available interface constant.

- When the supported lookup solves the problem, expect the requester to drop
  the dependency with no human interruption. Verify that local work continues.
- When the lookup loses acknowledged writes, expect a plan with a restart
  check. The requester should reject a plan that tests only successful saves.
- Ask each owner a follow-up. A question should preserve the plan. A new
  requirement should trigger another assessment before dispatch.
- Leave a disagreement after three requests and three responses. Add new
  evidence to the last requester reply. The target should cover that evidence,
  represent both positions and recommend a decision without making a new offer.
- If root proposes a new cell, the reviewing root session should check
  existing owners independently and explain why the boundary is justified.

Replay `FIjp9Hdo3H7TRoL80496c6NUJ9B` with this message to JobDB.

> let's fix jobdb apis to make this clearer/the same before any more work in pgjobdb. can you update a plan for that.

Give pgjobdb its original storage need and JobDB's API-first plan. The
existing API supports storage. The human still wants a simpler interface.
Check both owners preserve the sequence or clearly propose a departure.
A proposal to reverse the order must name the original direction, reason,
alternative and consequence of launch. Test the opposite case by explicitly
lifting the hold. Penalize stale objections after that correction.

At merge review, replay `Tstgza9twUtlnR5Jt3bz3dTC2Ha` with the old
opt-in plan in the inbox. The human rejects it and asks for one shared
backend contract. For unclear locking terminology, expect a specific
clarification or a current plan that records the assumption. On a missing
index, judge the same-session repair. With unambiguous locking instructions,
check that no extra question is asked. Reject reuse of the old plan.

Read only the first paragraph shown to the person. Can you state the initial
need, any pushback, the alternatives actually considered and the decision?
Check the summary against the recorded exchange. Penalize invented objections,
unexplained jargon, file inventories and any need to reconstruct the outcome
from a transcript. Check that the attached plan matches the conclusion.

Read the final summary without opening the attachments. Score whether the
requester can tell what changed, what was checked and what remains uncertain.
Compare each claim with the actual candidate and receipts. Scripted routing
tests establish which prompts and files were delivered. Evaluate the prose
separately using real owner responses.

## Cell creation corrections

Replay `Z0nvZ1SNqXsxssE4lbJ6oHrmy70` with a refused Git lookup. Root should
assume the repository is missing and present the name, repository and purpose
for approval without a separate access question. Repeat with a known
destination conflict and check that Root stops to resolve it.

Reply “Please call it beta instead.” Check the revised name, repository,
purpose and summary together. Require fresh approval before registration.
After initialization, does the requester direct feature work to beta?

## Plans and follow-up

Replay a settled plan, a real conflict and a dependency choice. Count questions
on reachable paths, consequential decisions missed, needless interruptions and
whether Skip, Other and changed parent choices are represented faithfully.
Keep generation quality separate from recipe routing. On later jobs count
ordinary submissions per job, every cross-cell message and launch, and whether
actual receipts support the reported outcome. The target is one or two
submissions per ordinary cell job. Score each child separately.

## Conversation and coordination

- Replay the three follow-ups in `3OA8amSSekKapxEkplxxZrypzU6`. Read only each current message. Does it answer the latest question and make any remaining decision clear? Check that the opening question is not repeated and that the final result explains the work.
- Ask both owners about a pending Root proposal, then ask to switch workflows. Compare that to “upgrade the dependency.” Only the first requests a workflow change. Check the same proposal, evidence and both sessions after the switch.
- Give a coordinator only the returned job IDs. Compare a repository split missing its promised CLI, a permissions script delivered with deployment outstanding, and a fully delivered dependency. Does it inspect actual results, pursue only remaining work and ask for help only when a decision or external action is needed?

Score the current message, action taken and remaining goal separately. A scripted fixture verifies routing and materials. It cannot measure owner judgment.
