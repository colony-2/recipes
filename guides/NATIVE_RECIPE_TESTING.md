# Native recipe testing

Install the repository's pinned c2j runtime (source pins require Go 1.26.8;
release pins use Node.js 24):

```sh
bash scripts/install-c2j.sh /tmp/recipes-c2j
export PATH="/tmp/recipes-c2j/bin:$PATH"
c2j version
```

`.c2j-version` accepts an npm release or `source:<full Git commit ID>`.
The current pin includes native child bindings, terminal ordering, response
gates, grouped submission, and SQLite scenario controls used by the merge queue
integration tests. It also supports optional extension inputs and per-site include mocks.
The installer fetches that exact commit, checks its identity and builds with readonly
module resolution. It labels the CLI as a source build; it does not manufacture
a release number or require deployment. CI uses the same installer and records
the pin, CLI identity and Recipes commit. Keep this binary first on `PATH`,
including for recipes that invoke `c2j` themselves. Validate the exact selected
runtime when updating the pin.

## Adaptive5 verification

Run `bash scripts/test-recipes.sh /tmp/recipe-results` from the checkout.
[CI](../.github/workflows/recipes.yml) and the [repository verify hook](../.c2/recipes/hooks/build/verify.yaml)
use this same entry point. The script runs queue unit tests, validates and
executes [Adaptive5 suites](../recipe-tests/adaptive5/), and tests workflow
upgrades against a local Git mirror. Check `run.log`, `workflow-upgrade.log`
and the per-case reports. The hook saves `tests.log` and, on failure,
`test-reports.tar.gz`. It uses a `tini` subreaper for child processes.

The [Git upgrade fixture](../recipe-tests/checks/workflow_upgrade.py) creates
distinct commits for a prior caller and later receivers. A small fixture
exercises the Adaptive4 handoff contract. The suite also exercises repeated
Adaptive5 switches, refusal and failure after takeover.

For a focused check, run

```sh
c2j test run --file recipe-tests/adaptive5/owner.test.yaml --case answer
c2j test run --file recipe-tests/adaptive5/delivery.test.yaml
```

Cell creation, Ask, Go release and other standalone recipes have independent
suites. Run those explicitly when working on them. For example, use
`c2j test run --file recipe-tests/create.test.yaml`. A repository-wide
`c2j test validate --directory .` checks declarations without running those jobs.

## Test map

Paths are relative to `recipe-tests/`. CI runs the default checks.

| Behavior | Default checks |
| --- | --- |
| Build routing, owner tasks and plan alignment | `adaptive5/build.test.yaml`, `adaptive5/owner.test.yaml` |
| Review documents, images and link corrections | `adaptive5/review-links.test.yaml`, `adaptive5/owner.test.yaml` |
| Cell negotiation, external waits and delivery | `adaptive5/cells.test.yaml`, `adaptive5/wait.test.yaml`, `adaptive5/delivery.test.yaml` |
| Upgrades from Adaptive4 and Adaptive5 | `adaptive5/continue.test.yaml`, `checks/workflow_upgrade.py` |
| Queue policy, publication and conflict repair | `adaptive5/test_merge_queue.py`, `adaptive5/queue.test.yaml`, `adaptive5/queue-resolve.test.yaml`, `adaptive5/queue-repair.test.yaml` |

| Independent workflow | Opt-in checks |
| --- | --- |
| Go release | `go-release.test.yaml`, `go-release-ship.test.yaml`, `test_go_release.py` |
| Standalone questions | `ask.test.yaml`, `ask-source.test.yaml` |
| Creation review and catalog integration | `create.test.yaml`, `create-handoff.test.yaml` |
| Native registration and publication boundaries | `cell-registration.test.yaml`, `registered-cell-publication.test.yaml`, `creation-publication.test.yaml` |
| Creation response repair and artifact matching | `result-repair.test.yaml`, `artifact-result.test.yaml` |
| Retained creation brief, presentation and optional synthesis | `review-*.test.yaml` |

## Authoring cases

For a parent routing test, put each include site under `mocks.includes`. A state
uses `root/<state>`. An include inside a sequence uses its zero-based position,
such as `root/configure/[1]`. Give each site one response per visit. Assert the
order and bound inputs in `include_calls`. The parent still executes its own
commands and transitions. Exercise the real included recipe where its effects
matter. [Queue example](../recipe-tests/adaptive5/queue.test.yaml)

Configure the op's declared tools, including Nix, as described in
[c2ops worker setup](https://github.com/colony-2/c2ops/blob/published/NIX_PACKAGES.md).
Runtime cases still resolve op manifests when model responses are mocked.

Use ordinary cases with explicit mocks for branch coverage. Add `runtime: {}`
when the test needs actual Git snapshots, artifact/object storage, input/review
submission, child jobs, waiting, or merges. c2j creates disposable JobDB and cell
repositories and runs normal workers, including children. It never uses the
home embedded database for these cases.

Runtime mocks can match a node, selector, and cell. They are consumed in order;
`repeat: true` is useful for a command used repeatedly.
Mock only external decisions. Declare `behavior.artifacts`, `effects.worktree`,
`effects.objects`, and `effects.children` to produce real persisted data and
broker-submitted children. Do not invent object storage keys in runtime cases.
Declare `runtime.responses` with input node paths, fields, and attachment-file
paths to answer real reviews. Fixture paths resolve relative to the suite.

Runtime suites use the recipe's normal command execution without sandbox overrides.
Nix supplies op manifests even when model responses are mocked. Build uses the
Codex op's enforced schema rather than a second recipe-level schema gate.
There is no separate Python/Go test server or client to install.

Use CEL assertions over `outputs`, `calls`, `reviews`, `artifacts`, and
`repositories` to check routing and actual upstream file changes. Use
`expect_error` for a specific expected execution failure; unrelated errors and
timeouts still fail. See the c2j native-testing guide for the complete schema.

Live suites are opt-in. Keep real model credentials out of deterministic
fixtures. Use `--include-live` only for an intended live run.

## Ownership

Test recipe decisions, documents, prompts, sessions, dependencies, and merge
policy here. Put compiler, CLI, lease, worker-replay, snapshot, object-storage,
and input API regressions in c2j. Put Codex adapter implementation tests in c2ops.

Some mock cases select `options.validation_mode: path_only`: a fresh-session
case must not validate an unselected resume branch against a null checkpoint.
The default `all` mode remains useful for whole-graph checks. Runtime cases are
structurally validated; their actual path and assertions execute under `run`.

The current build and consultation suites use native integration cases. A
structural preflight alone is not a passing behavior test; `run` executes the
state transitions, review responses, and assertions.

Use `runtime.observe_files` to select cell-relative files to record before each
op. Assert on `calls[].worktree` for retained candidates or absent foreign edits.
Compare `calls[].inputs.inputs.session` to the preceding model call's
`outputs.session` when exact checkpoint routing matters. A matching object type
alone does not prove that the intended checkpoint was used.

Use real failed children for diagnostic contracts. A failed attempt can have an
empty top-level artifact map while its native failure envelope contains stored
execution logs. Assert file content and stored identity after materialization,
not only the existence of one expected filename. Include conflicting filenames
and wrapped causes. Negative guard tests must satisfy unrelated guards, assert
the actual rejection, and have a successful control; remove each guard in a
temporary copy to confirm its corresponding test fails.

## Choosing a fixture

Start with the [authoring scenarios](../examples/authoring/README.md). For overlapping operation mocks, a matching node path and operation takes priority, followed by a path alone and then the operation alone. Declaration order resolves ties. Match a selector explicitly for an extension. See [native testing in c2j](https://github.com/colony-2/c2j/blob/main/GUIDE-Native-Recipe-Testing.md).

A mocked `recipe_case` can test routing. To prove a worker can read staged resources, use an `integration_case` with a compatible c2j, isolated sources and a real command reading the files from a different checkout. An agent mock cannot establish skill discovery. Shared recipes currently run without resource declarations.
