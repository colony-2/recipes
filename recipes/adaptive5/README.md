# Adaptive5

[adaptive5.yaml](adaptive5.yaml) is the entry point. Read its states in
order to see each prompt, its allowed outcomes and where they lead. The only
other Adaptive5 state machine dispatches [cell requests](cells.yaml).
The public [build entry point](../../build.yaml) selects Adaptive5 by default.

To try a question with the pinned c2j, run

```sh
c2j submit --advanced-recipe-file ./recipes/adaptive5/adaptive5.yaml --title "Project layout" \
  --inputs-json '{"username":"Sam"}' --run --embed "Where do the integration tests live?"
```

**Implementation proceeds to merge and publication automatically.** Use a
disposable cell for experiments. Queue receivers and child jobs load recipes
from the source repository and ref, so those files must be available there.

## Upgrading a running job

A running job keeps its original recipe until you request a switch. For a
Git-backed Adaptive5 job, start a review comment with `/upgrade`. Continue with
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

[turn.yaml](turn.yaml) starts or resumes a session. Each task gets the current
workspace and its own inbox and outbox. Codex starts in the Git worktree.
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

[Plan alignment](plan.yaml) sends the current Markdown files to AskMe and
attaches the documents behind the questions. The owner receives the applicable
answers and comments in `plan/qa.md` under the current inbox. Configure `ask_model`, the
`ask_api_key` secret and, for a compatible gateway, `ask_api_base_url`.
Generation errors surface in the job. The owner uses separate Codex credentials.

## Implementation and delivery

[Work turns](work.yaml) can report a snag with options, continue, wait for
request IDs or finish. C2 submits new requests together, remembers their IDs
and waits for all requests marked `now` and any explicitly named IDs. Creation
goes to the root cell. A snag brings the requester's reply back to the owner.

The first complete implementation goes through cleanup, independent review,
the owner's written response and resolution by the same reviewer. The owner
then records durable team knowledge. After a repair, C2 compares the work with
the last reviewed commit. More than `review_threshold` added and removed lines
(default 20), a binary change or a missing baseline triggers another review cycle.

C2 rebases, runs the cell's verification hook and asks the owner for a summary
and commit message. Set `require_verification` to require a passing hook.
[The queue](queue.yaml) uses Adaptive4's existing receiver to land and publish
once. Rejected changes return to the owner with evidence. An unconfirmed
landing or failed publication stops the job for inspection.

Run `c2j test run --directory recipe-tests/adaptive5` for the
[behavior checks](../../recipe-tests/adaptive5/statements.md). The tests
script Codex and AskMe responses and isolate cross-cell dispatch. The delivery
fixture uses local Git repositories, a queue receiver and real cell hooks.

The [Git upgrade tests](../../recipe-tests/checks/workflow_upgrade.py) run
against a local mirror with immutable sender and receiver commits. Run
`python3 recipe-tests/checks/workflow_upgrade.py --out-dir /tmp/upgrade-tests`
to exercise both generations of senders.
