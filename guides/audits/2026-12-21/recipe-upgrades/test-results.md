# Verification of the upgrade fix

The [test statements](../../../../recipe-tests/adaptive4/statements.md) define the outcomes. The [selection fixtures](../../../../recipe-tests/adaptive4/selection_cases.yaml) include each of the eight incorrect withdrawals. The offline grader checks both the expected action and the original wrong effect. This score measures regression coverage. No live model accuracy rate was estimated.

| Check | Result |
| --- | --- |
| Raw assistant messages against recorded task responses | 8 of 8 matched, including the invalid choice, with valid schema flags |
| Adaptive3 continuation suite | 8 passed, including a native Adaptive4 session, old checkpoints, explicit withdrawal at the budget limit and renewed work |
| Cross-revision Git and JobDB fixture | 5 passed, including worker restart, real submission and collection, input adaptation, cancellation, late failure without duplicate delivery and declining the upgrade |
| Adaptive3 direct routing | 2 passed, including repeated well-formed rejections and a confirmed human stop |
| Adaptive3 consultation | 10 passed, including default delivery and an explicit receiver workflow |
| Adaptive4 checkpoints | 23 passed, including quoted ordinary feedback, structured withdrawal, collected child withdrawals, open jobs and accepted changes without delivery |
| Adaptive4 delivery | 8 passed, including authority, retries, publication, holds and verification failure |
| Offline selection fixtures | 31 of 31 passed |
| Python unit suites | Adaptive4 passed 42. Adaptive3 passed 67 in the isolated checkout and 68 with the existing worktree changes. |
| Repository discovery and validation | 233 suites validated, zero failures. The purpose checks and timeout policy also passed. |

The native checks used the pinned c2j binary and mocked model replies. The Git fixture substitutes the child ID allocated at runtime into a scripted Wait reply. Submission, wait, cancellation and result handling run through c2j. The continuation, legacy routing, cross-revision and unit checks were also exercised against the published baseline with the relevant patch isolated from pre-existing Adaptive3 edits.

The first local Adaptive3 unit run lacked `yq`. It passed after adding the available Go implementation to PATH. The first direct routing check caught a same-block variable reference, then a multiline expression error. Both were corrected before the successful run. Full repository validation compiles the suites. Only the focused suites above were executed. Live continuation progress is tracked in the [inventory](inventory.md).
