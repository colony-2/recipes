# Recipe test statements

[Adaptive5](recipe-tests/adaptive5/statements.md) defines the default build
checks. The [native testing guide](guides/NATIVE_RECIPE_TESTING.md) explains
how to run the full build suite or a focused test.

| Workflow | Expectations |
| --- | --- |
| Cell creation | [Proposal and review](recipe-tests/create-statements.md), [registration](recipe-tests/cell-registration-statements.md), [publication](recipe-tests/creation-publication-statements.md) |
| Creation helpers | [Agents](recipe-tests/c2j-compatibility-statements.md), [annotations](recipe-tests/review-annotations-statements.md), [briefs](recipe-tests/review-brief-statements.md), [evidence](recipe-tests/review-evidence-preservation-statements.md) |
| Human input | [Ask](recipe-tests/ask-statements.md), [review forms](recipe-tests/review-v2/statements.md) |
| Releases | [Go release](recipe-tests/go-release-statements.md) |
| Verification | [Repository CI](recipe-tests/ci-statements.md), [timeout policy](recipe-tests/recipe-timeout-statements.md) |

## Documentation checks

| Priority | Kind and dependencies | Files | Expected outcome |
| --- | --- | --- | --- |
| P0 | Unit, Git and local files | `guides/README.md`, `guides/ops/README.md`, `guides/self-improvement/README.md` | Authors can reach the current workflows, every operation guide and the full audit method without relying on removed reports. |
| P0 | Unit, Git and local files | `recipes/adaptive5/turn.yaml`, `runtime/README.md`, `guides/WORKING_IN_C2.md` | Current and pinned owners can find recipe guidance and upstream execution help. |
| P1 | Integration, pinned c2j | `examples/authoring/tests/`, `examples/authoring/recipes/` | The authoring examples run successfully using the documented command. |
