# Refine for Adaptive3

> **Earlier proposal.** The [Work, Engage, Lifecycle plan](PLAN_INCREMENTAL_ALIGNMENT.md) updates the ownership, approval and rollout decisions below. Use this document for interview design and examples. The new plan gives one owner responsibility for alignment throughout a job.

**Proposal · 18 December 2026 · Opt in per build**

Give the requester a series of concrete choices while the plan can still change. When the work comes back, show what they can now do and ask about the parts they need to judge. **A person should be able to steer the entire job without opening a document.** Keep the plan, checks, evidence and an annotated review available on demand.

I recommend extending Adaptive3’s existing interview in two ways. Let the client walk a prepared set of conditional questions in one sitting. Let the author responsible for the work use the answers directly. Keep the delegate responsible for deciding when another human turn is worthwhile and what the requester has authorized.

The most important design choice is what happens **after** the questions. “Send my answers” should put the planner back to work. When permission is due, show the consequences in a few lines and offer the actual decision. Nobody should need to proofread an agent’s interpretation of their answers to find out what will happen.

[Example](#what-one-job-could-feel-like) · [Askme walkthrough](#what-askme-actually-does) · [Options](#approaches-worth-considering) · [Recommendation](#recommended-design) · [Pilot](#how-i-would-pilot-it)

## What one job could feel like

Suppose someone asks for better control over mobile notifications. They already use quiet hours ending at 8 am and want to see the result before it ships.

| Moment | What the person sees | What Adaptive3 does |
| --- | --- | --- |
| Direction | “When should alerts arrive?” **Right away** · **Daily digest** · **End of week** · **Other** | The author has checked which choices are feasible. The delegate has reviewed the questions, including the alternatives to the author’s preferred design. |
| Same sitting | After **Right away**, “Where should they appear?” After **Push**, “Should push alerts pause overnight?” | The client already has these branches. Digest scheduling never appears. |
| Unexpected answer | **Other → Let me type** → “Wake me for outages and critical security alerts. Everything else can wait until morning.” | Save the words against the quiet-hours question. Leave affected details open. Continue with independent choices or let the person finish. |
| Between sittings | “Your answers are saved. We’ll check which alerts can wake you.” | The planner discovers that only service outages have a reliable severity tag. It checks the implementation or consults the owner before putting any further choice to the requester. |
| Follow-up, if necessary | “We can’t separate critical security alerts from routine ones yet. Which alerts should wake you?” **Outages and all security alerts** · **Only outages** · **Wait to launch until we can tell** | Explain the cost of each option. Carry forward the delivery choice. If the author finds a reliable way to identify critical alerts, skip this turn. |
| Plan decision | “Outages will wake you. Other alerts, including security notices, will wait until 8 am local time. You can change quiet hours. This release covers mobile only.” **Change this** · **Build and show me** · **Build and finish if checks pass** · *View details* | The planner updates the behavior and checks. The assessor checks the full plan and the accuracy of this short account before the decision appears. |
| Result, when requested | Show the actual phone screen. “Can you tell which alerts will still wake you?” **Yes** · **The exception is unclear** · **I need to try it** · **Other** | The second answer opens a targeted follow-up. The third calls for an interactive example or an honest statement of what can be demonstrated. |
| After a correction | “The exception now sits beside the quiet-hours switch. Outage alerts still arrive immediately in the overnight test.” Show the updated screen. **Request changes** · **Accept and merge** · *View checks* | Recheck the changed candidate. Only explicit acceptance of the current result, or applicable prior completion authority, permits landing. |

Here the person chose **Only outages** after learning why the initial request was difficult. Had the author introduced the 8 am cutoff or excluded a requested platform, the delegate would need to surface that change **before** asking to build. A short summary can hide a scope cut as easily as a long document can.

## What Askme actually does

I reviewed [Askme at c240bf1][ask] and exercised its scripted application and exported packet code. The [integration overview][overview] describes the intended workflow. Three different things in this checkout matter for an integration — the standalone application, the question generator, and the client packages. They provide different parts of the experience.

### One question at a time

The standalone app asks about a situation the person recognizes. A card has one decision and two or three substantive alternatives. The [generation instructions][prompt] treat even confident recommendations as hypotheses. The app can record which option matched the proposal internally without preselecting it or marking it as preferred. A useful question can challenge the entire direction.

<details>
<summary>See the same question before and after choosing Other in the Askme demo</summary>

<img src="results/refine/question-mobile.png" width="280" alt="A phone shows one question about archiving a cell, with choices to stop new jobs, pause all jobs, keep jobs running or choose Other.">
<img src="results/refine/rejection-mobile.png" width="280" alt="The archiving question stays visible. The choices now let the person type, flag a missing option, reject the framing or say they don't care.">

Captured in Chromium at a 390 × 844 mobile viewport using Askme’s scripted practice session.

</details>

- On desktop, click, use arrow keys or drag toward an answer. On mobile, tap or pull an edge inward. A short tentative pull can be cancelled. Keep visible buttons and keyboard support even if gestures are the preferred shortcut.
- **Other** keeps the question in place. The second choice distinguishes a bad premise, a missing option, an answer in the person’s own words and indifference. Opening Other records nothing. Choosing a reason or saving text commits one answer. The data model also understands uncertainty and inapplicability. Those are absent from the board’s four standard reasons.
- Back and Forward review saved answers, including typed replies. Repeating the same choice keeps the forward path. Changing it replaces that path. A deeper rewind can restore an earlier boundary, retire later answers and cancel generation. Old cards cannot submit into that restored state.
- A person can finish early. **Finish session** saves pending typed text and submits the round. An unfinished Other screen supplies no answer. The person can leave while assessment runs. Running out of cards never triggers a model call or grants permission.

In the standalone app, selection and saving use the application server. “No model wait between answers” still allows a network round trip. A C2 client can do selection locally and save drafts separately. It should say which answers have actually been saved.

### Building the questions and deciding which to ask

There are two traversals. **Generation explores possibilities. Participation follows actual answers.** Generating a question early, or spending many calls on its descendants, gives it no claim on the person’s attention.

1. **Freeze the context.** The [standalone engine][engine] snapshots sources, addenda, earlier questions and answers, and planner exchanges. Preparation looks across topics for consequential recommendations, alternatives, assumptions and exclusions. It can produce up to 12 initial questions, including conditional ones.
2. **Explore possible answers.** Prefer shallow paths, then higher priority. For a substantive option, extend the parent’s history with a hypothetical selection and ask for up to eight useful follow-ups. Zero is valid. Siblings share the parent history and never inherit each other’s guesses. The app runs one child first to encourage cache reuse, then can run siblings concurrently. Saved history allows retries. Provider cache savings are uncertain.
3. **Check the bank.** After outstanding branches finish, audit for missing decisions, leading language, repeats and dependency errors. Add or retire questions and freeze a versioned package. The standalone defaults of depth 3, target 64 and cap 256 describe speculative preparation. Nobody is expected to answer 64 questions.
4. **Find eligible cards.** All prerequisites must match active answers. Exclude disabled, answered and already settled issues unless explicitly reopened. A rejected framing or unexpected text can invalidate assumptions behind nearby questions. For a `none_fit` answer the app sets aside other same-topic questions except explicit dependents, leaving independent topics available.
5. **Choose the next useful card.** The [standalone scoring policy][rounds] starts with four times priority, adds two for continuity, one for a previously untouched topic, and two for direction or one for a tradeoff. A high-value branch can go deep. Optional detail yields to important unrelated choices. By default, three “don’t care” answers making up at least 60% of a topic hide lower-priority questions there until details are requested.
6. **Assess actual feedback.** Progress groups eligible cards by issue and counts unresolved important choices. It is provisional and can change as branches open. Submission freezes the feedback. Assessment produces an addendum and chooses sufficient clarity, another important round, or planner input. An open blocking planner question forces the planner route. New evidence can reopen a choice with a reason. A concrete replacement supersedes dependent answers while preserving history.

An empty route says only that the package has no next eligible question. The generator may have missed the most important topic. The person may also have rejected the premise of every remaining branch. Both cases need judgment before work continues.

### What ships in the reusable pieces

| Piece | Can reuse | Still needed in C2 |
| --- | --- | --- |
| [`ops/question-set`][op] | One invocation turns named Markdown into `InterviewPacketV1`. It prepares, expands sequentially, tries an audit and reports exploration limits. No Askme server required. | Context selection, previous feedback, review of the questions, collection, assessment and subsequent rounds. The op has no standalone session memory. |
| [`@askme/interview-card`][card] | Basic accessible answer buttons plus separate [navigation helpers][nav] that validate versions, follow prerequisites and prune unreachable replies while preserving independent answers. | Other controls, saving, history of retired answers, progress and submission. Helpers follow packet order. They do not implement the app’s ranking or topic deferral. |
| [`@askme/practice-board`][board] | Standalone desktop and mobile interaction, gestures, Other, typing and navigation callbacks. Closest match for the experience people liked. | The host selects the question, maps events to answers, guards late saves, manages history and finishes the round. There is no built-in screenshot slot. |
| [Standalone app][ask] | A working reference for repeated rounds, coverage, corrections and planner handoffs. | Its single-user server, SQLite session and operator view would introduce a second home for job state. The views provide no authentication boundary. Planner replies are manual. |

The [V1 wire format][wire] has priority, topic, why, sources, versions and prerequisites. It lacks the app’s issue key, level, impact, proposal alignment, reopening references and change reason. The board and navigator together can reproduce the gestures and branching. Ordering and memory will differ. For the pilot, use a small, reviewed packet and the existing navigator. Askme should own reusable ranking and richer metadata if the pilot shows a need. Avoid independently recreating that policy in YAML and in the client.

### A real branch trace

I replayed Askme’s [alerts fixture][fixture] with its synthetic provider. The generator made **17 stub requests** and published six questions after audit. Here is the graph, with the conditions written out.

```text
frequency
  immediate → channel
                push + immediate → quiet hours
                email            → no quiet-hours question
  daily     → digest time
  weekly    → no timing follow-up
  not sure  → offer a sample
history retention                → independent of frequency
```

The output is a dependency graph. The [generator][packet] fills in inherited prerequisites, rejects cycles and contradictory paths, and orders parents before children. Depth counts the full set of prerequisites, including inherited ones. An option can have several follow-ups and a follow-up can require multiple answers. Changing immediate/push to daily removes channel and quiet hours from active answers. A separately answered history question can survive. The sample branch is reachable only if the host offers a way to say “not sure.” Test reachability against the actual controls.

The audit removed a redundant question and its child and added history. With a two-request ceiling the same fixture returned **five structurally valid questions**, including both redundant ones and no history. A successful op can even return an empty packet. Inspect `stop_reason`, `audit_status` and branch dispositions before presentation. A depth or budget boundary has a different meaning from an explored option with no useful follow-up. Live cost will depend on the proposal, model, limits and cache behavior.

## Where this fits in Adaptive3 today

The [delegate already chooses when to interview](../../recipes/adaptive3/delegate.yaml). The current implementation has much of the handoff we want.

- [Prepare interview](../../recipes/adaptive3/prepare-interview.yaml) reads selected material and prior rounds. It returns zero to eight independent questions, with two or three choices each. The delegate is instructed to inspect the batch before sending it.
- [Present interview](../../recipes/adaptive3/delegate-present.yaml) uses [review/v2](../REVIEW_V2.md) settings to show every question at once, with Skip as the initial value, Other and a text field. The source files stay with the planner. A dependent question costs another round.
- [Dispatch](../../recipes/adaptive3/dispatch.yaml) saves the sources, questions, displayed settings and exact submission in `rounds`. It sets `planner_reply_due`. [Dispatch checks](../../recipes/adaptive3/dispatch-check.yaml) block a plan decision or implementation until the planning author gets a turn. Reusing that path unchanged for feedback about a finished screen would send it to the wrong author.
- Plan review binds the assessed one-pager, Design, Tests and supporting material. Result review requires an assessed outcome and verification for changed work. When `ui_screenshots` is declared, it requires both distinct images. The plan decision records whether the requester wants final review. The result decision binds acceptance to the candidate.

**The opportunity is to change the job of the human-facing step.** Keep the author’s material for implementation, assessment and traceability. Make the first screen sufficient for the decision. Changing only the generator would leave the document review waiting at the end.

## Approaches worth considering

| Approach | Benefit | Cost or failure mode | When I would use it |
| --- | --- | --- | --- |
| Wrap the current review | Generate the normal packet, run Askme, send a synthesized response through the existing review. Small change to downstream consumers. | Pays for a polished review twice. Synthesized feedback can lose dissent or look like a human approval. | A comparison experiment. Preserve original answers and never submit a synthetic human action. |
| Let the author ask as it goes | One direct question, then the author reasons about the answer. Excellent for unexpected replies and new facts. | Each branch can incur another agent wait, notification and context switch. The author may test only its own uncertainties. | One consequential blocker or a clarification after a round. |
| **Prepare a branching interview inside the existing job** | An independent question writer challenges the proposal. One sitting covers likely paths. The original author interprets replies with full context. | Needs a client that can navigate a packet and a reliable handoff. Some speculative work goes unused. | **Recommended default when Refine is enabled and several choices interact.** |
| Start with scenarios before writing a full plan | Direction supplies plausible user experiences, exclusions and constraints. The planner writes detailed design and tests after major choices settle. | Early questions can promise impossible options. A narrow scenario list can miss a consequential issue. | Combine with the prepared interview for ambiguous or expensive design work, after a feasibility check. |
| Delegate the entire exchange to a Refine service | Shared scheduling, progress, planner exchanges and cross-device recovery across products. | Two systems must agree on identity, revisions, retries, cancellation, evidence and who may advance the job. The prototype lacks that operational contract. | Revisit if several independent workflows need the same long-lived interview service. |

The delegate can combine approaches. **When to ask** depends on how expensive it would be to discover a wrong assumption later. **How to ask** depends on how many useful branches can be anticipated. For an obvious fix, even an excellent interview wastes attention.

## Recommended design

The planner needs the original answers to decide what to change. The requester needs the consequences of those changes to decide what to authorize. Pass each directly to its reader. This removes the need to polish an early draft for a human or turn a conversation into a simulated review comment.

```mermaid
flowchart TD
    A[Request and feasible alternatives] --> B{Human choice needed?}
    B -->|Several related choices| C[Walk prepared questions]
    B -->|One choice| D[Ask directly]
    C --> E[Planner uses actual replies]
    D --> E
    E -->|New tradeoff| B
    E --> F[Assess plan and ask permission when due]
    B -->|No| F
    F --> G[Implement and verify]
    G --> H[Assess result against promises]
    H -->|Final review due| I[Show the result and ask for a decision]
    I -->|Repair| G
    I -->|Change the promise| E
    I -->|Accept| J[Land approved change]
    H -->|Covered by prior permission| J
```

This shows a planned change that will merge. A small, well-understood fix can still go straight to implementation. An explanation can finish without either approval.

### 1. Give the delegate a mode and a choice of timing

Propose `review_mode: standard | refine` on [build.yaml](../../build.yaml) and [adaptive3.yaml](../../adaptive3.yaml), defaulting to `standard`. Record the effective mode in the job so a resume uses the same experience. Start with explicit opt-in. A later cell preference can supply the default where the client supports it. Keep review obligations, tool permissions, verification and merge policy independent of this setting.

In Refine mode the delegate can choose zero questions, one direct question, or one prepared round. The requester can open the supporting material, request an annotated review or switch back without discarding answers. An explicit request to review a document’s contents still gets that document. Package grants, recovery choices and other exceptional permissions keep their existing controls.

For **Direction**, supply the request, constraints, credible alternatives, exclusions and what each choice changes. For **Preparation**, include the whole working proposal and any accepted agreements so the interviewer can challenge assumptions the author considers settled. Use the existing files when available. Avoid creating a polished review solely to begin discovery. Keep the [required planning outputs and test statements](../../recipes/adaptive3/prompts/execute.yaml) before implementation. Changing those contracts can be considered independently once we know which material the next author and reviewer actually use.

### 2. Make a sitting one durable input

Use the existing `prepare_interview` and `present` boundary. Give preparation a purpose, either shaping the plan or evaluating the result, and identify the revision being discussed. Keep generation, the human wait and interpretation separate in the job story.

| Handoff | What to persist and who consumes it |
| --- | --- |
| Author → question writer | A private manifest mapping simple source names to exact C2 artifact references, plus the original request, current alternatives, constraints, prior active feedback and relevant evidence. Distinguish human words, facts and suggestions. |
| Question writer → delegate | Immutable packet, source mapping and exploration report. Inspect wording, feasible choices, missed scope, dissent paths and what would change. Reject, repair or narrow a weak packet before anyone sees it. |
| Delegate → client | Frozen participant-safe questions, choices, reasons, dependencies, packet and question versions, and any approved evidence references. Keep private material and internal recommendations out of the payload. |
| Client → job | One submission with the packet identity, ordered answers, corrections, exact text, skips and finish action. Preserve what was shown. Distinguish explicitly skipped, left unanswered and never eligible. Keep the native receipt with the authenticated actor. |
| Job → responsible author | Original feedback and source references plus a short account of what changed, conflicts, delegated details and remaining questions. Link each interpretation to the actual response. The author updates the plan, implementation or evidence. |

**Preparing the packet.** Pin the Askme selector to a reviewed commit. V1 accepts 1–12 uniquely named Markdown files, up to 120,000 characters each and 200,000 total. Package selected content as a stored `documents_file` JSON artifact. Map names such as `review/design.md` to simple filenames and preserve the reverse mapping. Prior feedback needs an explicit input document in V1. If material exceeds the limits, split by decision or select relevant excerpts with provenance. Report omissions to the delegate. Use only an approved provider and grant the operation its own credential. Keep private plans and raw traces out of client logs.

**Controlling exploration.** Start with a shallow packet on a focused subject. The op defaults to a ceiling of 48 requests including preparation, audit and any repairs. A wide first level can consume the allowance before the audit. Spend depth on choices that change downstream work. If a question can only be answered after inspecting code or checking another cell’s commitment, give that work to the author first. Use a later packet for surprising answers instead of trying to predict every combination.

**Collecting answers.** Add a separate `refine/v1` presentation on [c2j structured input][input]. It already supports a frozen request, schemas, stored references and a receipt. The [review/v2 helper](../../recipes/review-v2.py) has a closed contract and scalar settings. Encoding an answer history as a string setting would make validation and recovery harder. The Cortex client could host the practice board and translate its callbacks to versioned answers.

For routing, normalize `none_fit` with reason `dont_care` or `not_sure` to that reserved condition. Keep the original pair and text for the author. V1’s other rejection reasons all match `none_fit`, so a generic rejection branch must make sense for every one of them. Keep the source map private when converting V1 to the participant request. For a “not sure” branch, offer an explicit uncertainty control or reject the branch before publishing.

**Recovery.** Save drafts under the authenticated user, job, request and packet. Track a revision for every visit so a slow save cannot overwrite an edit after Back. Reconcile against the frozen graph on submission, rejecting stale versions, unknown options and impossible active paths. Preserve inactive history separately. Reconcile an uncertain submit against the native receipt before retrying. Restart after submission should resume interpretation exactly once. A new packet needs a new request. A later correction creates a linked round and triggers a fresh check of any permission it affects. Cancellation closes the wait and confers no permission.

C2’s frozen input covers final submission. Durable, cross-device draft saves need an explicit host storage contract. Until that exists, describe any browser-only recovery accurately. The Recipes cell owns orchestration, contracts and recipe tests. I would put rendering and draft storage with Cortex, reusable generation and interaction code with Askme, and any runtime extensions with c2j. This proposal assumes no new c2ops operation.

### 3. Let the answers change the work

Extend `rounds` with purpose, subject revision, artifact references and the author who owes a response. Keep large packets out of repeated delegate prompts. Preserve the existing planning guard. For result feedback, require disposition before accepting or integrating the affected candidate. A generic return to planning must never silently clear an outstanding result concern.

| Evidence | Next action |
| --- | --- |
| “Keep alerts until I dismiss them.” | Planner records the behavior and proposes a check. Preserve the exact answer and question. A proposed storage mechanism stays flexible. |
| “Don’t care” | Delegate that choice within existing constraints. Keep any earlier explicit requirement intact. |
| “Not sure”, missing alternative, rejected premise or unexpected text | Preserve the distinction. Investigate facts first, retire irrelevant follow-ups and ask again only about a consequential unresolved choice. |
| Clear request to change the result | Send the person’s words and matching evidence to the implementation author. Repair and verify. Return to planning only if the promised behavior changes. |
| Question about the evidence | Answer in the same decision thread. Supply a demonstration or correct the report. An acknowledgment resolves that question alone. |
| New constraint conflicts with an answer | Explain exactly what changed and which tradeoff remains. Reopen only affected decisions, supersede dependent answers and withdraw checks based on abandoned assumptions. |

The author reports whether the work can proceed, names a fact to investigate or proposes a follow-up. The delegate decides. Before asking again, it should be able to name two plausible answers and what it would do differently. If the next action is identical, proceed under existing authority. On a budget stop, inspect the usable questions and identify any missing decisions. If the provider fails, use the existing independent batch or a direct question. Preserve all prior answers and explain the fallback. Never silently substitute a long mandatory reading assignment.

### 4. Keep permission explicit and brief

Use the existing plan and result directions and native receipts. Present a compact decision with scope, exceptions, material risks, what changed since the last round and what the click authorizes. Keep assessed files available under **View details**. The assessor should check that the brief covers every material commitment and limitation. A hidden design choice cannot acquire human authority just because it was in an attachment.

| Proposed label | Existing meaning |
| --- | --- |
| **Build and show me** | Plan `accept` · Review before Complete. Return for a result decision. |
| **Build and finish if checks pass** | Plan `accept_fully` · Take to Completion. An independently verified, covered result can land. Reopen a material exception. |
| **Change this** or **Request changes** | `reply` · Revise. Keep the person’s comment and attachments with this revision. |
| **Accept and merge** | Result `accept` for a job that will merge. Name the actual next action for a patch or no-change result. |

One decision can fit on the last screen when the exact assessed revision is already available. For example, show a verified result with **Accept and merge** and **Something’s wrong**. Only the latter needs diagnostic questions. If collecting feedback changes the proposal or result, show the revised consequences before seeking authority. Never pre-authorize an unknown revision. Keep separate plan and result threads and use the native request ID to identify each showing. If comments conflict with the selected action, clarify the conflict before acting.

### 5. Ask about the evidence the person can judge

For Outcome, start from the agreed behavior and the verified candidate. Prefer a few author-selected demonstrations over generating a second speculative tree from the entire report. A screenshot can answer a visual question. Behavior over time needs a sequence, recording, interactive preview or an observed check.

| Show | Ask | Follow through |
| --- | --- | --- |
| Desktop and phone views of quiet hours | “Can you see which alerts still get through?” | If unclear, ask whether the label, position or missing example caused confusion. Keep the image visible. |
| A test alert at 11 pm and its delivery history | “Is this when you expected to be interrupted?” | A failed promised behavior goes straight to repair. A changed preference goes to the planner. |
| Revised phone view after feedback | “We moved the exception next to the switch. Is it clear now?” | Keep earlier feedback visible on demand. Bring back only the affected decision and any still-required final action. |

The standalone app can send images **to a model**. The question-set op accepts Markdown and neither React component supplies a per-question media field. For a first version, have the author bind reviewed images to a question in a separate evidence map keyed by packet, question version and candidate. The host displays the image beside the question, with a caption, alt text, zoom and a way to report missing evidence. This also works with directly authored questions and requires no image upload to a model.

Use access-controlled stored references and check that captures are safe to show. Preserve both required [desktop and mobile captures](../../recipes/adaptive3/dispatch-check.yaml) in the actual result review. If an image is missing, stale or unreadable, return to the author for evidence. Keep zoom and pan separate from answer gestures. A positive reaction to an image cannot establish that the interaction works or authorize a merge.

## How I would pilot it

1. **First test the experience cheaply.** Use today’s independent batch and compact plan/result decisions behind opt-in. Keep files available on demand. Compare with standard review. This isolates the value of removing required reading before investing in branching.
2. **Add branching for planning.** Run one small packet through the real C2 client and structured input. Start with a few interacting decisions. Compare the stock navigator with priority-aware selection. Track which branches actually help. If a client lacks support, choose the existing batch or a direct question before opening the wait.
3. **Pilot visual outcomes.** Start with a verified result and one diagnostic branch. Try a requested change, a correction after Back, and a result already covered by Take to Completion. Avoid an extra satisfaction survey on every job.
4. **Tune from observed decisions.** Compare similar tasks across standard review, compact batch and branching. Record active human time, separate visits, wait until the first question, repeats, abandoned rounds, optional document opens and preparation cost per useful answer. Sample whether a person understood the next action, what their answer changed, and which requirements were missed or corrected after implementation.

A good result is fewer interruptions and less reading **with at least as much understanding and control**. Count avoidable rework, missed commitments and surprise approvals alongside speed. If the compact batch performs equally well, reserve speculative generation for decisions with real dependencies.

Before rollout, exercise both modes through the public entrypoint. Extend [delegate handoff tests](../../recipe-tests/adaptive3/delegate-build.test.yaml), [dispatch checks](../../recipe-tests/adaptive3/dispatch-check.test.yaml) and [plan binding tests](../../recipe-tests/adaptive3/preparation-binding.test.yaml). Cover early Finish, stale and duplicate submissions, interruption after saving, empty or shortened packets, a revised choice with independent answers, missing evidence, both completion preferences and a changed candidate. Browser checks should cover keyboard, touch, zoom, text entry, reload and a rejected save. Only participant trials can tell us whether the questions deserve the attention they consume.

## Evidence and limits

The review used the Adaptive3 working tree based on `f925311`, the [current design principles](PRINCIPLES.md) and [delegate reference](DELEGATE_ORCHESTRATION.md). I ran 121 Askme tests covering rounds, engine, packets, prefixes and session reuse, three exported navigation tests, and the standalone Chromium smoke and mobile scripts. The examples use scripted responses and emulated screens. They establish mechanics. They do not measure live question quality, cache savings, physical-device ergonomics or the benefit to operators. The proposed C2 presentation and screenshot flow have not been implemented.

[ask]: https://github.com/colony-2/askme/tree/c240bf13642643cf790960c037d424e87958909f
[overview]: https://github.com/colony-2/askme/blob/c240bf13642643cf790960c037d424e87958909f/refine_integration_overview.md
[prompt]: https://github.com/colony-2/askme/blob/c240bf13642643cf790960c037d424e87958909f/app/prompts/system.txt
[engine]: https://github.com/colony-2/askme/blob/c240bf13642643cf790960c037d424e87958909f/app/engine.py
[rounds]: https://github.com/colony-2/askme/blob/c240bf13642643cf790960c037d424e87958909f/app/rounds.py
[packet]: https://github.com/colony-2/askme/blob/c240bf13642643cf790960c037d424e87958909f/ops/question-set/packet.py
[op]: https://github.com/colony-2/askme/tree/c240bf13642643cf790960c037d424e87958909f/ops/question-set
[card]: https://github.com/colony-2/askme/tree/c240bf13642643cf790960c037d424e87958909f/packages/interview-card
[nav]: https://github.com/colony-2/askme/blob/c240bf13642643cf790960c037d424e87958909f/packages/interview-card/src/navigation.ts
[board]: https://github.com/colony-2/askme/tree/c240bf13642643cf790960c037d424e87958909f/packages/practice-board
[wire]: https://github.com/colony-2/askme/blob/c240bf13642643cf790960c037d424e87958909f/packages/interview-card/src/wire.ts
[fixture]: https://github.com/colony-2/askme/tree/c240bf13642643cf790960c037d424e87958909f/tests/fixtures/interview/v1
[input]: https://github.com/colony-2/c2j/blob/4633d0e1395ceb8a9b865057964adce5498a77c2/pkg/input/structured.go
