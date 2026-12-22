# Retrying recipes.run can submit the same child twice

**One assignment produced two persisted child jobs. The parent reported success and returned only the second child ID.** This happened in a local fault-injection test after JobDB accepted the first submission. Both children could then do the same work. We have no evidence that the linked production JobDB job ran twice.

## What was tested

On December 21, 2026, I ran the same single-child recipe against three c2j revisions with disposable SQLite databases. I used a Go build overlay to discard the first successful submission result and return a normal task error. The test used the real `recipes.run` implementation. It simulated the loss of a reply inside the worker, without causing a network outage or lease loss.

| c2j revision | No error | First reply lost | IDs reported to parent after retry |
| --- | ---: | ---: | ---: |
| Recipes pin `4633d0e1` | 1 child | 2 children | 1 |
| JobDB run `ecded07f` | 1 child | 2 children | 1 |
| Main `ae1df5e0` | 1 child | 2 children | 1 |

The unmodified Recipes pin also created one child in a control run. For each case I checked the returned IDs against the rows in `jobdb_jobs` for the same parent and target cell. On the pinned version the first ID was `DcvqU5b2m6ba5qq0seVYIGFuL3v` and the second was `Jrd431f84LYw2qo9fMIKcaD9pp1`. Only the second appeared in `outputs.job_ids`.

## Why deterministic IDs did not prevent this

The [launcher](https://github.com/colony-2/c2j/blob/ae1df5e0fd27f68bdfadc305ff9f571811dcc559/pkg/ops/recipe/launcher.go#L25-L46) includes the logical task invocation in each ordinary child ID. The existing [execution identity test](https://github.com/colony-2/c2j/blob/ae1df5e0fd27f68bdfadc305ff9f571811dcc559/pkg/ops/recipe/execution_identity_test.go#L59-L113) passes. It confirms that retrying a task preserves its ID and retrying an enclosing scope changes it.

The [recipes.run registration](https://github.com/colony-2/c2j/blob/ae1df5e0fd27f68bdfadc305ff9f571811dcc559/pkg/ops/recipe/op.go#L137-L142) leaves step retries disabled. The [compiler](https://github.com/colony-2/c2j/blob/ae1df5e0fd27f68bdfadc305ff9f571811dcc559/pkg/worker/compiler/execution_scope.go#L140-L149) applies the YAML retry policy to the enclosing operation. These were the observed invocation suffixes in one parent.

```text
/scope:"op:submit"#1/attempt:1/task:"recipes.run:start"#1
/scope:"op:submit"#1/attempt:2/task:"recipes.run:start"#1
```

No second owner decision was necessary. A later Delegate action is another way to get a new invocation.

The [earlier Adaptive4 recipe](https://github.com/colony-2/recipes/blob/ef3b6107b72c38b154356512c9d51af7254fd136/recipes/adaptive4/processes/deliver.yaml) caught the error and recorded an uncertain submission. In a separate run that produced one child and an empty ID in the parent. Testing a proposed YAML retry exposed the duplicate.

[Adaptive4](../recipes/adaptive4/processes/deliver.yaml) now reuses a saved child ID or submits once. A submission error goes back to the owner. If the child started and the reply was lost, a later delegation can start a second child. The requester accepted this edge case on December 21.

## Reproduce in a disposable c2j checkout

Use one case per process. In `pkg/ops/recipe/op.go` import `sync/atomic`, declare a package-level `var dropped atomic.Bool` and insert this test-only code in `startMultipleJobs` after the successful `startJobs` call and its error check, before constructing `ids`. Run with the block disabled for the control. The probe recorded the same fields to a temporary file.

```go
fmt.Printf("child=%s invocation=%s\n", keys[0].JobID, currentInvocation(deps))
if dropped.CompareAndSwap(false, true) {
    return StartedJobs{}, fmt.Errorf("test: lost reply after successful child submission")
}
```

Save as `submit.yaml` in a local Git checkout.

```yaml
id: submit
op: recipes.run
retry: {maximum_attempts: 2}
workspace: {cell: storage}
inputs:
  git_ref: main
  wait: {'on': job}
  recipes:
  - cell_name: storage
    name: child
    title: Save a note
    inputs: {prompt: Save the first note., documents: {}}
```

Save alongside it as `submit.test.yaml`.

```yaml
recipe: submit.yaml
cases:
- id: test-child
  type: integration_case
  runtime:
    backend: sqlite
    cells:
      root:
        files: {README.md: Parent}
      storage:
        files:
          .c2/recipes/child.yaml: |
            id: save
            inputs:
              prompt: ${{ inputs.prompt }}
            sequence: []
            outputs: {summary: Saved}
  mocks:
    ops:
    - match: {op: recipes.run}
      repeat: true
      behavior: {mode: passthrough}
  assertions:
  - type: cel_true
    expr: size(outputs.job_ids) == 1
```

Run `go run ./cmd/c2j test run --file submit.test.yaml` in the disposable checkout. The single-output assertion passes even in the failing scenario. Compare the two logged child IDs. To check persistence, retain the case's temporary SQLite database and count the rows for the parent.

```sql
SELECT parent_job_id, cell_name, count(DISTINCT job_id)
FROM jobdb_jobs
WHERE parent_job_id IS NOT NULL AND parent_job_id <> ''
GROUP BY parent_job_id, cell_name;
```

## Verification

- c2j should preserve the submission identity on a retry of this operation. Verify that the parent receives the first child ID and that exactly one child exists. Include partial submission of a batch as a separate case.
- Recipes covers [one attempt, identical titles and saved IDs](../recipe-tests/adaptive4/delegation.test.yaml) and [rejoining after an upgrade](../recipe-tests/adaptive3/continue.test.yaml).
