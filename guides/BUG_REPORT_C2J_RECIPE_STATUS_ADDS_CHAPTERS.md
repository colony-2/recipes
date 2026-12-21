# c2j creates durable job chapters for recipe status

Open · High severity · December 21, 2026 · Owner is c2j, recipe execution and replay

**Adding one `status: working` declaration took a six-chapter job to 108 chapters.** The recipe ran no operations. All 102 additional chapters were status task results. The same behavior reproduced on the in-memory, SQLite and HTTP test backends at c2j [`ecded07f`](https://github.com/colony-2/c2j/tree/ecded07f58011f1b6f85132bbce87d4c6c45f478).

## Expected behavior

Recipe status is metadata. **Adding, changing, repeating or clearing status must add zero chapters.** For otherwise identical executions, preserve the chapter count, task order and ordinals of existing work. Status should remain observable as work progresses and across resume and replay. Empty containers should remain free of durable work even when they declare or inherit a status.

Filtering the UI or suppressing repeated values would still leave extra chapters for the first declaration and subsequent changes. The regression check belongs at the JobDB `ListChapters` boundary.

## Production impact

The [48-hour audit](audits/2026-12-21/chapter-counts/audit.md) found 13,349 status chapters among 17,751 new chapters across 64 Adaptive jobs. In the [15 jobs that used Adaptive4 `b0904750` throughout](audits/2026-12-21/chapter-counts/inventory.md), status accounted for **2,897 of 4,026 chapters (72%)**. Of those, 2,758 repeated the preceding status value in the same job.

In [JobDB Client](https://jobs.colony2.com/c2/jobs/3Bmp2vjfZbJmJ55t6SbmHEvSd6J), [chapter 14](https://jobs.colony2.com/c2/jobs/3Bmp2vjfZbJmJ55t6SbmHEvSd6J/chapters/14) recorded one implementation result. [Chapters 15](https://jobs.colony2.com/c2/jobs/3Bmp2vjfZbJmJ55t6SbmHEvSd6J/chapters/15) through [22](https://jobs.colony2.com/c2/jobs/3Bmp2vjfZbJmJ55t6SbmHEvSd6J/chapters/22) each recorded `building standalone client` as the workflow completed nested states and sequences. No agent ran between them. This job finished with 439 status chapters out of 557.

These records consume durable ordinals, inflate the history clients must inspect and obscure actual retries. The status records alone occupied about 20.6 MB of the 77.6 MB of compact, uncompressed chapter JSON in the 15-job sample. Physical database storage, write latency and replay time were not measured.

## Recipes mitigation

Recipes removed the progress declarations. I ran the [default Adaptive4 build fixture](../recipe-tests/adaptive4/default-build.test.yaml) before and after that change on the same pinned c2j revision (`4633d0e1`). Both runs verified, queued and published the change. The build's SQLite history fell from 153 chapters to 46. All 107 removed chapters were status tasks. The remaining task types appeared in the same order, and the separate merge receiver stayed at 23 chapters. The c2j issue remains open for recipes that declare status.

## Controlled reproduction

Run the [test below](#reproduction-test) in a disposable checkout of the pinned c2j revision. Both sides use new submissions with `status_history_version: 1`. The only recipe difference within each pair is the first node's status declaration. Each node is an empty sequence. Both runs return `done: true`.

| Empty nodes after the first | Without status | With one declaration | Extra status tasks |
| ---: | ---: | ---: | ---: |
| 0 | 6 | 8 | 2 |
| 3 | 6 | 11 | 5 |
| 100 | 6 | 108 | 102 |

All nine comparisons failed the chapter-count assertion with these same results across `toy`, `sqlite` and `remote` (a local HTTP server over SQLite). The first node, each subsequent node and the recipe root produced a status task. The effect requires no agent, external service, wait, retry or Adaptive recipe.

## Cause in the pinned runtime

1. [New submissions](https://github.com/colony-2/c2j/blob/ecded07f58011f1b6f85132bbce87d4c6c45f478/pkg/starter/start_recipe.go#L171-L177) enable status history. The [job worker](https://github.com/colony-2/c2j/blob/ecded07f58011f1b6f85132bbce87d4c6c45f478/pkg/worker/compiler/job_worker.go#L321-L324) installs the status recorder.
2. [Scope completion](https://github.com/colony-2/c2j/blob/ecded07f58011f1b6f85132bbce87d4c6c45f478/pkg/worker/compiler/execution_scope.go#L375-L392) calls the recorder after publishing an accepted result.
3. [`recipeStatusHistory.record`](https://github.com/colony-2/c2j/blob/ecded07f58011f1b6f85132bbce87d4c6c45f478/pkg/worker/compiler/status_history.go#L28-L69) returns early only when both the declaration and the current value are absent. Otherwise it calls `exec.DoTask` with site `status:<site>` and emits an `internal_result` carrying the new or inherited value. That call creates a standalone task result even for scopes that would have produced no chapter.

The [README](https://github.com/colony-2/c2j/blob/ecded07f58011f1b6f85132bbce87d4c6c45f478/README.md#L785-L819) explicitly describes carrying the prior value forward. The [existing acceptance test](https://github.com/colony-2/c2j/blob/ecded07f58011f1b6f85132bbce87d4c6c45f478/pkg/worker/compiler/status_integration_test.go#L79-L173) collects standalone status tasks and expects repeated values. That test and `TestRecipeStatusReplaysPreFeatureHistory` both passed on the affected revision. Update the contract and test the observable status independently of how it is stored.

## Acceptance and compatibility

- Compare otherwise identical jobs with and without status. Assert identical chapter counts and existing task order and ordinals, including nested containers, loops, explicit changes and `null`. New histories must contain no standalone status tasks.
- Preserve accepted status on existing durable boundaries, including waits and completion. Cover scopes that produce no task result of their own. Keep skipped nodes, failed attempts, invalid values and oversized declarations from replacing the last accepted value. Keep status separate from business outputs.
- Verify live inspection, interruption and resume, read-only replay and parallel branch isolation. Replay must preserve previously recorded values without re-evaluating historical expressions or appending chapters.
- Keep both unmarked histories and version 1 histories containing `status:*` tasks replayable and resumable. Preserve existing ordinals and artifact references. If the durable format changes, distinguish it at submission and test an in-flight upgrade before rollout.

## Reproduction test

Append this function to `pkg/worker/compiler/status_integration_test.go` at the pinned revision. It uses that file's existing imports and helpers. Run from the c2j repository root.

```sh
go test ./pkg/worker/compiler -run '^TestStatusChapterCount$' -count=1 -v
```

```go
func TestStatusChapterCount(t *testing.T) {
	for _, backend := range []string{"toy", "sqlite", "remote"} {
		t.Run(backend, func(t *testing.T) {
			ctx := celltest.Context(context.Background())
			for _, n := range []int{0, 3, 100} {
				baseline := 0
				for _, status := range []string{"", "    status: working\n"} {
					rt := newTimeoutReproRuntime(t, backend)
					src := "id: status-test\nsequence:\n  - id: first\n    sequence: []\n" + status
					for i := 0; i < n; i++ {
						src += fmt.Sprintf("  - id: next%d\n    sequence: []\n", i)
					}
					key := submitStatusRecipe(t, rt, src+"outputs: {done: true}\n", false)
					out, err := runStatusRecipe(t, ctx, rt, key, RecipeJobWorkerOptions{})
					require.NoError(t, err)
					require.Equal(t, true, gitLifecycleOutput(t, out)["done"])
					chapters, err := rt.ListChapters(ctx, jobdb.ListChaptersRequest{JobKey: key})
					require.NoError(t, err)
					if status == "" {
						baseline = len(chapters)
						continue
					}
					records := recipeStatusRecords(t, rt, key)
					t.Logf("following=%d baseline=%d with_status=%d status_tasks=%d",
						n, baseline, len(chapters), len(records))
					if len(chapters) != baseline {
						t.Errorf("status added %d chapters", len(chapters)-baseline)
					}
				}
			}
		})
	}
}
```
