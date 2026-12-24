# Inspect a job without guessing its outputs

Use inspection to answer a specific question: what failed, what a task produced,
or which saved work is useful. These commands read persisted records; they do not
execute or replay the job. Routine inspection does not require a human decision.
Adaptive5 points new owners to [Working in C2](WORKING_IN_C2.md).

## Find the job and task

Inside a task, `self` selects the current job. `c2j job list --json` lists
backend-visible jobs in the selected tenant; `--parent JOB` selects direct
children. `c2j self` reports `jobs.inspect`. Reads follow existing JobDB read
permissions for the task, independently of submission permission, including
parent, sibling, unrelated, and terminal jobs. Use the supplied task connection.
Do not infer a denial from a job's relationship to the current job.

For a missing input, follow producer job/task/artifact references in the handoff
first. Discover the task and select the required file; do not copy every document
or ask the human to locate something already retained. If access is actually
denied or bytes expired, preserve that exact result. A report can record specific
unavailability when its assignment permits it; a required unresolved input goes
back to the owner. Neither case proves the underlying product works.

```sh
JOB=self                         # Or a known producer job ID.
c2j job show "$JOB" --json
c2j job log "$JOB" --json
```

Continue while the log returns a nonempty `next_cursor`. Use that opaque value
as `--cursor` on the next call. Check the selected dispatch as a whole. Read the
preceding owner choice, the concrete op and the next result, then compare them
with receiver receipts. A policy rejection before dispatch can be corrected
and submitted normally. For a sent merge request with a missing reply, reconcile
the receiver before resubmitting. An empty child list establishes neither case.

Read task paths, statuses, errors, and attempts. Set `TASK` to the exact `id` of
the relevant entry. Node names and chapter numbers are not task selectors.
Quote the ID; repeated executions of a node have distinct IDs. If needed,
`c2j job story "$JOB" --json` gives the recorded execution scopes.

## Discover fields, then retrieve values

```sh
c2j job log "$JOB" --task "$TASK" --json
c2j job fields "$JOB" --task "$TASK" --limit 25 --json
```

These return details and bounded previews. The field inventory gives top-level
`pointer`, `type`, `bytes`, and `preview` values. Set `FIELD` to the returned
pointer you need, then retrieve the exact value into an unused scratch path:

```sh
c2j job log "$JOB" --task "$TASK" --field "$FIELD" --output selected-value.json
```

Pointers address the task's output, not the inspection envelope. There is no
universal `/response/summary` field. If the inventory shows `/response` as an
object, retrieve that object to discover its members. If it is a string containing
JSON, retrieve `/response` and parse the string locally; JSON Pointer cannot
traverse inside a string. A missing path is a query to correct, not a reason to
ask the user how the recipe works.

For a complete task output when needed:

```sh
c2j job log "$JOB" --task "$TASK" --field '' --output task-output.json
```

`--field ''` selects the root value. JSON Pointer escapes `/` in a key as `~1`
and `~` as `~0`. Missing output differs from valid `null`, `false`, `0`, or `""`.

## Retrieve the relevant file

```sh
c2j job artifacts "$JOB" --task "$TASK" --json
# Set NAME to the exact returned artifact name, including any directory prefix.
c2j job artifact "$JOB" --task "$TASK" --name "$NAME" --output check.log
```

The local filename need not match the stored name. Inspect the failed task's
error and available command diagnostics; inspect earlier tasks for useful work
that completed before the failure. Select files for the question at hand.
Without `--task`, artifact commands address final-result artifacts, not the
combined artifacts of every task.

## Inspect final results when available

```sh
c2j job result "$JOB" --json
c2j job fields "$JOB" --json
# Set FIELD to a pointer discovered in this final-result inventory.
c2j job result "$JOB" --field "$FIELD" --output result-value.json
```

The first two commands show availability and inventories; the last retrieves
an exact value. Final recipe outputs have their own shape, distinct from task
outputs. `/summary` is an example, not a required field. Running or failed jobs
may have no final output. Inspect recorded tasks instead; absence is neither
success nor proof that no useful work was saved.

## Keep inspection focused

- Follow `next_cursor` with `--cursor` on the same inventory command when needed.
  Pages default to 25 entries, with a maximum of 100.
- Use `--attempt N` consistently across task details, fields, artifacts, and
  downloads when selecting a retry. Otherwise the latest attempt is used.
- Download to scratch outside the managed checkout and outbox. Output paths must
  not exist. Large exact values require `--output`; previews can be truncated.
- If access is denied or bytes are unavailable, report the exact missing evidence
  and continue independent work. Ask the human only for a necessary decision they
  can resolve. Report specific limits when the assignment is an investigation.
- For a pending child, inspect its recorded wait with `c2j job dependencies "$JOB" --json`.
  Use the current activity’s wait outcome if the dependency blocks implementation.

For work in the same cell, export a snapshot to a new scratch directory with
`c2j job snapshot "$JOB" --task "$TASK" --dir ./recovered`. Inspect the saved
checkout with `git -C CHECKOUT diff refs/c2j/base HEAD`. Review and test any
changes you choose to reuse. For a dependency owned by another cell, follow
its merge and publication receipts before consuming its work.

## Choose a restart point

Use native restart when rerunning an eligible scope with its recorded execution
prefix addresses the problem. Use selective snapshot salvage (above) to recover
saved files into a fresh execution, reviewing and retesting the selected patch.
Adaptive5 rejects `resume_from`. For running jobs, check the
[workflow upgrade path](../recipes/adaptive5/README.md#upgrading-a-running-job).
For jobs pinned to earlier builds, check that revision's recovery rules.

Check `c2j self`, actual command help, and matching task helper capability on the
supplied route. Parent help or a successful exit alone does not establish support:
older CLIs may print parent help for an unknown command. Check that help actually
describes the requested command and flags. Source support does not prove that
the CLI/helper is deployed. On supported versions:

```sh
c2j job restart-points "$JOB" --json
```

This returns the complete `restart_scopes` list, without pagination. Keep the
source job with an exact returned `scope_id` lacking `unavailable_reason`.
Use chapter, path, title and time to distinguish repeated visits and choose the
smallest suitable eligible enclosing scope. Task IDs, node names, statuses,
timestamps and guessed ordinals are not selectors. Eligibility comes from
recorded restart boundaries, not successful completion. Discovery does not
guarantee retained bytes, replay compatibility or submission authority.

If discovery is unsupported, record precise unavailability. `c2j job story
"$JOB" --limit 100 --json` can inspect history; follow `next_cursor` with
`--cursor` on the same query. Its paginated inventory cannot certify restart
eligibility; `completion_not_recorded` is not a restartability flag. When
necessary, request a matching supported CLI/helper route through the coordinator
or operator. Otherwise choose a separately suitable recovery mechanism. Never
guess selectors or bypass the helper.

When context matters, enter scratch outside checkout/outbox and choose an unused
output path (downloads do not overwrite files):

```sh
c2j job restart-context "$JOB" --scope "$SCOPE" --output before.json
```

Missing retained recipe/history bytes can prevent reconstruction even after
successful discovery. Respect `redacted_paths`. Artifact, object and configuration
references remain references; neither a context snapshot nor redaction
placeholders are reusable patches. Detailed typed patch authoring belongs in
c2j's [restart context guide](https://github.com/colony-2/c2j/blob/main/GUIDE-Restart-Context.md).

Discovery permission and submission authority are separate. Inside tasks, use
the authenticated helper even with explicit connection options; do not fall back
to direct credentials. Submission requires suitable `jobs.submit` authority,
source-cell access, a valid controller owner lease and compatible hook policy.
Inherited hook policy may block restart to preserve its ceiling. Route denial to
the authorized coordinator/operator without credential workarounds. Routine
reads need no new approval ritual.

Only with authority and compatible command/helper support:

```sh
c2j restart "$JOB" --scope "$SCOPE" --request-id "$REQUEST"
```

Restart creates an independent job without cancelling or rewinding the source.
Save the complete returned destination identity and follow its status/result;
submission alone is not recovery. Discover the destination's own restart points
before restarting it. For an identical retry, including after a lost response,
reuse the same request ID. A changed source, scope (or chapter selection), or
payload requires a fresh request ID; retries do not edit an existing destination.

Explicit `--chapter ORDINAL` selection is version dependent: check actual help
first. Where supported, select exactly one scope or chapter; chapter zero is
submission. Multiple scopes in one chapter require an exact returned scope ID.
Never substitute a task ordinal, subtract from an ordinal or construct scope IDs.

A recipe-scope restart retains the recorded prefix before the selected scope,
including preceding setup/resolution and durable state. Later work and current
live edits are not automatically retained; tasks and external effects may repeat.
Submission restart retains original submission inputs/artifacts and the owning
cell snapshot, discards later execution and patches, and reruns setup, recipe
resolution and hooks. Floating references may resolve newer content; pinned or
embedded recipes remain as submitted. Intentional recipe changes favor fresh
execution with explicit source selection rather than assuming restart loads edits.
