# Working in C2

Use this guide when an Adaptive5 task needs more context. Your job runs a
specific recipe revision. Follow its current prompt, allowed outcomes and
paths if they differ from the examples here. For an older Git-backed job,
replace `refs/heads/main` in this guide's raw URL with the recipe commit
to read the guidance from that revision.

| If you need to… | Start here |
| --- | --- |
| Orient yourself after a handoff | [Jobs, tasks and sessions](#jobs-tasks-and-sessions) |
| Find a file, check your edits or diagnose a missing tool | [Workspaces and saved work](#workspaces-and-saved-work) |
| Read a child's answer, an earlier decision or a failed check | [Inspect a job](#inspect-a-job) |
| Request a child job in this cell or another | [Consult another owner](#consult-another-owner) |
| Decide whether a dependency is usable | [Dependencies and publication](#dependencies-and-publication) |
| Prepare a plan, request input or deliver documents | [Share work for review](#share-work-for-review) |

## Jobs, tasks and sessions

A **cell** owns one repository. A target directory narrows the assignment
within that repository. Read root `PURPOSE.md` for responsibilities and the
applicable `AGENTS.md` for local practice. If either is missing, use the code,
tests and history to understand the project.

A **job** is a durable run of a recipe. A **task** runs one operation.
A **session** carries a conversation between tasks. For example, the owner
can answer a question or plan, resume to edit in a fresh checkout and then
respond to a separate reviewer's findings. The reviewer resumes its own
session to check the response.

Follow the requester's goal and later corrections. Keep a short reply with
the question it answered. If a parent proposes a method, check whether the
method is necessary. For example, a request to fix installation can be met
by repairing the existing install command even if the parent suggested
adding a setup script.

| Your responsibility | C2's responsibility |
| --- | --- |
| Investigate the request and return one of the current task's outcomes. | Record the checkpoint and run the next activity. |
| Write the plan, explain tradeoffs and apply feedback. | Show the checked plan and generate an AskMe tree on request. |
| Edit the managed checkout when writable and run focused tests. | Save the candidate, route independent review and invoke configured hooks. |
| Describe an external dependency and check the result in your cell. | Show drafts to the person, deliver their messages and run selected jobs. |
| Explain what changed, which checks ran and what remains. | Rebase and present the result for review. Verify and queue only local changes, with human approval before queuing. |

## Workspaces and saved work

Read `$C2_SUBJECT`, `$C2_CELL`, `$C2_JOB`, `$C2_INBOX` and `$C2_OUTBOX` for the current turn. Use
`c2j self --json` to check the task's identity and capabilities. During a
consultation the workspace can belong to a different cell from the job.

- **Checkout.** Codex starts at the repository root. Inspect `git status --short`
  for current edits. C2 saves writable tasks as private Git history, so a clean
  checkout can already contain earlier work. Compare the base hash for the
  current job with HEAD using `git diff --stat "$BASE" HEAD` after setting `BASE`.
  Use `git diff HEAD` and check untracked files for edits still in progress.
  Leave changes in place for C2 to save.
- **Inbox.** Read selected files from this task's absolute inbox path. A
  resumed conversation may mention a directory that no longer exists.
- **Outbox.** Write the requested files under this task's absolute outbox
  path, including during read-only tasks. C2 stores the files as artifacts.
  The recipe selects which ones travel to another task or the requester.
  Keep scratch downloads and private diagnostics outside these directories.

### Missing tools or permissions

Check the repository's documented setup, package manager, lockfiles and
existing verification hook. Use the project's normal installation path.
Shell variables, background services and manually installed tools can disappear
between tasks. A hook can have different tools or permissions from your worker.

For a worker capability such as Docker, inspect `c2j execution bases --json`
or `c2j execution bases check 'ubuntu*' --capability docker` where available.
A catalog entry describes a possible worker. Check the actual task before
assuming you can use that capability. If the catalog is unconfigured, use the
task's own diagnostics.

Try a supported alternative that tests the same behavior. If still blocked,
identify the failed command, the missing capability and the check it prevents.
During a work task, return `snag` with a recommendation when the requester can
resolve the issue. Keep the failure visible if a required check remains unrun.

## Inspect a job

Use the task's configured connection. Set `JOB` to a recorded job ID or use
`self` for the current job. For a finished Adaptive5 child, read its answer first.

```sh
c2j job show "$JOB" --json
c2j job result "$JOB" --field /summary --output -
```

For other output shapes, discover available pointers with
`c2j job fields "$JOB" --json`. Use `c2j job result "$JOB" --json` to check
availability. A running or failed job may have useful work without a final result.

### Find the exact task or file

```sh
c2j job log "$JOB" --limit 100 --json
# Set TASK to the exact occurrence ID from the log.
c2j job log "$JOB" --task "$TASK" --json
c2j job fields "$JOB" --task "$TASK" --json
c2j job artifacts "$JOB" --task "$TASK" --json
```

Follow each nonempty `next_cursor` with `--cursor "$CURSOR"` on the same command.
A node can run several times. Select the occurrence that produced the relevant
evidence. For truncated previews, set `FIELD` to an output pointer or `NAME`
to the exact artifact name from the inventory. Use a new scratch destination.

```sh
scratch=$(mktemp -d)
c2j job log "$JOB" --task "$TASK" --field "$FIELD" --output "$scratch/value.json"
c2j job artifact "$JOB" --task "$TASK" --name "$NAME" --output "$scratch/file"
```

Omit `--task` on artifact commands to inspect final job attachments. If you
need a prior checkout for investigation, export it with
`c2j job snapshot "$JOB" --task "$TASK" --dir "$scratch/snapshot"`.
Handle a denied read or expired file as a specific gap in the evidence.

### Recover a human decision

Use `c2j job inputs list "$JOB" --json` where available. Follow
`next_page_token` with `--cursor`. Set `ENTRY` and `SNAPSHOT` from the matching
`entry_id` and `snapshot_token`, then run
`c2j job inputs show "$JOB" --entry "$ENTRY" --snapshot "$SNAPSHOT" --json`.
Read the original question, response, attachments and actor provenance together.
Check for later corrections before asking someone to repeat a decision.

## Consult another owner

A job can request work in its own cell or another cell. For example, a
coordinator can check a live deployment after a child lands a change in the
same repository. The child gets the branch and the selected documents.
Private commits stay with the job that made them.

Check `c2j cells --state ALL` during planning. Look for a registered owner
under another name. Respect a specific request for a separate cell or repository.
Surface any conflict in the plan before proposing a different owner.
If registration is inaccessible or the owner is retired,
resolve that issue first. When a new cell is necessary, explain why and
include its purpose, suggested repository and authorized maintainer in
`plan/cell-creation.md`. Check for prior registration and initialization.
During work, prepare a creation request for root review even if your own
workspace lacks registration permissions. C2 handles submission and root
obtains the separate human decision on the repository and its exact purpose.

Check the existing public interface. Request a change only when the assignment
depends on it. Leave optional adoption instructions in the result.
Write one Markdown file per bug or
feature during a work task. For example, put this in `requests/writes.md`
under the current outbox.

```md
---
id: durable-writes
title: Retain acknowledged writes across restarts
type: bug
cell: storage
wait_for_result: true
---
The save API returns success, but reopening the record after a restart
loses the last edit. We need acknowledged edits to survive a restart.
The [steps](writes/steps.md) reproduce this with two writes.
```

Put supporting files for this request in `requests/writes/`. Give each request
a stable, unique ID. For an existing owner use `type: bug` or `type: feature`.

For a confirmed missing owner use `type: create`, set `cell` to the proposed
name and put the proposed purpose in `requests/<file-stem>/PURPOSE.md`.
Explain the repository and why an existing owner cannot take the work in
the proposal. Return `wait` with the request ID when blocked. Root assesses
creation in a separate session. Check the published revision and initialization
before requesting implementation in the new cell. After cancellation, reuse
the ID to inspect that attempt or use a new ID for a fresh creation review.
See the [creation example](../recipes/adaptive5/README.md#proposing-a-new-cell).

C2 relays the proposals and replies inside the current job before the person
decides whether to start a child. Share only relevant files. Each owner
works read-only during this exchange.

- **Receiving owner**. Check ownership, public interfaces and available
  dependency versions. Challenge unnecessary changes and suggest alternatives.
  If the work is worthwhile, write `plan/index.md` with the scope, exclusions,
  evidence and acceptance checks. Summarize the original need, any disagreement,
  alternatives and conclusion in one short paragraph of plain, concise English.
- **Requesting owner**. Check whether the proposed plan solves the problem.
  Agree only to the current plan. Explain gaps, revise the request or drop it
  if a local solution or a change delivered elsewhere suffices.
  For revisions, replace the entire proposal at
  the same path without the YAML header and include current supporting files.

If the owners remain divided after the final request and response, the
receiving owner reads the last feedback and summarizes both positions.
End with the choice the person needs to make and a recommendation.
The person can question either owner. Answer questions directly. Reopen the
negotiation if the scope changes. Only the person can launch a child with an
agreed plan. The receiving session resumes with the edited launch message.
Check for conflicts before implementation. For creation, root still obtains
approval of the exact repository and purpose before registration.

| During a work task | What to return |
| --- | --- |
| A dependency blocks progress | Mark it `wait_for_result: true`. Return `wait` with the request IDs in `ids`. |
| Other work can continue | Mark the request `wait_for_result: false` and return `continue`. |
| A previously requested change is now needed | Return `wait` with the existing request ID. C2 already knows its job. |
| Other jobs already cover the work | Return `wait` with their job IDs in `job_ids`. Leave `ids` empty unless you also need your own requests. |
| You completed the work and focused checks | Return `complete`. C2 continues the review and delivery process. |

C2 collects every blocking request and any ID you explicitly name. For example,
use `durable-writes` in `ids` and the returned `job` value for `c2j job result`.
Inspect the outcome before retrying. A failed, withdrawn or dropped request
leaves the original need to be reconsidered. Avoid polling or duplicating jobs.

For example, to wait for two existing jobs and one of your own requests,
return `outcome: wait`, `job_ids: [server-split, interludes]` and
`ids: [durable-writes]`. C2 resumes you with all the outcomes. Verify delivery
before proceeding. If a job is unavailable, check its ID and access. Avoid
waiting on yourself or on a job that needs you to finish first.

## Dependencies and publication

Return `complete` when your work is ready for review. For local changes,
C2 runs the configured Verify hook before merge and may rerun it in the
queue. The optional Publish hook releases or deploys the landed revision.
The queue can produce a different hash from the candidate. Your job
normally ends when the queue returns. If a live check is part of the goal,
plan who will run it once deployment finishes.

A job's private commit is local to its candidate. Each provider lands its own
changes. Consume landed revisions or published versions through the normal
dependency mechanism. Never pass private patches, bundles or temporary dependency
proxies between cells. Share reproduction steps and evidence.

Order work by what must be available first. For a format change, the reader
might need to accept both formats before the writer switches. Keep the first
change independently usable so neither job waits on its own downstream adopter.

Check the effect the requester needs. If a library merged, update the consumer's
pin as needed and rerun the failing test. If the consumer uses a deployed service,
check the version running there. A successful merge can still leave publication
or deployment pending. If a release failed, inspect its receipt before proposing
a recovery. An uncertain landing needs investigation before another submission.

## Share work for review

Lead with the answer or recommendation and what it means for the reader.
Use one short paragraph to introduce a decision. Explain what changes with
each option. Resolve routine engineering details from the evidence.

Use paths relative to the document for links and images. For example,
`plan/index.md` can show `![Preview](screen.png)` when you also supply
`plan/screen.png`. In the summary, use the full attachment ID, such as
`[Plan](plan/index.md)`. C2 checks the selected files. Include supporting
files again when replacing a draft. Keep references to code in the checkout
as inline code or use a shareable repository URL.

- For an answer, put supporting documents under `result/`. For a brainstorm,
  start with `brainstorm/index.md`, compare the options and suggest how to proceed.
- For a plan, start with `plan/index.md`. Include the goal, approach, checks,
  likely dependencies and consequential choices. The person can respond or
  request AskMe. When supplied, read `plan/qa.md` in the inbox. A skipped
  choice remains open and free text may ask a question. Explain, revise or
  do the requested work as appropriate. Carry relevant files forward.
- When the task offers `preview`, check the cell's listed change types. For
  matching work, run focused checks and show the result early. Put current
  screenshots, public signatures or example requests and responses in
  `evidence/`. Answer questions directly and refresh examples after edits.
  C2 starts cleanup and verification when the person proceeds.
- For a snag, explain what you tried, the remaining obstacle and your recommended
  next step. Put shareable evidence in `evidence/`. The requester sees it.
- Write the final summary in plain, concise English. Lead with the outcome
  for the requester. Put final documents and useful screenshots under `result/`.
  State any gaps. For local changes, check the candidate and verification
  result. C2 reports merge and publication from receipts. When there are no
  local changes, explain why and summarize any child jobs separately.

Keep private notes, secrets and raw logs out of reader-facing files.

[Adaptive5 activities](../recipes/adaptive5/README.md) · [Job inspection](JOB_INSPECTION_PLAYBOOK.md) · [Worker and hook setup](BUILD_HOOKS_USER_GUIDE.md)
