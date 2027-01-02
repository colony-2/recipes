# Runnable authoring examples

From the repository root, run `c2j test run --directory examples/authoring/tests` with the [pinned runtime](../../.c2j-version). See [authoring](../../guides/RECIPE_AUTHORING_GUIDE.md) for a local submission.

| Example | What to inspect | Scenario |
| --- | --- | --- |
| [Greeting](recipes/hello-command.yaml) | Default input and [explicit value](inputs/hello.yaml) | [Greeting](tests/hello-command.scenario.md) |
| [Artifact handoff](recipes/artifact-handoff.yaml) | A file carried between operations | [Handoff](tests/artifact-handoff.scenario.md) |
| [Include parent](recipes/include-parent.yaml) and [child](recipes/include-child.yaml) | Inputs and exported outputs in one job | [Include](tests/include-parent.scenario.md) |
| [State switch](recipes/state-switch.yaml) | Outcome-based transitions | [Switch](tests/state-switch.scenario.md) |
| [Input](recipes/input-autofill.yaml) | Simulated human response | [Input](tests/input-autofill.scenario.md) |
| [Rule gate](recipes/rule-gate.yaml) | Extension wiring with a mocked result | [Rule gate](tests/rule-gate.scenario.md) |
