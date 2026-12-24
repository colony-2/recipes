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
    T[Triage] -->|Question| A[Answer review]
    T -->|Explore| B[Brainstorm]
    T -->|Clarify| I[Interview]
    T -->|Plan| P[Plan]
    I --> P
    B -->|Make actionable| P
    P --> Q[AskMe alignment]
    Q -->|Revise| P
    Q -->|Aligned| W[Implement and test]
    T -->|Simple| W
    W -->|Dependency| N[Negotiate with receiving owner]
    N -->|Agreed| C[Child starts at plan]
    C -->|Blocking result| W
    W --> R[Cleanup and independent review]
    R -->|Address concerns| R
    R --> V[Rebase and verify]
    V -->|Repair| W
    V --> S[Summarize]
    S --> F[Final human review]
    F -->|Request changes| W
    F -->|Approve merge| M[Merge queue and publication]
    M -->|Changes requested| W
    M -->|Confirmed unmerged| V
    M -->|Failed publish hook| H[Retry publication on the same commit]
    H -->|Published| D
    M -->|Uncertain delivery| Q[Inspect receiver]
    Q -->|Check recorded result| M
    M -->|Delivered| D[Result]
    A -->|Done| D
    B -->|Done| D
```

See the [behavior checks](../../recipe-tests/adaptive5/statements.md) for routing,
review, delivery and upgrades.

## Upgrading a running job

A running job keeps its original recipe until you request a switch. For a
Git-backed Adaptive5 job, start an answer, interview, brainstorm, plan, snag
or final **Request changes** comment with `/upgrade`. Continue with
your feedback in the same comment, for example `/upgrade Compare latency too.`
Use the normal response, such as **Iterate** or **Submit**. The next review
offers the shown commit, the latest main at reply time or the current workflow.

[The checkpoint](checkpoint.yaml) checks the selected commit before passing
control to [its continuation](continue.yaml). The same owner resumes at the
next activity with the submitted answers, current files and child job IDs.
Keeping the current workflow or failing the compatibility check continues
locally. A failure after takeover stays with the new workflow.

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
the URL of [Working in C2](../../guides/WORKING_IN_C2.md) for on-demand help.
The guide follows `main`. The running job's task and schema determine what it
can do. Resuming a session keeps its original instructions.

Each task gets the current workspace and its own inbox and outbox.
Codex starts in the Git worktree.
Use `{{ context.environment.op.inbox }}` and `{{ context.environment.op.outbox }}`
in prompts so artifact paths resolve outside the checkout. The caller supplies `username` if
known. A child request identifies the sending cell through `requester_cell`.

| Triage outcome | Next activity |
| --- | --- |
| `answer` | Show the answer. A follow-up goes back to triage with the same owner. |
| `interview` | Collect one reply to the owner's questions, then plan. |
| `brainstorm` | Show the index and supporting documents. Iterate, make actionable by planning, or finish with the documents. |
| `plan` | Generate an AskMe tree, collect one submission and revise the plan. Repeat only when the owner returns `iterate`. |
| `simple` | Go directly to implementation. |

[Plan alignment](plan.yaml) uses the [checked plan files](questions.yaml) to
generate an AskMe tree and attaches the documents behind the questions.
The owner receives the applicable
answers and comments in `plan/qa.md` under the current inbox. Configure `ask_model`, the
`ask_api_key` secret and, for a compatible gateway, `ask_api_base_url`.
Generation errors surface in the job. The owner uses separate Codex credentials.

## Documents and screenshots

The summary should make sense on its own. Put requested documents, examples
and useful screenshots beside the brainstorm or plan index. AskMe reads the
Markdown. Reviewers can open all the supporting files. For a direct answer,
put attachments under `result/` for both the answer review and final result.

[Work turns](work.yaml) put shareable material in `evidence/`. A snag shows
these files with the owner's question. Cleanup checks the evidence and captures
real screenshots for visible changes, including desktop and mobile views when
relevant. The owner checks the final candidate and puts current deliverables in
`result/`. Only that selection goes into the published result. If a screenshot
or requested file is missing, the owner should say so.

### Local links

The [link checker](review-links.yaml) runs before human review, before AskMe
reads a plan and before a final submission reaches the queue. It uses cmark
and Python to inspect the summary and every selected Markdown and HTML file.
It checks links and images against the files the reader will receive. It skips
code examples, same-page fragments and external URLs. Plain messages without
attachments or link syntax need no worker.

Use attachment IDs in the summary, such as `[Plan](plan/index.md)`. Inside
`plan/index.md`, use `![Preview](images/page.png)` and include
`plan/images/page.png`. Files in the checkout or a previous draft do not count.

If a link fails, [the document step](documents.yaml) gives the author one
read-only turn to correct the summary or supply changed and missing files.
It retains unchanged attachments and checks the combined selection again.
An unresolved error stops delivery and identifies the source and target.
Recorded negotiations have no single author, so a failed check stops the
review without rewriting the discussion.

## Requests to other cells

Use one top-level Markdown file per bug or feature in the work turn's
`requests/` folder. Here is an example for `requests/writes.md`.

```md
---
id: durable-writes
title: Retain acknowledged writes across restarts
type: bug
cell: storage
need: now
---
After a restart the last acknowledged write disappears. See requests/writes/steps.md.
```

Place supporting files for that request in `requests/writes/`. The receiving
owner inspects its repository read-only inside the requesting job. Each request
starts a fresh receiving session. If it raises concerns, the original owner
can revise the body or drop the dependency. Each owner resumes its own
session during the exchange. After `negotiation_limit` assessments without
agreement (default 3), the requester sees the dialogue and both sides' files.
They can drop the dependency or give guidance for another bounded exchange.

Only an agreed bug or feature starts a child job. The receiving owner resumes
its final negotiation session there, with the agreed request and its evidence.
Its first task is `initial_plan`, followed by the usual AskMe alignment and
implementation. The requesting owner keeps its own session in the parent job.
An ordinary request without a negotiation checkpoint still starts in triage.

C2 remembers IDs, submits the batch before waiting
and collects every `need: now` job plus any IDs the owner explicitly names.
Dropped requests never start a job or a wait. Use the separate
[cell creation workflow](../../create.yaml) to add a cell.

## Implementation and delivery

The owner can report a snag with options, continue, wait for request IDs or
finish. A snag brings the requester's reply back to the owner.

The first complete implementation goes through cleanup, independent review,
the owner's written response and resolution by the same reviewer. The owner
then records durable team knowledge. After a repair, C2 compares the work with
the last reviewed commit. More than `review_threshold` added and removed lines
(default 20), a binary change or a missing baseline triggers another review cycle.

C2 rebases, runs the cell's verification hook and asks the owner for a summary
and commit message. Set `require_verification` to require a passing hook.
The final review presents that summary and the checked result documents and
screenshots. Each implementing cell gets its own review, including child jobs.

- **Approve merge** sends the reviewed work to the queue. Only a human reply
  can do this. The final result includes the same files and adds the queue outcome.
- **Request changes** requires a comment. The same owner resumes implementation
  with the feedback and reviewed files. Revised work goes through verification
  and a new final review, even for a small correction.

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

[Retry checks](retry.yaml) count returns to implementation after a continuation
or cell work, repeated reviewer objections, and rebase, verification or queue
failures. The first attempt and a normal review consume no retries. With
`retry_limit: 3` the third return pauses before the next attempt. The owner
reports what happened and suggests a next step. Continue resets the counter
and resumes the pre-report checkpoint with the human's comment. Stop records
a withdrawal and the human receipt, without merging. The report session is
never used for further work.
Publication uses the same limit with a separate count for the whole batch.

Run `c2j test run --directory recipe-tests/adaptive5` for the
[behavior checks](../../recipe-tests/adaptive5/statements.md). The tests
script Codex and AskMe responses. Delivery fixtures use local Git repositories,
a cross-cell child job, a queue receiver and real cell hooks.

The [Git upgrade tests](../../recipe-tests/checks/workflow_upgrade.py) run
against a local mirror with immutable sender and receiver commits. Run
`python3 recipe-tests/checks/workflow_upgrade.py --out-dir /tmp/upgrade-tests`
to exercise the Adaptive4 handoff contract and Adaptive5's own upgrade path.
