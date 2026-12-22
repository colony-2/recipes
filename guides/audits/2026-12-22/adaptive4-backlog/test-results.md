# Adaptive4 verification, December 22

The [implementation notes](implementation.md) cover workflow changes, the Pulse trace and the JobDB work still in flight. These runs used local sources and disposable jobs. The initial workspace included separate Adaptive3 edits. A clean export of the staged changes also passed all 67 Adaptive3 and 46 Adaptive4 unit tests, all 49 selection cases, the purpose checks and the timeout check across 273 files.

| Check | Result |
| --- | --- |
| Repository suite validation | All 238 suite definitions passed. This validates declarations across the repository. |
| Adaptive4 native recipe runs | All 69 cases in 13 suites passed, including actual dispatch, worktree observation, saved checkpoints, persisted reviews, consultation, child collection and delivery. |
| Older callers and upgrades | Nine continuation cases, two legacy entry controls and eight Git-backed upgrade cases passed. |
| AskMe operation | One pinned-operation run passed using the local HTTPS Chat Completions fixture. It produced four questions with two conditional branches in one review. |
| Recipe unit tests | 46 Adaptive4 and 68 Adaptive3 tests passed. Legacy validators require cmark and yq from the repository test environment. |
| Selection fixtures | 49 of 49 positive and negative decision pairs passed offline, including seven PostgreSQL checkpoints. |
| Cortex | Web type checking and 260 tests in four focused suites passed. The cross-repository check ran the parser and question board functions on the actual c2j forms. |
| Build and timeout checks | The purpose checks, timeout policy across 274 workflow and example files, and whitespace checks passed. |

## What the reader and owner saw

| Case | Requests displayed | Next observable effect |
| --- | ---: | --- |
| Notifications | 1 | Changing the first choice switched branches. The abandoned answer and its free text disappeared from the submission. |
| Missing key or provider error | 1 each | Feedback returned in the same exchange. The error body stayed private. |
| SQLite | 1 | The subject and introduction described the expired worker, preserved earlier work and unchanged API. Only the named fix was offered for merge and publication. |
| JobDB hold | 1 | The reader chose version coverage. No merge action was offered. |
| Declined shim | 1 | The same proposal could not be offered again. The coordinator received the reason and continued the migration in a writable task. |
| PostgreSQL and JobDB corrections | 0 additional | The subsequent task observed changed SQL and documentation in the managed worktree. The remote branch stayed unchanged. |
| Pulse consultation | 0 additional | A JobDB task received the question and the owner received its answer. |
| Infra | 0 for the diagnostic continuation, 1 for narrowing scope | A premature finish was rejected. A subsequent consumer check demonstrated the effect. The findings-only response authorized a report without claiming deployment. |
| Upgrade from progress review | 2 | The old owner received the redirect and selected upgrade. After confirmation Adaptive4 dispatched the agreed child and collected its result under the original job. |

The clean Go test resolves a real Git commit through the module tool with a fresh cache and workspace overrides disabled. A conflicting uncommitted source change remains invisible. The native dependency tests separately exercise a missing merge, pending publication, an evidence-only agreement and a scoped replacement.

## Scope and limits

The model replies in the native cases are scripted. The offline selection cases check what the schema and grader accept. They do not measure a production model’s error rate. Readability was evaluated against the stated questions using the emitted subjects, introductions, choices and attachments. No new human comprehension study was run. The Cortex tests used the actual JobDB title and parent attribution in a local component fixture. No deployed client or tenant credentials were changed.

Run `c2j test run --file recipe-tests/adaptive4/recovery.test.yaml` for the most direct workflow replay. Run `python3 -B recipe-tests/adaptive4/selection_eval.py --verify` for the decision fixtures. The [AskMe guide](../../../adaptive4/ASKME.md) gives the provider and Cortex checks. The [behavior guide](../../../adaptive4/BEHAVIOR_EVALUATIONS.md) explains how to score future live runs.
