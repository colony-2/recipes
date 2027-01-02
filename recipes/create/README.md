# Creating cells

[`create.yaml`](../../create.yaml) is the public entry point. It declares the
request fields, passes the request to [`workflow.yaml`](workflow.yaml) and
returns the workflow outputs. All creation steps, including the initialization
child and the review renderer, live in this directory.

The workflow runs as a job owned by `root` in an explicit root workspace.
Its ownership guard runs before review or registration and leaves root
configuration untouched. The inputs are required `prompt`, optional `title`,
consultation `session`, `documents`, `annotations`, `root_cell`/`root_ref`, and an
optional `initialize_recipe` selector.

`title` is a string defaulting to `''`. A nonempty title labels the whole creation
request and reaches the proposal agent alongside the complete prompt. It does not
choose cell names, repositories or purposes; those still require human approval.
Omitted and empty titles add no heading. Whitespace and other supplied text are
preserved literally. Non-string titles, including null, are invalid.

```yaml
title: Create a billing cell
prompt: Propose a cell responsible for invoices and payment reconciliation.
```

The workflow has two stages.

1. [`review.yaml`](review.yaml) assesses project fit, existing owners, alternatives,
   technology choices, cell names and repository destinations. It prepares
   `proposal.md` and each exact `cells/<name>/PURPOSE.md`. It uses the
   [creation response schema](response-schema.yaml) and [review helpers](helpers/README.md)
   to validate proposals, collect evidence and present the review. Missing identities,
   missing purposes and empty purposes require correction before review or
   registration. Human approval binds identities and exact initial purposes.
   Feedback or annotations require another review. Clarification, rejection and
   cancellation authorize no registration or publication.
2. [`publish.yaml`](publish.yaml) registers each approved cell, then submits and
   awaits its destination-owned [`initialize.yaml`](initialize.yaml) job. Every
   required registration and initialization must succeed before creation completes.
   Initial repository contents consist exclusively of the approved purpose, on
   `main`, with independent history. Creation does not complete product features.

## Responding to a proposal

If Root needs clarification, you can type a correction without choosing an
answer. For example, “Please call it billing instead” is enough. You can
also explain a choice or attach a document. Root receives the message,
selections and uploads together. Clarification never authorizes creation.

The creation review shows the proposed name, repository and exact purpose.
For a cell named billing, choose **Create billing**, **Suggest changes or ask
a question**, or **Do not create**. A correction sends the proposal back to
Root. A rename requires checking the new destination and reviewing the
updated purpose before registration.

If Root cannot see the proposed repository, it assumes the repository is
missing and proceeds to the normal creation review without asking about
Git access. Known conflicts still need resolution.

## Registration and initialization

[`register-cell.yaml`](register-cell.yaml) gives `perms.jobdb.cells.create: true`
only to the `c2j cell create` command. The owning job ID and cell name form its
stable request ID. Conflicts fail without initialization; a retry within the same
job reconciles the original registration. The deployment must separately authorize
submission to the destination cell. Registration grants no submission authority.
The cell name selects the workspace; the repository locator is an assertion against
its registered identity. In [publication](publish.yaml) the workspace sets
`cell` to the approved name, `repo` to the registered repository and
`initial: empty` on `main`. See [c2j empty workspaces](https://github.com/colony-2/c2j/blob/main/GUIDE-Empty-Workspaces.md).

The initialization child receives the exact approved purpose and approval artifact.
It publishes through `squashrebasemerge` in empty-workspace mode, preserving the
existing configured Git identity and runtime fallback behavior. This operation is
retained because separate squash changed the configured committer in earlier
runtime validation. Gitvend may create an authorized missing repository through
this ordinary push; other Git servers need a provisioned destination. An existing
branch is never overwritten. Use `initialize_recipe` to test an unpublished child
revision without discovering a recipe in an empty destination repository.

## Completion and partial results

Successful output has `disposition: created`, `merged: true`, and
`merged_hash: ""`. The boolean is the legacy alias for completed creation; it
identifies no root commit. Root configuration, tree and history are untouched by
creation, including legacy dependents and unrelated settings. Concurrent root
writers can advance independently.

Results retain `created_cells` with actual repository/ref/revision,
`initializations` with child identities and errors, annotations, review and artifact
references, and the approved review session. Callers can check the published
identity of each new cell in `created_cells`. The empty root hash cannot be used
as a rebase target.

Required child waits propagate publication failures, timeouts and cancellation
without reporting readiness or replacing original diagnostics. Registration evidence
remains in each registration operation's `registration.json`. Before each wait and
after each completed initialization, [`publication-record.yaml`](publication-record.yaml)
persists `created.json` and `initializations.json`. These retain earlier publications
and the failing child identity even when final outputs are unavailable. A pending
record describes the checkpoint before waiting, not the child's eventual status.
Inspect that child for its terminal diagnostics.

Multiple repositories are not an atomic transaction. Later failure preserves earlier
registrations and publications; it does not roll them back. Do not restart an entire
request or remove successful repositories to recover a later failure. Lost push
acknowledgements use the runtime's existing publication reconciliation.

There is no root-config proposal, copying, recovery, final catalog-verification
agent, root squash or root merge. Root coordinates rollout for older jobs that
captured catalog-writing recipes and for pinned callers. Publish this recipes
change through the managed build lifecycle before root cleanup is published.

Native acceptance uses seeded disposable repository references, real registration
and permission probes, child jobs, reviews, artifacts and Git publication with
scripted model responses. See [creation expectations](../../recipe-tests/create-statements.md)
and [publication expectations](../../recipe-tests/creation-publication-statements.md).
