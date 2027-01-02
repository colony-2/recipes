# Adaptive5

[adaptive5.yaml](adaptive5.yaml) is the entry point. Read its states in
order to see each prompt, its allowed outcomes and where they lead. Two smaller
workflows handle a [batch of cell requests](cells.yaml) and [one discussion](discuss.yaml).
The public [build entry point](../../build.yaml) runs Adaptive5 for every new build.

To try a question with the pinned c2j, run

```sh
c2j submit --advanced-recipe-file ./recipes/adaptive5/adaptive5.yaml --title "Project layout" \
  --inputs-json '{"username":"Sam"}' --run --embed "Where do the integration tests live?"
```

**Each implementation needs human approval before it enters the merge queue.**
Use a disposable cell for experiments. Queue receivers and child jobs load recipes
from the source repository and ref, so those files must be available there.

The public build rejects reserved releases, direct merges, recovery by job ID,
custom legacy iteration limits and delivery grants for a different branch or
effect. Use an older pinned build for those workflows. Use `retry_limit` for
progress checks in Adaptive5.

## Build process

```mermaid
flowchart TD
    In[Request or response] --> O[Owner]
    O -->|Answer or options| A[Read and discuss]
    A -->|Done| D[Result]
    A -->|Respond| O
    O -->|Plan| P[Read the checked plan]
    P -->|Respond| O
    P -->|Proceed to implementation| I[Same owner implements and tests]
    I -->|Matching change| Preview[Show current examples and focused checks]
    O -->|Matching change| Preview
    Preview -->|Respond| O
    Preview -->|Proceed to verification| R
    I -->|Completed work| R
    I -->|Dependency| N
    I -->|Needs direction| O
    P -->|Generate AskMe questions| Q[Guided interview]
    Q -->|Submit| O
    Q -->|Empty or failed| P
    O -->|New dependency| N[Target evaluates request]
    I -->|Existing jobs| W[Wait for all requested jobs]
    O -->|Existing jobs| W
    W -->|Check results| O
    N -->|Plan or objection| E[Requester checks the response]
    E -->|Clarify or revise| N
    E -->|Local solution| O
    E -->|Agreement| H[Human reviews summary and plan]
    E -->|Still divided at the limit| S[Target summarizes the disagreement]
    S --> B[Human resolves disagreement]
    B -->|Discuss with either owner| N
    H -->|Reopen scope| N
    H -->|Start root creation review| Root[Root confirms repository and purpose with human]
    Root -->|Decision and initialization receipt| O
    H -->|Start agreed work| C[Child implements selected plan]
    C -->|Dependency result| O
    O -->|Completed work| R[Clean, remember and review]
    R -->|Material change to previewed behavior| Preview
    R -->|Follow-up for another cell| N
    O -->|Every five returns across activities| Progress{Making progress?}
    Progress -->|Yes| O
    Progress -->|Stalled or at safety limit| Pause[Human reviews the blocker]
    Pause -->|Respond| O
    Pause -->|Stop| Withdraw[Withdraw without merging]
    R --> T{Local changes after rebase?}
    T -->|No| U[Review completion summary and documents]
    U -->|Respond| O
    U -->|Accept Completion| D
    T -->|Yes| V[Verify]
    V -->|Repair| O
    V --> F[Review verified candidate]
    F -->|Respond| O
    F -->|Approve merge| M[Queue and publish]
    M -->|Confirmed unmerged| T
    M -->|Uncertain| Inspect[Inspect receiver]
    Inspect --> M
    M -->|Delivered| D
```

See the [behavior checks](../../recipe-tests/adaptive5/statements.md) for routing,
review, delivery and upgrades.

## Upgrading a running job

At an open decision choose **Update workflow** to switch recipes and return
to that same decision. You can also ask the owner in ordinary language, for
example “Use the latest workflow for this job.” The owner can recognize this
in replies to either cell. A dependency upgrade is ordinary work.

The legacy `/upgrade` shortcut still accepts surrounding whitespace. Include
other instructions after it to pass them on once. AskMe retains one Submit
action for the question tree. Use its comment to request a switch along with
your answers. A switch alone never launches a proposal or approves a merge.
It cannot interrupt a running operation or wake a job waiting on a dependency.

The revision review offers the shown commit, the latest main at reply time
or the current workflow. [The checkpoint](checkpoint.yaml) checks the
selected commit before passing control to [its continuation](continue.yaml).
A negotiation keeps both sessions, the open offer and dispatched siblings.
A progress review keeps the working session. Queue recovery checks the same
receiver and candidate. Declining or failing the compatibility check continues
locally. Once takeover starts, any failure stays with the new workflow.
Older pinned workflows retain their original ways of requesting a switch.

For an Adaptive4 job, ask its owner to upgrade the workflow and continue the
original work, then select a revision. Its [existing receiver address](../adaptive4/continue.yaml)
starts a fresh Adaptive5 owner because the old session expects a different
activity protocol. The worktree, assignment, previous decisions, documents and
child jobs stay with the job. The new owner reads the saved record in
`continuation/adaptive4.json` in its inbox. A reserved release, outstanding
release review or hold, direct merge or recorded landing can require finishing
on Adaptive4. A workflow switch by itself never completes the assignment.

## What the owner sees

[turn.yaml](turn.yaml) starts or resumes a session. New sessions receive shared
instructions about cell ownership, saved work and C2's responsibilities, plus
the URL of [Working on a C2 job](../../runtime/README.md) for on-demand help.
The guide follows `main`. The running job's task and schema determine what it
can do. Resuming a session keeps its original instructions.

The job body and each written reply reach the same writable owner unchanged.
A subject alone can open the job. With a body, the subject is available in
`$C2_SUBJECT`. Each task gets fresh `$C2_CELL`, `$C2_JOB`, `$C2_INBOX` and
`$C2_OUTBOX` values. The Git checkout is the working directory. The inbox
holds the current decision, corrections, plan and selected evidence.
Automatic tasks such as independent review have their own prompts.

When asking for a decision, the owner briefly recalls the goal, what changed
since the last exchange and why the person is needed now. It separates the
person's direction from suggestions by a reviewer or another owner, explains
the consequence and recommends a next step. Simple questions get direct answers.
The recipe's `desc` fields name the activities. They do not send messages.

| Owner outcome | Next activity |
| --- | --- |
| `answer` | Display the answer. A follow-up keeps the current decision, documents and candidate available. |
| `interview` or `snag` | Ask for a needed decision with a suggested course of action. |
| `brainstorm` | Present the index and supporting documents. Respond to discuss or request work, or finish with **Done**. |
| `plan` | Show the checked `plan/index.md` and its supporting documents. |
| `upgrade` | Request a workflow switch on a human reply and keep the pending decision open. |
| `askme` | Generate questions only on an explicit request about the displayed plan. |
| `continue` or `wait` | Continue unfinished work or wait for request IDs and existing job IDs. |
| `preview` | Show the current change for feedback before cleanup, independent review and verification. |
| `complete` | Check the work and present the result for completion or merge. |

A plan or brainstorm needs its own current index. If it is missing, C2 gives
the same owner one read-only turn to supply it or ask the actual question.
Only files from this attempt and its correction can make up the new document.
An unanswered question or a second omission leaves **Respond** available.
The working changes and feedback survive. The previous merge or plan decision
cannot be accepted from this review. A healthy turn takes no extra step.

On a clarification the owner writes the entire current message. The previous
exchange stays in history. The approved candidate and original delivery
summary survive a change in explanation. In a cell discussion the owner
answering the question becomes the current speaker.

**Respond** can ask a question, adjust the plan or request work. The owner
chooses the activity from the message. No separate classification turn runs.
**Proceed to implementation** opens an editable request to implement and test
the displayed plan. If the plan includes a creation brief, the draft proposes
preparing that dependency first. The owner gets the submitted text verbatim.
Editing it into a question lets the owner answer in the same review. Merge
still requires its own decision.

Every action that sends a message to an owner has an editor. The draft belongs
to that action and the operator can replace it. Framework actions such as
**Done**, **Accept Completion**, **Approve merge** and **Generate AskMe questions** need no message.
Autonomous checks and repairs still have their own instructions.

**Generate AskMe questions** uses the [displayed plan](plan.yaml) directly.
The owner receives the active answers in `plan/qa.md` along with the exact
comment, or the readable Q&A alone. Skip leaves a choice open. Failed or empty
generation returns to the readable plan. Revised plans require a fresh request.

For [question generation](questions.yaml), set `ask_model`, the `ask_api_key`
secret and, for a compatible gateway, `ask_api_base_url`. Reading, discussing
and implementing a plan work without those settings.

## Preview changes before verification

Set the non-secret JobDB cell configuration key `build_preview` to an array
of change descriptions. Choose the entries that matter for this cell. For
example, a cell that owns a UI and public interfaces could use the following
JSON value.

```json
[
  "Visible changes to the job list and review screens",
  "Changes to the public Go API used by other cells",
  "Changes to REST request or response formats"
]
```

An absent key or `[]` keeps the usual flow. Use `["All implementation changes"]`
to preview every implementation. To try it for a single job, add
`--config-json '{"build_preview":["Visible UI changes"]}'` to `c2j submit`.
A child job reads its own configuration.

The [settings task](preview-settings/op.yaml) reads the list once when
Adaptive5 starts. The owner sees it in the initial instructions and decides
whether any entry applies to the actual change. The outcome description
also carries the list for sessions resumed from negotiation or an upgrade.
The categories are ordinary language. No file patterns or separate classifier
are required.

The owner runs focused checks and returns `preview` with a short summary and
current examples under `$C2_OUTBOX/evidence/`. For example, capture the
affected screen, show a Go signature and caller, or compare REST requests
and responses. Include `evidence/index.md` to choose the opening document.
Otherwise the first file by name opens. Explain any missing evidence.

- **Respond** sends your words to the same owner. Questions keep the
  preview open. Edits replace the examples in the next revision. You can
  repeat this exchange without spending progress attempts.
- **Proceed to verification** starts cleanup, independent review, rebase
  and the usual checks. The reviewer can compare the work with the preview.
  Material changes during repairs can reopen preview. Merging still needs
  a separate **Approve merge** decision on the verified result.

## Documents and screenshots

The summary should make sense on its own. Put requested documents, examples
and useful screenshots beside the brainstorm or plan index. AskMe reads the
Markdown. Reviewers can open all the supporting files. For a direct answer,
put attachments under `result/` for both the answer review and final result.

Adaptive5 uses each document's exported path as its inbox path. A hook can
export `mac/evidence.tar.gz` and `linux/evidence.tar.gz` even when both producers
called their file `evidence.tar.gz`. The stored references still identify the
original files.

[Work turns](work.yaml) put shareable material in `evidence/`. A snag shows
these files with the owner's question. Cleanup checks the evidence and captures
real screenshots for visible changes, including desktop and mobile views when
relevant. The owner checks the final candidate and puts current deliverables in
`result/`. A clarification can add a new result document without replacing a selected file. If a screenshot
or requested file is missing, the owner should say so.

### Local links

The [link checker](review-links.yaml) runs before human review, before AskMe
reads a plan and before a final submission reaches the queue. It uses cmark
and Python to inspect the summary and every selected Markdown and HTML file.
It checks links and images against the files the reader will receive.
It flags workspace paths used as citations, including in inline code.
It skips ordinary code examples, same-page fragments and external URLs.
Plain messages without attachments or link syntax need no worker.

Use attachment IDs in the summary, such as `[Plan](plan/index.md)`. Inside
`plan/index.md`, use `![Preview](images/page.png)` and include
`plan/images/page.png`. Files in the checkout or a previous draft do not count.

If a link fails, [the document step](documents.yaml) gives the author one
read-only turn to correct the summary or supply changed and missing files.
It retains unchanged attachments and checks the combined selection again.
An unresolved error blocks delivery and identifies the source and target
for recovery. Recorded negotiations have no single author, so a failed
check blocks the review without rewriting the discussion.

## Waiting for existing jobs

If other jobs already cover a dependency, give the owner their IDs and say
what must be true before work continues. For example, “Wait for server-split
and interludes to finish. Verify both changes landed before measuring performance.”
The owner can return this from any work turn.

```json
{"outcome":"wait","summary":"Waiting for both changes.","ids":[],"job_ids":["server-split","interludes"]}
```

Use `job_ids` for existing jobs in the same tenant and `ids` for this job's
cell requests. Both lists can be used together. C2 starts any approved requests,
checks each distinct job and waits for all outstanding results through JobDB.
The same owner resumes with the relevant job IDs, inspects the results
and continues toward the requested outcome. C2 retains receipts internally. No new proposal, job or review is
needed to wait. External jobs stay out of the child list.

Check that each prerequisite was delivered. A failed, cancelled, withdrawn
or unavailable job leaves the dependency unresolved. If C2 follows a recorded
replacement, the receipt shows which job supplied the result. An invalid ID
or an attempt to wait on the current job comes back to the owner for correction.

## Child jobs

An owner can request work in its own cell or another cell. This also applies
to the owner of a child job. For example, one Infra job can coordinate client
checks while another Infra job lands a deployment change. A child starts from
the branch with the selected documents. The parent's private edits stay with
the parent. In the same cell, the review labels distinguish requester and reviewer.

Check `c2j cells --state ALL` and existing responsibilities when planning
work in another cell. Check existing creation and registration first.
Resolve unavailable registry lookups and retired or initializing cells before proposing
work there.

For an existing cell, request only a bug fix or feature that this assignment needs. Put optional
downstream adoption advice in the result. Use one Markdown file per request in the
`requests/` folder. Here is an example for `requests/writes.md`.

```md
---
id: durable-writes
title: Retain acknowledged writes across restarts
type: bug
cell: storage
wait_for_result: true
---
After a restart the last acknowledged write disappears. See [steps](writes/steps.md).
```

Include the person's applicable constraints in the request, especially the
order of work and exclusions. Place supporting files in `requests/writes/`.
C2 gives the receiving owner
only this request and its supporting files. Each owner works read-only in its
own session and workspace inside the requesting job.

1. The receiving owner checks whether the change belongs in its cell and
   whether a smaller solution would work. It can challenge the proposal or
   write a plan in `plan/index.md`. Supporting drafts belong under `plan/`.
   A separate outbound request stays private until the receiving cell proposes
   it during implementation.
2. The requester checks the response against its need. It can agree to that
   plan, clarify the need, replace the proposal or drop an unnecessary
   dependency. If the work landed elsewhere, check whether it satisfies the
   need. Dropping the request retires the offer and returns to work.
3. Once both owners agree, the person sees the receiving owner's short
   explanation of the original request, pushback, alternatives and conclusion.
   The plan is the primary attachment. The request and evidence remain available.

For example, a storage owner might write the following.

> The editor needs saved changes to survive a restart. We considered letting
> it read Storage's private journal. That would tie the editor to a file
> format we may change. Instead, Storage will flush each write before
> confirming it and test recovery after a restart.

**Discuss with storage** and **Discuss with root** open blank editors when
root is the requester. Each owner receives the exact question with the current
documents. Clarifications preserve the agreed plan. A challenge or revision
reopens negotiation. Only the current agreed plan can launch work.

During discussion, each owner receives the human messages and replies it
has missed in `c2/scope.json`. The file identifies the speaker and recipient.
The current direct message stays verbatim in the prompt. Each owner can
challenge a human instruction. If the target recommends a different course,
it records the difference in `departure`. C2 highlights it in the launch
review. The requester should challenge a reversal that the target hasn't
disclosed. Neither owner's agreement can authorize a launch.

The child and returning requester keep the human decisions, including the
edited launch message, for implementation and independent review. Each
child gets only its own discussion. Historical attachments, receipts and
other cells’ proposals stay out of this context. If a target cannot supply
its plan index after one correction, the review offers discussion with
either owner and withholds launch.

C2 checks links in the receiving owner's summary and selected files together
before the requester considers the offer. A broken link goes back to its
author once. Both owners, the person and the child use the corrected plan.
If a link still fails, the person can discuss the original request with
either owner. Launch stays unavailable until a valid plan is agreed.

Each round pairs a request with the target's response. The original
request starts round one. The default `negotiation_limit` of 3 allows three
requests and three responses. The requester can accept the last response
or withdraw the dependency.

If disagreement remains, the target reads the final requester feedback and
current files. It writes a short summary of both positions, alternatives,
its recommendation and the decision needed. This adds no negotiation round.
The person can question either owner or ask the requester to drop the
dependency. Launch stays unavailable until the owners agree.

**Start storage work** opens an editable implementation message. The child
resumes the receiving session with that message and the reviewed documents.
It checks for conflicts before editing and gets its own final review.

Each selected job starts immediately. After submitting the batch, C2 waits
for requests marked `wait_for_result: true` and any named in `ids`. Use
`false` for independent work and return `wait` with that ID when needed.
For multiple proposals C2 adds the position in the batch, earlier launches
and whether the requester needs this result. These facts come from the
requester's records. The target sees only its own proposal and supporting
material. A launch establishes that a job started. Delivery needs a result.
Resumed owners can still use `need: now` or `need: later`. Supply only one
spelling per request.

### Proposing a new cell

During planning, explain the missing boundary in `plan/cell-creation.md`.
During work, use the same outbound directory. For example, put this proposal
in `requests/search.md` and the proposed initial contents of the new repository
in `requests/search/PURPOSE.md`.

```md
---
id: create-search
title: Create a search cell
type: create
cell: search
wait_for_result: true
---
Review the [proposed purpose](search/PURPOSE.md) for github.com/example/search.
The catalog owns product records. Search would own indexing and ranking.
```

Root evaluates the proposed boundary in the same negotiation. If root
also requested the change, **Discuss with root as requester** and **Discuss
with root as reviewer** reach separate sessions.

**Start root creation review** opens an editable message. The
[creation workflow](../create/README.md) resumes the reviewing session in a
root-owned job with the agreed plan, proposal and purpose. Root rechecks
ownership and presents the exact repository and initial purpose for human
approval before registration. The requesting owner needs no registration
permission. The proposed cell needs no workspace during negotiation.

Wait for successful initialization before proposing product work in the new
cell. The owner gets the creation job ID. Inspect its disposition, published
revision and initialization records before relying on the cell. A rejected proposal, failed publication or missing
revision leaves the dependency unresolved. Reuse the creation ID to check it.
After cancellation the old ID still points to that attempt. A new ID can
propose the same name for fresh Root review.
When a single cell is renamed during creation review, the request keeps its
ID. After approval and successful initialization, `creation` names the
published cell and `requested_creation` records the original name. The owner
must correct any new requests that still target the old name before dispatch.
Use a separate feature request for the implementation.

## Implementation and delivery

The owner can report a snag with options, continue, wait for requests or jobs, or
finish. A snag brings the requester's reply back to the owner.

The first complete implementation goes through cleanup and any warranted
team memory updates. A separate reviewer checks the entire diff against
the assignment, plan and corrections. Both owners and reviewers check the
normal entry point, its defaults and comparable features. The owner should
challenge a proposed prerequisite that defeats the goal. The reviewer should
identify the concrete remaining defect or risk when requesting more work.
Before introducing a switch, permission check, endpoint or setup step,
compare the usual path with similar operations and establish why this
change needs it. Preserve existing safeguards and call out broader policy
concerns separately. Explain a conflict before changing the requested default.

For a dependency, check what the receiving cell delivered against the agreed
behavior and its use here. The independent reviewer gets child IDs, statuses
and merge hashes in `c2/children.json` when available. Separate gaps in the
delivery from incidental findings. An optional improvement alone should
never hold up acceptance.

While addressing review, the owner writes `review/response.md`. It can also
propose follow-up work under `requests/` using a fresh ID and the usual
`wait_for_result` rule. The proposal explains the expectation, the observed
result and the impact. Only the request and its supporting material go to
the other cell. The owners negotiate and a human decides whether to launch.
The requester can drop a waived finding. The owner then checks the outcome
and the next independent review sees the updated decisions and child records.

After a repair, C2 compares the work with
the last reviewed commit. More than `review_threshold` added and removed lines
(default 20), a binary change or a missing baseline triggers another review cycle.

C2 rebases and compares the resulting Git tree with the base. Each cell gets
its own final review with a plain English summary, checked documents and
screenshots. Aim for a short paragraph that tells the person what changed,
what remains open and what acceptance does. Keep detailed counts and routine
checks in the supporting files. Only a human can accept completion or approve a merge.

| Local changes | Child jobs started | Final action |
| --- | --- | --- |
| None | No | **Accept Completion (no changes)** |
| None | Yes | **Accept Completion** |
| Yes | Either | **Approve merge** |

With no local changes, C2 skips the cell's verification hook, merge queue and
publication. Accepting delivers the summary and files. The owner explains why
no local edits were needed and reports any child outcomes separately. A proposal
withdrawn before dispatch does not count as a child job.

For local changes, C2 runs the verification hook. Set `require_verification` to
require a passing hook for these changes. The owner gets current reports under
`verification/` and prepares the summary and commit message. **Approve merge**
sends the reviewed work to the queue. Receipts identify the merged revision,
branch and publication status.

**Respond** sends your words to the same owner. A question leaves the decision
open. Revised work gets a fresh comparison and review, even for a small correction.

### When the merge queue fails

[The queue](queue.yaml) uses Adaptive4's receiver to land and publish a batch.
An ordinary conflict or validation rejection returns to the owner for repair.
When a receiver fails without returning a result, Adaptive5 checks its task log.

- **Before merge**, the receiver must have accepted the exact submitted bundle
  and never attempted a merge. Adaptive5 fetches the target branch and checks
  that both the submitted commit and Change-Id are absent. It then refreshes
  upstream, rebases, verifies, and asks for fresh merge approval. A busy branch
  rejection uses the same path. The owner repairs any rebase or verification failure.
- **After merge**, only the receiver retries a failed publish hook. It uses the
  same merged commit and original request for all callers. At the retry limit a
  human can retry publication alone or leave the batch merged but unpublished.
  Stopping leaves delivery unsuccessful.
- **After publication**, a lost return can be recovered from the receiver's
  recorded receipt. The merge, publication source and caller's Change-Id must
  agree with the target history.
- **Uncertain delivery** pauses for inspection of the named receiver. Check
  its result again or provide the job ID of a restarted receiver. Both options
  check the existing contribution without submitting another merge. A submission
  with no receiver ID still fails closed.

### When an activity fails unexpectedly

For example, the owner usually repairs a failed verification. If C2 cannot
even start that repair, [recovery](recovery.yaml) opens a temporary, writable
session. It gets the original request, failed activity, error and the owner's
initial instructions for context. It can inspect the job history without
loading the owner's session or the inbox that may have caused the failure.

- **Resume** sends the helper's findings and any repair back to the last
  saved owner session. The owner reads `c2/recovery.json` and optional files
  under `recovery/`. If the opening turn failed, the owner starts with the
  original request in the report.
- **Retry** repeats a safe activity with its original inputs. A changed
  checkout or interrupted batch goes to the owner for inspection. Recovery
  never dispatches a batch again, transfers a workflow or submits a merge.
- **Intervene** asks for a human decision. Use **Respond** to discuss it,
  **Resume owner** to edit and send instructions, **Update workflow** to
  switch revisions, or **Stop without merging** to withdraw.

Each activity gets one helper attempt between human decisions. A failed
helper or immediate failure on return also goes to the person. Cancellation
still stops the job. Configuration checks, workflow transfer and delivery
retain their own error handling.

### When work keeps coming back

[Progress checks](retry.yaml) run after **five returns to work** by default.
An unfinished implementation, a request for changes and an integration
failure all count toward the same window. Changing activities keeps the
window open. Collecting a new child receipt or waiting for a running job
costs no attempt. Checking an already settled job counts as a return to work.
New human guidance starts a fresh count.

The owner assesses the recent checkpoints in a read-only branch of its
session. It compares the changes, tests and delivery evidence with the
original request and any corrections.

- **Continue** when the work is advancing and there is a viable next step.
  C2 records the assessment and starts a fresh window. Work resumes at the
  original checkpoint without adding the assessment to the owner's prompt.
- **Intervene** when progress stalls or a human decision is needed. The
  report explains what changed and recommends an action. **Respond** returns
  the person's exact words and the report to the original session.
  **Stop without merging** records a withdrawal and the human receipt.

After four windows without new guidance (20 returns by default), the owner
must ask for a decision. The merge queue still pauses after three failed
attempts by default. Publication counts its attempts separately for the
batch. A positive `retry_limit` overrides both the window length and queue
limit. Zero selects the defaults.

Run `c2j test run --directory recipe-tests/adaptive5` for the
[behavior checks](../../recipe-tests/adaptive5/statements.md). The tests
script Codex and AskMe responses. Use [owner evaluations](../../recipe-tests/adaptive5/owner-evaluations.md)
to assess how a model chooses those outcomes. Delivery fixtures use local Git repositories,
a cross-cell child job, a queue receiver and real cell hooks.

The [Git upgrade tests](../../recipe-tests/checks/workflow_upgrade.py) run
against a local mirror with immutable sender and receiver commits. Run
`python3 recipe-tests/checks/workflow_upgrade.py --out-dir /tmp/upgrade-tests`
to exercise the Adaptive4 handoff contract and Adaptive5's own upgrade path.
