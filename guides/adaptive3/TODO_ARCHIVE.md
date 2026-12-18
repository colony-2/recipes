# Archived Adaptive3 TODOs

Current work is in the [active TODO](TODO.md).

## Delegate ownership work completed December 18, 2026

The 23 items below were implemented in Recipes and exercised against the incident scenarios. [Implementation](../audits/2026-12-18/delegate-ownership/implementation.md) · [Replay results and environment](../audits/2026-12-18/delegate-ownership/test-results.md)

### Recovery and delegate choice, December 17

- [x] Let the parent judge whether an authorized replacement fulfilled the assignment from the landing and remaining obligations. An earlier failed attempt should not veto completion. Exercise both the matching landing and a child that completed unrelated work. [Existing follow-up](https://jobs.colony2.com/c2/jobs/3NZXq7uavTMYVYnqZ5SSV4CAyEg)
- [x] Return branch contention and its diagnostic to the submitting delegate so it can choose whether to wait, retry or repair. Exercise resubmission of the same approved change once the target settles.
- [x] Report a failed batch combination and which changes landed. Give each remaining delegate the evidence to choose retry or repair. Exercise a passing younger group and a genuine individual failure.
- [x] Honor a sourced human withdrawal after Configure fails. Exercise the ordinary withdrawal path and a child-only cancellation.
- [x] Compare the proposed workflow revision with the running pin before offering an upgrade. Return an unchanged pin to the delegate and exercise a genuine upgrade separately.

The [incident and reproductions](../audits/2026-12-17/heuristic-overreach.md) trace these fixes through their callers. The [source review of delegate decisions](../audits/2026-12-17/delegate-choice-review.md) evaluates the wider set of rules.

### Follow-ups from the delegate action sequences

- [x] **Keep patch export recoverable.** Export before completing Finish. On a stale base, return the diagnostic to the delegate and let it choose how to recover. Verify that the requester receives the correct patch before the job reports delivery.
- [x] **Make publication effects clear before queue submission.** Exercise “land this, do not deploy” against a documentation-only hook and a cell that deploys every merge. Give the delegate the hook’s actual effects before submission so it can choose an authorized route or surface a real conflict before merge.
- [x] **Allow inspection of a known queue receiver after read-only work.** Let the delegate inspect a known receiver from any stage. Exercise a lookup after Preparation and confirm that reading its status cannot resubmit or republish the change.
- [x] **Pass the delegate’s Verify instruction and evidence to the cell hook.** Exercise a fresh check with a saved file outside the implementation packet. Assert what the hook reads and that its required result still governs verification.
- [x] **Retain approval for the same package proposal after a probe failure.** Keep the approval and probe result available. Let the delegate retry or inspect an uncertain child. Seek a new decision when the intended action exceeds the approved tool, check or permissions.
- [x] **Combine an imminent dispatch renewal with the pending human decision.** Let the delegate combine renewal with a decision already due when one reply can settle both. Make the allowance and proposed action explicit. Exercise one affirmative renewal at the boundary and a factual reply that grants no extra actions.

The [13 action-sequence cases](../audits/2026-12-17/delegate-action-sequences.md) give the evidence for these six items. The [heuristic review](HEURISTIC_REVIEW.md) classifies the other rules and identifies which constraints their owners still need.

### Interviews and references to earlier decisions

- [x] **Prefer interviews when asking the requester for a decision.** Align the delegate, interview writer and schema on three distinct short answers plus Other with room to write in a different answer. Keep Skip separate from assent. Check the actual rendered choices and saved reply. Let the delegate choose a direct question when that suffices, or explicit approval controls when permission is the decision. [Interview review](HEURISTIC_REVIEW.md#asking-people-and-presenting-evidence)
- [x] **Route interview evidence and answers to whoever needs them.** Remove the compulsory file selection and return to the planner. Let the delegate select useful material and route the answer to whoever can act on it. Exercise a material design change, a narrow implementation answer and an all-skip interview through the next action.
- [x] **Let the delegate choose what history to inspect.** Deliver the assignment and new event with their sources. Replace the fresh-session review dump with access to searchable job history. Exercise lookup of an earlier decision the recipe did not single out, including after session loss. Confirm how to obtain the actual result ordinal before depending on it. Use existing producer task references where appropriate. After a correction, test that the delegate sees the latest instruction, can retrieve the earlier answer, and still has the approval receipt and exact files needed for the next review or check. [Handoff scope](HEURISTIC_REVIEW.md#carrying-a-chapter-reference-instead-of-the-full-history)

### Passing human instructions between workers

- [x] **Let the delegate cite the exchange it means.** Coordination’s `share_review` currently shares only the latest submission’s receipt, direction and comment. Let the delegate select an existing exchange by source, including an earlier one. The recipient should be able to read the exact question, the chosen option as shown, and the requester’s words. Test two successive questions with “yes” replies about different actions. Follow the older decision through negotiation into the child, including after session loss. [Coordination input](../../recipes/adaptive3/dispatch.yaml) · [Child prompt](../../recipes/adaptive3/deliver.yaml)
- [x] **Distinguish an owner’s terms from the requester’s instructions.** Update the negotiation prompt where the receiving cell offers terms and the coordinator decides whether to agree. If either proposes a restriction, name who proposed it and why. If the assignment attributes it to the requester, quote the relevant words and cite the exchange. Let the receiving delegate challenge an unsupported term before taking it to the requester. Exercise the Ask handoff below with a restriction introduced by an agent and with one explicitly imposed by the requester. Check what the child does in each case. [Negotiation](../../recipes/adaptive3/consultation.yaml)
- [x] **Keep a selected action separate from a typed comment.** Progress review prepends “Withdraw this assignment.” to the recorded human message when the requester clicks Withdraw. Preserve the selected action, question and receipt as the evidence of withdrawal and keep the comment verbatim. Test both an empty comment and “I’ll revisit this later.” Both clicks should withdraw the job, and later handoffs should identify exactly what the person clicked and typed. [Progress review](../../recipes/adaptive3/progress-review.yaml) · [Recorded instruction](../../recipes/adaptive3/dispatch.yaml)

### Human interruptions and unfinished work

- [x] **Explain the delegate’s options at zero dispatches.** Tell it to choose the action the assignment still needs and explain that an ordinary next action opens progress review for renewal. Replay “Run the job again” at zero and let the delegate choose. Verify that the job stays open through progress review and runs the requested retry after renewal. [Requester’s instruction](http://db.lab.c2.run:9047/v1/tenants/c2/jobs/C23NWgG5CIy9H4N5CPCEgF7iMTysR/chapters/2371) · [Premature finish](http://db.lab.c2.run:9047/v1/tenants/c2/jobs/C23NWgG5CIy9H4N5CPCEgF7iMTysR/chapters/2381)
- [x] **Preserve reuse permission across dependency updates.** When a handoff relies on permission, quote the requester’s relevant words and link the original question and reply. Label any interpretation as the delegate’s. In the Ask replay, “cortex should simply consume as a hash on the main ask repo after ask merges” describes how to fetch the board. Trace any claimed one-commit restriction to whoever actually imposed it. Follow the keyboard fix through testing the new pin and the promised Cortex review. [Requester’s words](http://db.lab.c2.run:9047/v1/tenants/c2/jobs/C7bnwPSZPzBlr3dZIQRwBZvwlNg/chapters/434) Also test a grant explicitly limited to one revision or a new distribution channel. Ask only when the sources leave a material permission or notice unresolved. [Parent’s handoff](http://db.lab.c2.run:9047/v1/tenants/c2/jobs/C23NaFABwwc1gjOndbgNdEvsHxCyW/chapters/1068) · [Post-merge permission question](http://db.lab.c2.run:9047/v1/tenants/c2/jobs/0zIN0vlcKePBon6zzh3DbzqboXA/chapters/331) · [Notice follow-up](http://db.lab.c2.run:9047/v1/tenants/c2/jobs/0zIN0vlcKePBon6zzh3DbzqboXA/chapters/350)
- [x] **Answer review questions where the decision is made.** Replace the delegate instruction to ask whether someone accepted a detail or the whole plan. Act on a clear requested revision. When a review question leaves a plan decision open, show the answer and pending decision together, with the consequences on each control. When existing approval covers the work, continue within its scope. Preserve the scope and final-review preference of prior approvals. Test both a question-only job and a question inside a change request through completion. Check that a clear reply takes one submission, that “That answers it” settles only the question, and that the requester still receives any promised final review. [Review design and acceptance cases](../audits/2026-12-17/three-job-interactions/improvement-plan.md#questions-and-edits-during-plan-review)
- [x] **Give the delegate responsibility for finishing the assignment.** Align the live delegate prompt and handoffs with the [ownership principle](PRINCIPLES.md#what-the-delegate-does-for-the-human). Replay successive partial pgjobdb experiments through the completed solution and explanation. Let the delegate choose how to use the partial results. Judge the replay by whether the requester gets the solution and explanation, with the requested review before any live scheduler change.
- [x] **Recover when a worker loses the job’s purpose.** Give the Infra delegate a worker access denial, then a successful inventory report and a plan that omits deployment. Resume in a fresh session. Check that it recovers the deployment goal and delivers evidence of the VM and IP within the publisher’s authority and the required live-apply approval. Let it choose the intervening steps. Exercise a real operator-only blocker as well.
- [x] **Make a product question answerable on its own.** Replay the Cortex revision with one clear instruction and two genuine display choices. Apply what the requester already specified. Ask about choices that still matter using the preferred interview format, and make clear what any separate approval authorizes. Remove the stage-based veto on asking about a draft. Let the delegate choose whether assessment would help, and honor any review required before implementation. [Three-job audit and proposed checks](../audits/2026-12-17/three-job-interactions/improvement-plan.md)

## Deferred on December 18, 2026

These earlier follow-ups were set aside during backlog review. Provider delivery already has a [lost-acknowledgment test](../../recipe-tests/adaptive3/agreement-reference.test.yaml); recovery after a rejected submission remains unconfirmed. Compact directory references depend on c2j and Cortex.

### Provider delivery and human questions

- **Deferred.** **Start the provider job from the agreement.** Make the child submission and its wait explicit. On retry, recover the child already started for that agreement. Test both a rejected submission and a lost acknowledgment. The requester should never have to start the job or supply its ID. [Pulse delivery incident](https://jobs.colony2.com/c2/jobs/3MhcA7MZrXSd7lArNQPhUJ1LHuA)
- **Deferred.** **Send a plain question directly to the human.** When the delegate has one question, pass its text to the native input operation and wait for the reply. Keep the job thread and resume the delegate with the person's words. Test that a question still reaches the human when worker tool setup fails.
- **Deferred.** **Evaluate removing Python from form creation.** Inventory the request checks and response schemas in the current builder. Try expressing them with the existing recipe and input primitives. Compare the emitted forms and accepted replies for choices, optional comments, and attachments before deciding whether any runtime support is missing. [Current builder](../../recipes/review-v2.py)

The worker-side recovery for disk exhaustion is tracked in [the c2j job](https://jobs.colony2.com/c2/jobs/3Miab0nzNersFLP0iJ3CpxPbP8Q).

### Other orchestration work

- **Deferred.** Connect the Refine client for conditional interviews in one sitting. The native batch form handles independent choices today.
- **Deferred.** Compare the first live cohort with the review audit. Count repeated human decisions, missed decisions, delegate turns, model cost and elapsed time. [Improvement plan](../audits/2026-11-25/improvement-plan.md#check-the-effect)

### Follow-up from the Cortex loop audit

- **Deferred.** **Keep text review independent of image decoding.** Move the Pillow import
  into the existing image-file check. Preserve the full validation cycle, declared
  dependency, link checks and image decoding requirement. Add missing-library
  tests proving text-only reviews pass and reviews with images request correction.
  The [loop audit](AUDIT_3M28e5.md#follow-up-why-it-repeats-and-how-to-break-the-cycle)
  records the disposable experiment and recovery route. This is a proposed next
  change, separate from the completed todo implementation; c2j still owns the
  actual Python preparation repair.

### Artifact transport

- **Deferred.** **Use native directory references for selected artifact collections — blocked on c2j/Cortex.**
  The pinned runtime has no compact directory-reference contract. Native tests
  deliver 1,024 files but expand them into 202,940 bytes of reference metadata.
  See [the concrete runtime requirement](RUNTIME_REQUIREMENTS.md#4-transport-a-selected-directory-as-one-native-reference).
  Confirm compact transport through child results and human reviews once supported. Carry one
  coherent selected subtree, with a review title, primary document and optional
  collection purpose. Use descriptive filenames/links instead of mandatory
  per-file metadata. Test chapter growth and actual UI navigation for large
  directories; set-binding expansion alone does not prove compact transport.
  [Plan 7](PLAN_AUDIT_FOLLOWUPS.md#7-pass-directories-while-keeping-human-presentation-small).

## Completed

### Delegate orchestration

- [x] Let a running job switch to a human-approved recipe revision with all saved agent sessions. [Implementation plan](PLAN_RECIPE_UPGRADE.md)
- [x] Give the delegate the handoff between primitives and every outgoing build presentation. [Design and primitive catalog](DELEGATE_ORCHESTRATION.md)

### Backstop and retry counters — 2026-11-23

- [x] **Reset phase counters on reentry.** Count retries within one visit. When work returns to a phase it previously left, give that phase its full allowance and retain its prior work.
- [x] **Reset all retry counters on a fresh human instruction.** At any review, clear phase and merge retry counts and restore both Backstop returns before the next decision. Count each instruction once, including when it passes between phases.
- [x] **Restore both Backstop returns on confirmed progress.** Spend one return when Backstop sends work to a phase. Restore both when evidence first confirms a newly satisfied requirement under the current instruction. Record the evidence and count change in the chapter trace. If the same checks still fail, carry the remaining allowance forward. [Counter rules and worked example](PROPOSAL_BACKSTOP_COUNTERS.md)
- [x] **Let Backstop act on clear instructions from any review.** Carry the reviewer's words and original receipt into Backstop so it can dispatch the requested correction without asking for a second approval. Cover the Cortex menu change from Preparation review in job `3MUJ9HshLaK9WMP7VficJq1NUD0`, chapters 108–122.
- [x] **Reassess the blocker after answering a question.** If the answer reveals a next step Backstop can take under the existing instruction, take it. If human input is still needed, update the form with the remaining question. Cover the c2ops publish-hook job `3MULUmaG4CR19S2peTyGcVmiVkY`, chapters 60–66, where Backstop identified a way to check for existing build outputs and the form kept asking for a Pulse operator.

### Findings from 2026-11-13

Scope: the [review-options audit](AUDIT_REVIEW_OPTIONS.md), Python preparation,
and the two jobs below on `http://192.168.1.195:9047/c2`. Implementation and test results are in the [assessment](IMPLEMENTATION_REVIEW_AND_BACKSTOP.md).
The earlier completed checklist remains below as history.

- [x] **Restore reader-friendly documents.** Compare adaptive2's owner-voice and
  human-language instructions with adaptive3. Explain the user problem and proposed
  change first; use familiar words, direct commitments and short connected prose.
  Keep workflow bookkeeping out of documents. Preserve the one-pager sections and
  every consequential design question. Put the shared guidance in one place and
  have existing validation request clearer writing when needed.

- [x] **Rename Backstop to Backstop.** Rename the activity, prompts, state paths,
  current documentation and tests together. Keep the same recovery responsibilities
  and boundaries. Preserve historical audit names and descriptions as history.

- [x] **Restore clear approval choices.** Use **Approve direction**, **Accept
  answer**, **Accept and merge**, and **Accept outcome** as appropriate. Package
  requests need **Add tools and run checks** and **Do not add these tools**.
  Derive the decision from the existing stage, work kind and validated candidate;
  retain one shared review activity. Test the generated native forms and their
  resulting paths for each case. Declining tools must neither launch a probe nor
  adopt configuration; the requester should receive the decision.

- [x] **Separate questions from change requests.** Show **Ask a question** and
  **Request changes**, using the existing review conversation agent. Preserve
  `feedback` and `annotations` field IDs. Test both buttons through Cortex's real
  adapter/renderer, including typing, uploading, returning to choices, empty
  submissions and repeated questions. Asking a question must not start execution
  or grant more automatic attempts.

- [x] **Make the stage or Backstop the visible requester.** Prefix descriptive
  titles with **Direction**, **Outcome review**, the actual stage requesting
  tools, or **Backstop**. Keep the full title within its limit. Backstop should
  describe the immediate blocker and proposed action; name the interrupted stage
  separately when useful. Show the actual allowance when asking for more attempts.
  Keep model controls usable when the agent cannot start, without unrelated JSON
  in every question. Test titles in the review queue and detail view, including
  reopened reviews, long subjects and native fallback forms.

- [x] **Reconsider new feedback before Backstop continues.** Currently, Continue
  can forward text/uploads while returning its previously selected stage and
  correction. Match ordinary review: plain approval can resume; new feedback goes
  through the conversation agent first. Test conflicting scope, an annotated
  document and a question accompanying Continue. Verify the actual interpreted
  correction and destination, not merely that notes were forwarded. The selected
  stage still runs its complete activity cycle.

- [x] **Make recovery requests readable without missing documents.** Keep a
  simple correction in the question itself. Attach any supporting document actually
  referenced, use working review links, and select an existing relevant overview
  when useful. The original Cortex request linked to an unattached worker-local
  correction file while displaying an old design. Test that situation and reject
  local-only links through existing validation. Do not add mandatory recovery
  documents, handoff files or a document-management activity.

- [x] **Cover permission failures at foreign recipe includes and preserve recovery.**
  Job `3M2pIhgSrgP6tJKgGrzM2WoqNHW` failed before its first agent started:
  `input secret "codex_api_key" exceeds the enclosing limit: lease permission denied`.
  Its custom `python-preparation-recipes-advice` wrapper calls adaptive3 Execute
  directly; its recorded path has no surrounding lifecycle/Backstop to recover.
  The earlier attempt `3M2pAXYfy6BnQvXl3GH37kk74oZ` failed identically. A later
  alternative, `3M2pYAOdgBC6lUbJSTT4ZUiWrkL`, also failed resolving the foreign
  operation's secret default. Retrying unchanged permissions cannot address this.

  Inspect the submitted wrapper and effective ceiling to identify the precise
  missing authorization. c2j's documented contract requires caller authorization
  for secret references from a foreign recipe; an optional secret expression does
  not waive it. Document a supported reuse example with the correct include grant
  and the existing recovery boundary. Prefer the normal build/consultation path
  when it satisfies the assignment. Keep necessary input-secret authorization
  separate from delegated secret-reading capability; do not broadly grant secrets
  to every agent or work around a denied ceiling.

  Test trusted-root and foreign-include cases with actual source identity and
  native permission evaluation: authorized input, missing grant, denied enclosing
  ceiling and foreign operation default. Use fixture secrets, never real keys.
  Mocks must not bypass input-secret resolution. Test that the supported containing
  workflow receives a launch failure, preserves its diagnostic, and offers local
  recovery/native human input when the agent cannot run. Owner: recipes for reuse
  guidance, containing workflow and coverage; c2j if its documented authorization
  contract is violated. The current error establishes a denial, not why the
  submitted authorization was insufficient.

- [x] **Verify the shipped Python dependencies in real task environments.**
  Adopted c2j's supported uv Python block with Pillow 12.0.0, retaining Nix for
  cmark. The [real-worker check](VALIDATOR_WORKER_CHECK.md) now passes Markdown
  and PNG validation in two tasks: fresh preparation followed by reuse of the
  same environment. Four further tasks correctly flag missing/corrupt images
  while reusing that environment. An unavailable Pillow version fails preparation
  before the command runs and retains uv's error. The local native runner still
  has a Nix database failure; local preinstalled-tool tests are recorded separately
  from these actual worker checks. Results cover this worker pool, not every image
  architecture or cross-host cache behavior.

- [x] **Make diagnostic completion distinguishable from a successful repair.**
  Job `3M2oINy9BiYRlbhD6YhRoX2Ebrk` was a diagnostic child of the c2j bug-fix job
  `3M2nxf25SYsee0HnOxsaw94fLpG`. It ran two probes (`first`, `reuse`); both returned
  `import_ok: false` and `No module named 'PIL'`. The script caught `ImportError`
  and exited zero, so the job and its diagnostic goal completed successfully.
  It collected useful evidence; it did not implement a repair. The parent repair
  job was still active when inspected.

  Give diagnostic jobs titles and concise results that say what they checked and
  found. A collection-only probe may succeed after recording a negative finding;
  an acceptance check must signal failed acceptance. Teach the requesting agent
  to read the result before concluding the dependency or original goal is fixed.
  Use ordinary result text/fields and existing requester recovery, not a new
  evidence schema. Test a successful diagnostic job containing a negative finding,
  a failed acceptance probe, and a successful acceptance probe. Verify the negative
  finding returns to the requester for action instead of being treated as repair
  completion solely because the child job succeeded.

Evidence: native `job show`, `job log`, `job story`, `job result` and the second
job's `_c2j/execution/reuse.log`, inspected 2026-11-13. The first failure is an
input-permission error; the second is a completed diagnostic with a negative
finding. Neither establishes that the Python bug was repaired. No observed jobs
were changed during this audit.

### Earlier implementation checklist

- [x] **Allow human-directed model and reasoning changes.** Add optional job inputs
  `model` and `reasoning_effort`. For each field, use the latest human-directed
  override, then the job input, then the c2ops config default (`codex_model` or
  `codex_reasoning_effort`), otherwise leave it unspecified. Omit unset operation
  inputs so c2ops can apply its defaults. Retain overrides in normal recipe state
  for later agent calls. The resolver applies human guidance; it does not choose
  replacements autonomously. If the new settings fail, show the attempted settings
  and error and ask again. The native fallback form must accept overrides even
  when the resolver's model cannot run. Test precedence, persistence, human direction
  and repeated failure.

- [x] **Return incomplete results to their producing agent.** Use the existing
  Execute → full Validate → Review cycle to request missing content. Remove the
  child-title fallback “Complete the agreed owner request”; require the receiver
  to supply a descriptive title before submission. Audit similar substitutions.
  Make package-probe and resolver titles describe their specific work or blocker.
  Test that incomplete advice returns for correction before child submission and
  that the corrected title reaches the child.

- [x] **Show qualitative scope in the one-pager and measured changes in the final review.**
  Remove numerical code-change estimates and estimate-versus-actual arithmetic.
  In the delivery one-pager, include a table with columns `Cell`, `Core code`,
  `Tests`, and `Docs`. Give each affected cell a row; mark each category `none`,
  `small`, `medium`, or `large` to show whether changes are expected and their
  rough size. Do not require line-count estimates or fixed numeric size thresholds.
  In the merge review, report actual measured additions/removals for core code,
  tests and docs, separately by cell, supported by per-file accounting for the
  actual candidate. Test code includes test frameworks, harnesses, fixtures and
  test implementations. Identify binary/uncountable changes without inventing
  counts, and distinguish completed delegated work from pending work. Have agent
  validation return missing or incomplete reports to Execute, followed by full
  validation. Keep these as human review content using the existing cycle.
  Test missing-report correction, measured counts, per-cell separation and the
  classification of test frameworks as test code.

- [x] **Return child outcomes to the requester before escalating.** Deliver the
  actual job ID, success/failure/cancellation message and selected result/error
  directories to the requesting agent, including after an invalid model report.
  Let it retry, recover, adopt existing work or continue as appropriate. Enter
  resolution only when the requester is stuck/unavailable or its local allowance
  needs renewal. Test all outcomes, existing-child adoption and no duplicate
  submission during report correction. [Plan 1](PLAN_AUDIT_FOLLOWUPS.md#1-return-child-outcomes-to-the-agent-that-requested-the-work).

- [x] **Enter the resolver first for `resume_from`.** Inspect previous work and
  current human direction, recover useful references and actual approvals, then
  enter the stage that has remaining work. Preserve completed effects and run the
  destination's full cycle. Avoid assuming earlier stages ran in the new job.
  Test approved implementation recovery, changed scope, unreadable history and
  publication after a completed merge. [Plan 2](PLAN_AUDIT_FOLLOWUPS.md#2-start-resume_from-in-the-resolver).

- [x] **Preserve diagnostic directories and isolate producers.** Keep each
  child's/task's failure in its own subtree, including wrapped causes and original
  relative paths. Forward all hook failures without flattening names or replacing
  review documents. Prefer native directory references. Test same-named logs,
  nested failures and prepare/publish failure delivery.
  [Plan 3](PLAN_AUDIT_FOLLOWUPS.md#3-preserve-diagnostics-as-separate-directories).

- [x] **Unify configured specialists with the shared Validate activity.** Move
  specialist invocation out of Execute; keep the research hook there. Define the
  fixed stage mapping once, use the common validation prompt/schema, and pass
  configured assessment guidance to general and specialist assessors. Return all
  current findings in one validation result. Required failures return to Execute;
  optional advice has no independent veto. Rerun the full stage cycle, respect
  current human scope, and use its existing correction allowance. No new sign-off
  files or specialist recovery workflow. Test rejection/correction, complete
  findings, native failure delivery and actual hook-guidance consumers.
  [Detailed plan 4](PLAN_AUDIT_FOLLOWUPS.md#4-make-repository-required-reviews-actually-reach-validation).

- [x] **Bound every automatic loop locally and allow explicit renewal.** Use
  positive finite defaults; count only repetitions owned by that loop. Inner
  consultation/child work must not spend the outer loop's allowance. Preserve the
  merge-chase count across stages. A resolver or human can grant more attempts;
  the resolver cannot renew itself indefinitely. Human discussion has no cap and
  does not grant attempts. Test exhaustion, isolation, slow progress and renewal.
  [Plan 5](PLAN_AUDIT_FOLLOWUPS.md#5-bound-each-automatic-loop-independently).

- [x] **Restore concise inspection guidance.** Explain actual task/field
  discovery, exact downloads, pagination, intermediate versus final results,
  restart-help discovery and access errors. Keep detailed data in scratch.
  Test exact retrieval beyond previews and the first inventory page.
  [Plan 6](PLAN_AUDIT_FOLLOWUPS.md#6-add-a-short-inspection-guide-to-new-session-context).

- [x] **Fix missing feedback entry in adaptive3 reviews.** Compare actual UI
  behavior with adaptive2; align feedback/upload field names and supported action
  values, updating all readers together. Keep questions in Review, reject empty
  discussion submissions without an agent call, and preserve repeated resolver
  dialogue. Test real click/type/upload behavior as well as native response
  routing. Highest priority among these follow-ups.
  [Plan 8](PLAN_AUDIT_FOLLOWUPS.md#8-restore-usable-feedback-entry-in-human-reviews).

See [the implementation assessment](IMPLEMENTATION.md) and the separate
[runtime requirements](RUNTIME_REQUIREMENTS.md).
