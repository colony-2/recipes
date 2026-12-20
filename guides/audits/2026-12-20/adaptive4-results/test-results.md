# Verification of Adaptive4 final answers

Used c2j `4633d0e1395ceb8a9b865057964adce5498a77c2` with scripted owner responses and the native test runner. [Test statements](../../../../recipe-tests/adaptive4/statements.md)

| Check | Result |
| --- | --- |
| Initial public build regression | All three new cases failed on the original build, which lacked the structured result. |
| `c2j test run --directory recipe-tests/adaptive4` | All 31 cases in eight suites passed, including queue publication, a returned patch, withdrawal, the full research report and an Other reply. |
| `c2j test run --file recipe-tests/adaptive4/result.test.yaml` | All five cases passed after adding private-selection correction and preserving legacy continuation behavior. The fifth case adds one distinct regression to the directory run. |
| `python -B -m unittest discover -s recipe-tests/adaptive4 -p 'test_*.py'` | All 28 checks passed, including the consumer examples, schema and stale document metadata. |
| `bash build.sh`, `python recipe-tests/checks/recipe_timeout_policy.py .`, scoped `git diff --check` | Passed. |

The public build fixture preserved a copyable fenced command. One two-question exchange passed the requester's own wording back to the owner. A corrected answer could distinguish a working helper from a still-broken clean install. The no-discussion case used one owner task and no input.

The fixtures exercise routing and the output contract. Live question selection and recap quality still need [behavior evaluations](../../../adaptive4/BEHAVIOR_EVALUATIONS.md). Cortex rendering needs the [consumer change](../../../FEATURE_REQUEST_CORTEX_JOB_RESULTS.md). No live job was changed.
