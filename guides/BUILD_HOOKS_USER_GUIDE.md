# Build hooks

Adaptive5 calls two repository-local recipes. Put each hook under
`.c2/recipes/hooks/build/` in the **consuming cell**. The recipe resolves
`cell://` against the active workspace. The [local hook guide](https://github.com/colony-2/c2j/blob/main/GUIDE-Local-Recipe-Hooks.md)
explains resolution, permissions and how to limit credentials to a hook.

| Hook | When it runs | If absent |
| --- | --- | --- |
| `verify.yaml` | For local changes after [rebase](../recipes/adaptive5/adaptive5.yaml) and when the [queue checks candidates](../recipes/adaptive4/processes/verify-candidate.yaml) | Skipped. With `require_verification: true` a skip cannot satisfy verification. |
| `publish.yaml` | The [merge queue](../recipes/adaptive4/processes/merge-queue-batch.yaml) publishes a landed batch using its exact merge receipt. | No publication step is required. |

## Verify a candidate

If the rebased Git tree matches its base, there is no candidate. Adaptive5
skips both hooks even with `require_verification: true`. Each child job checks
its own changes independently.

Start with [the script example](../examples/build-hooks/verify.yaml) or
[the GitHub Actions example](../examples/build-hooks/verify-gha.yaml). Change
the command or workflow to match the repository. Verification is read-only.
Use the managed checkout for the candidate and the outbox for logs. A queue
candidate can contain several contributions, so check the whole candidate
and make repeated runs safe.

A passing hook returns `passed`. A failure or a required check that was
skipped sends the individual build back for repair. Include a useful summary
and the relevant logs so the owner can identify the failed check.

## Publish a merge

Start with [the publish example](../examples/build-hooks/publish.yaml).
Use `merged_hash` and `target_branch` from the queue. A later branch tip may
already contain other changes. Make retries safe for the same merge and record
the external receipt. A publication failure can occur after a successful merge.
Check the receipt before retrying any external write.
The queue automatically retries failed publish hooks on the same merged commit.
By default the third failure pauses the batch for a human decision. Each hook
invocation must recognize effects that a previous attempt already completed.

For Go packages, read the [release requirements](../recipes/go-release/README.md)
before adopting the [Go release hook](../examples/build-hooks/go-release-publish.yaml).

## Hook contract

The caller supplies `api_version: c2.build-hook/v1`, `request`, `target_directory`,
`base`, `candidate`, `documents` and `settings`. The last two are an artifact map
and a settings artifact. Bind files you need into the operation inbox. Publish
also receives `merged_hash` and `target_branch`.

Return the API version, `status` (`passed`, `failed` or `skipped`), a nonempty
`summary` and `artifact_refs`. The [queue adapter](../recipes/adaptive4/processes/hooks.yaml)
defines the exact output checks. The [Recipes verify hook](../.c2/recipes/hooks/build/verify.yaml)
shows how to export test logs and failure reports.

## Test a hook

Use a disposable repository. Check a pass, a failed command with readable
diagnostics and a missing hook. For publication, use a test destination and
check that repeating the same merge cannot duplicate a release.

```sh
c2j test run --file recipe-tests/adaptive5/delivery.test.yaml
c2j test run --file recipe-tests/adaptive5/queue.test.yaml
c2j test run --file recipe-tests/repository-verify.test.yaml
```
