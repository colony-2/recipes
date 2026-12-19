# Adaptive3 retirement inventory

The public build now selects Adaptive4. Its distribution consists of `build.yaml`, `adaptive4.yaml` and `recipes/adaptive4/`. Its native tests and unit checks are under `recipe-tests/adaptive4/`. The isolated build test publishes a marker in a disposable Git repository containing only that distribution and the test project.

Keep old job revisions available for pending jobs and receipt recovery. The following paths remain with Adaptive3 for comparison. They can be retired together when those runs are no longer required.

| Legacy surface | Files |
| --- | --- |
| Entry and includes | `adaptive3.yaml`, `recipes/adaptive3/` |
| Original receiver, probe and operation | `merge-batch.yaml`, `merge-check.yaml`, `recipes/merge-queue/` |
| Suites and fixtures | `recipe-tests/adaptive3/`, including the frozen test wrapper, and `recipe-tests/test_merge_queue.py` |
| Shared test inventory | Adaptive3 sources in `recipe-tests/recipe-timeout-policy.test.yaml` |
| Legacy validation commands | Adaptive3 unit discovery, queue title checks and package reports in `scripts/test-recipes.sh`. The backstop suites in `scripts/test-backstop.sh` are invoked from `.c2/recipes/hooks/build/verify.yaml`. Keep the shared review contract check. |
| Test controls with embedded legacy fixtures | `recipe-tests/checks/ask_agent_acceptance.py`, `ask_resumption.py`, `package_negative_preparation.py`, `package_preparation.py`, `package_restore_control.py` and `workflow_upgrade.py` |
| Historical guidance | `guides/adaptive3/` and links to it in the guide index and repository instructions |

The shared Ask entrypoint, review operations, cell creation and the earlier Adaptive recipes have their own callers. The legacy controls above include tests for those callers. Retain relevant coverage when removing legacy fixtures. The public build has its own copies of its queue operations, review operations, child collector and recovery helpers.

To check independence at any revision, run `python3 -B -m unittest discover -s recipe-tests/adaptive4` and `c2j test run --file recipe-tests/adaptive4/default-build.test.yaml`. The contract check walks includes, operation manifests and worker entrypoints. The native test follows the queue through merge and publication.
