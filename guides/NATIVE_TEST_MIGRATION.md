# Native recipe test ownership

The [Adaptive5 suite](../recipe-tests/adaptive5/statements.md) runs in CI and
the repository verify hook. All paths below are relative to `recipe-tests/`.

| Behavior | Default checks |
| --- | --- |
| Build routing, owner tasks and plan alignment | `adaptive5/build.test.yaml`, `adaptive5/owner.test.yaml` |
| Review documents, images and link corrections | `adaptive5/review-links.test.yaml`, `adaptive5/owner.test.yaml` |
| Cell negotiation and delivery | `adaptive5/cells.test.yaml`, `adaptive5/delivery.test.yaml` |
| Upgrades from Adaptive4 and Adaptive5 | `adaptive5/continue.test.yaml`, `checks/workflow_upgrade.py` |
| Queue policy, publication and conflict repair | `adaptive5/test_merge_queue.py`, `adaptive5/queue.test.yaml`, `adaptive5/queue-repair.test.yaml` |

| Independent workflow | Opt-in checks |
| --- | --- |
| Go release | `go-release.test.yaml`, `go-release-ship.test.yaml`, `test_go_release.py` |
| Standalone questions | `ask.test.yaml`, `ask-source.test.yaml` |
| Creation review and catalog integration | `create.test.yaml`, `create-handoff.test.yaml` |
| Native registration and publication boundaries | `cell-registration.test.yaml`, `registered-cell-publication.test.yaml`, `creation-publication.test.yaml` |
| Creation response repair and artifact matching | `result-repair.test.yaml`, `artifact-result.test.yaml` |
| Retained creation brief, presentation and optional synthesis | `review-*.test.yaml` |

The deterministic suites script model responses. Native runtime execution
exercises Git workspaces, checkpoints, artifacts, included recipes, child jobs,
reviews and merge. These checks do not measure live provider behavior.

Runtime persistence, leased-worker cancellation, crash recovery, pack handling,
low-level replay and reusable fixture infrastructure belong to c2j. Session
serialization and provider behavior belong to c2ops. Recipe tests check routing
and observable contracts without substituting an execution engine.

Use the runtime in `.c2j-version` and run `bash scripts/test-recipes.sh /tmp/recipe-results`.
To select a standalone suite, use `c2j test run --file recipe-tests/create.test.yaml`.
Retired workflow tests are available at their original Git revisions.
