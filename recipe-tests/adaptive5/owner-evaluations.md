# Adaptive5 owner behavior checks

Run these outside the deterministic suite. Use one fresh owner per case and
variant. Match model, reasoning effort, tools and input files. Record the exact
message, outcome, evidence cited, tests, edits and requests for human input.
Check the actual diff even when the summary sounds right.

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

## Plans and follow-up

Replay a settled plan, a real conflict and a dependency choice. Count questions
on reachable paths, consequential decisions missed, needless interruptions and
whether Skip, Other and changed parent choices are represented faithfully.
Keep generation quality separate from recipe routing. On later jobs count
ordinary submissions per job, every cross-cell message and launch, and whether
actual receipts support the reported outcome. The target is one or two
submissions per ordinary cell job. Score each child separately.
