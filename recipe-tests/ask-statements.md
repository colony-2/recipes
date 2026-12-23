# Question recipe acceptance statements and candidate checks

These statements were defined before implementation. They expand the accepted proposal and use the [recipe contract](../guides/ASK_RECIPE.md). Expectations remain distinct from executed test results.

## Test statements

| ID | Expectation | Priority | Level / dependencies | Files |
| --- | --- | --- | --- | --- |
| ASK-01 | A question without documents opens a review v2 form with its exact title, question and default reply choice. | Critical | Integration / pinned c2j, Nix, Python | `ask.yaml`, `recipe-tests/ask.test.yaml` |
| ASK-02 | Replies preserve exact Unicode, whitespace, quotes and long text, together with the native human receipt and original question. | Critical | Integration / pinned c2j, Nix, Python | `ask.yaml`, `recipe-tests/ask.test.yaml` |
| ASK-03 | Affirmative, negative and other replies complete the question while preserving their distinct choices without claiming deployment or approval. | Critical | Integration / pinned c2j, Nix, Python | `ask.yaml`, `recipe-tests/ask.test.yaml` |
| ASK-04 | Missing, mistyped or blank required inputs fail with useful feedback before any human input request opens. | Critical | Integration / pinned c2j | `ask.yaml`, `recipe-tests/ask.test.yaml` |
| ASK-05 | Empty choices, duplicate choice identifiers, invalid feedback rules and continuing choices fail before any human input request opens. | Critical | Integration / pinned c2j, Nix, Python | `ask.yaml`, `recipe-tests/ask.test.yaml` |
| ASK-06 | Empty or whitespace-only required replies are rejected; existing attached documents do not satisfy the required contribution. | Critical | Integration / pinned c2j, Nix, Python, stored artifacts | `ask.yaml`, `recipe-tests/ask.test.yaml` |
| ASK-07 | A new stored upload can satisfy a required reply only when that choice permits uploads. | Critical | Integration / pinned c2j, Nix, Python, stored artifacts | `ask.yaml`, `recipe-tests/ask.test.yaml` |
| ASK-08 | Confirmation choices forbidding feedback reject text and uploads, and unknown choices or settings are rejected. | Critical | Integration / pinned c2j, Nix, Python | `ask.yaml`, `recipe-tests/ask.test.yaml` |
| ASK-09 | Invalid document references, unattached overview identifiers and unresolved reply uploads cannot produce a valid answer. | Critical | Integration / pinned c2j, Nix, Python, stored artifacts | `ask.yaml`, `recipe-tests/ask.test.yaml` |
| ASK-10 | Selected document metadata and producer identities survive presentation; originals and same-named reply files remain separately retrievable with unchanged bytes. | High | Integration / pinned c2j, Nix, Python, stored artifacts | `ask.yaml`, `recipe-tests/ask.test.yaml` |
| ASK-11 | Asking a question leaves the application repository unchanged and invokes no model, deployment, package-installation or Git publication operation. | Critical | Integration / pinned c2j, Nix, Python, Git | `ask.yaml`, `recipe-tests/ask.test.yaml` |
| ASK-12 | A foreign consumer resolves the question recipe and its form builder from the selected Recipes source without copying helpers into its repository. | Critical | Integration / pinned c2j, Nix, Python, isolated Git repositories | `ask.yaml`, `recipe-tests/ask-source.test.yaml` |

## Standalone checks

Run `c2j test run --file recipe-tests/ask.test.yaml` to exercise the entrypoint,
form builder and native response gate. Run the same command with
`recipe-tests/ask-source.test.yaml` to test a consumer loading the recipe and
its helpers from a separate Git repository.
