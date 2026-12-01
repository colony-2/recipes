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
integration tests. It also supports optional extension inputs, per-site include mocks and recipe-authored status in job history.
The installer fetches that exact commit, checks its identity and builds with readonly
module resolution. It labels the CLI as a source build; it does not manufacture
a release number or require deployment. CI uses the same installer and records
the pin, CLI identity and Recipes commit. Keep this binary first on `PATH`,
including for recipes that invoke `c2j` themselves. Validate the exact selected
runtime when updating the pin.
Run `recipe-tests/create.test.yaml` and
`recipe-tests/create-handoff.test.yaml` for its review, publication, and handoff
coverage; these use disposable repositories and do not create GitHub repositories.
Creation's publication, lifecycle, root-failure, routing, coordination and permission
suites also use these disposable repositories. Full-flow registration is scripted
because seeded cells already exist; `cell-registration.test.yaml` exercises the
real registration command and grant boundaries. `creation-lifecycle.test.yaml`
uses native response gates and an isolated child timeout; no production timeout
is added.
For a parent routing test, put each include site under `mocks.includes`. A state
uses `root/<state>`. An include inside a sequence uses its zero-based position,
such as `root/configure/[1]`. Give each site one response per visit. Assert the
order and bound inputs in `include_calls`. The parent still executes its own
commands and transitions. Exercise the real included recipe where its effects
matter. [Working multi-site example](../recipe-tests/adaptive3/pilot-routing.test.yaml)

Configure the op's declared tools, including Nix, as described in
[c2ops worker setup](https://github.com/colony-2/c2ops/blob/published/NIX_PACKAGES.md).
Runtime cases still resolve op manifests when model responses are mocked.

```sh
c2j test validate --directory .
c2j test run --directory . --case-timeout 10m --out-dir .c2/test-results
c2j test run --file recipe-tests/adaptive3/default-build.test.yaml --case default-public-explanation
```

Discovery recursively finds `*.test.yaml`, `*.test.yml`, `*.test.json`, and
`*.scenario.md`. Each suite declares `recipe`, relative to that suite. Tests
are text declarations; adding one does not require editing a manifest or runner.
The result directory includes aggregate and per-suite/per-case reports. Any
required failure returns nonzero; the runner attempts the remaining suites.

[GitHub Actions](../.github/workflows/recipes.yml) runs the shared repository checks on Linux for pushes to `main` and pull requests. Existing
setup actions provide Nix, the public `colony2` Cachix cache, Node.js, pnpm,
Python, and uv. Ops provision their declared tools through Nix. No model
credentials or cache upload credentials are required. The
`recipe-test-results` artifact retains the selected c2j release, complete log,
and runner reports for 14 days, including failed runs. A manual workflow run uses
the same pin. Before the full suites, CI requires a successful authored packaged
agent smoke: nested adaptive advice returning through native state. Model
responses are deterministic; package resolution, secrets, workspaces, checkpoints,
artifact binding, and nested parent restoration execute normally. Rewriting selectors or
removing declared tool requirements is not equivalent to this smoke test.

The [Recipes verify hook](../.c2/recipes/hooks/build/verify.yaml) installs the same
pinned c2j and runs the [shared checks](../scripts/test-recipes.sh) from the candidate
repository root, including for assignments targeting a subdirectory. The hook returns
`tests.log` and archives any generated reports on failure. While editing, run focused
cases locally.
The hook runs the shared script under the declared `tini` subreaper. Native fixture
Git processes can outlive their parents; collecting those descendants prevents
zombie accumulation when the worker container's PID 1 does not reap them. The shared script uses c2j's validation manifest for suite selection. After the authored
smoke suite passes, it runs three suites concurrently, with two native case workers
per suite. Set `RECIPE_TEST_SUITE_JOBS` and `RECIPE_TEST_CASE_JOBS` to adjust
the worker counts. Each suite writes its own log and native case reports under
`results/suites/<suite path>/`. The aggregate summary reports every failed suite.
The hook reuses the focused Backstop results from the same verification run.
The package evidence check reads the native suite reports directly. The review declaration unit tests exercise all shared contract vectors. A native rejection case checks that invalid settings stop before the form opens.
A verify-hook change follows this same candidate verification path.
The shared script also runs the [question resumption check](../recipe-tests/checks/ask_resumption.py).
It builds a bounded native client against the immutable c2j source pin using the
already configured Go toolchain, then exercises actual question input and artifact
storage across separate SQLite runner processes. It also checks native child
cancellation and Adaptive's existing child collector. No deployed service is used.
The shared script also runs `test_tools.py` and `test_schemas.py` through Python
unittest discovery, before the native suites. These exercise the production
validators and response schemas; a failed test stops verification and remains in
`validators.log`. The hook declares PyYAML, Pillow, jsonschema, cmark, yq and Git;
CI provisions the same Python libraries and command tools before the shared script.
`recipe-tests/repository-verify.test.yaml` loads the actual Recipes hook through
Adaptive3 with disposable installer/suite entrypoints. It checks identity logging,
success, materialized failure reports and orphan collection without recursively
running the full suite.

For executable examples, see the
[verification cases](../recipe-tests/adaptive/verification.test.yaml) and their
[recipe fixture](../recipe-tests/adaptive/verification.yaml). They use repository
hooks, pass command execution through to the runtime, and assert `allowed` and
`result.status` for successful and failed checks.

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

For the bounded package correction, also run:

```sh
python3 recipe-tests/checks/package_preparation.py --out-dir /tmp/package-preparation
```

This runs two native SQLite fixtures and checks their retained successful-task
setup envelopes by invocation identity, attempt, repository snapshot and digest,
exact package reference, scope and preparation outcome. It verifies staging before
the fresh probe and parent preparation after rejected adoption following a real
successful child. CI runs this check because the pinned assertion CEL environment
cannot decode the snapshot's base64 JSON. The selected records are written to
`preparation-evidence.json`. Missing, redacted or incomplete evidence fails.
These successful records do not establish a complete preparation stream, cold
installation, worker replacement, interrupted durable continuation or child-only
cancellation. Synthetic or harmless uv checks do not verify private pnpm builds.

For cold-install rejection evidence, run:

```sh
python3 recipe-tests/checks/package_negative_preparation.py --out-dir /tmp/package-negative-preparation
```

These controls intercept only repository tool installations with a synthetic
allowlist. Validator Python environments still use real uv, captured before the
fixture changes PATH: `venv` and `pip compile`, `sync`, and `list` are forwarded
with their original arguments and exit status. Each fresh case retains separate
Python preparation and repository installer logs. This keeps Python dependencies
available without changing the assertions about rejected repository additions.

This runs five paired native cases: configuration symlink, dangling symlink,
unsafe parent, altered approved check and unexpected addition. Each invocation
starts with its own empty cache, exact synthetic package allowlist, external
target and installer log. Healthy controls must cold-install and probe the exact
addition; negative cases must retain target bytes, reject for the expected reason
and avoid addition-install and probe markers. Regular rejected configurations also
compare before/after bytes in native tasks. The worker rejects symlink cases
before the validator body and cannot run a following inspection task; their
external targets are compared after the runner drains. This does not establish
complete C14/C20 acceptance or observe warm hits and failed-task setup envelopes.

The shared CI and verify-hook script invokes both preparation checks. The cold
check's `.cases.yaml` declaration is intentionally
outside ordinary `*.test.yaml` discovery because it requires the wrapper's isolated
synthetic installer and target paths. The wrapper uses the native compiler/runner,
changes only the case-owned target input and fixture-relative observer path, and
retains logs/caches until each invocation completes. Use a fresh output directory
for a rerun; an existing invocation directory is rejected. Selected results are
written to `negative-preparation-evidence.json`. No pnpm build behavior is simulated
or certified by this synthetic uv fixture. Required lifecycle acceptance remains
incomplete where the public pin lacks controls; owner advice does not waive it.

## Live suites

Live suites declare `live: true` and are reported as `excluded_live` by default.
They require the recipe's normal credentials, skill sources, and execution tools:

```sh
c2j test run --directory . --include-live --case-timeout 45m --out-dir .c2/live-results
```

Only run this when live model work is intended. A missing credential or tool
fails the selected case; exclusion is never reported as a passing test.

For the question recipe's ASK-18–20 agent observations, submit the diagnostic
from the candidate workspace:

```sh
c2j submit 'Run live publication-question acceptance samples.' --self \
  --advanced-recipe-file recipes/smoke/ask-agent-acceptance.yaml \
  --from-workspace-now --json
```

This root recipe declares the model credential and uses the configured provider,
model and reasoning settings. It runs the pinned native test runner against six
disposable consumers and an actual separate candidate Recipes Git source. Only
source facts and human replies are controlled; model operations run live. No
production publication occurs. Credentials remain in private temporary declarations
and are redacted from retained reports. The result contains native forms, replies,
child results, selected agent transcripts and executable check records under
`observations/`. Inspect failures there before submitting a corrected attempt.
Ordinary verification runs the driver's `--validate-only` path without credentials.
For a focused retry, add `--inputs-json '{"cases":["automated","git-only","optional"]}'`
to the submission. The default remains all six samples. Live reports retain up to
8 MiB per artifact so verbose agent transcripts remain inspectable.
Use `--inspect-summary PATH --out-dir DIR` to check retained native samples again
without duplicating live work. A successful behavior check does not override a
failed runner assertion; diagnose any difference and report both honestly.

## Ownership

Test recipe decisions, documents, prompts, sessions, dependencies, and merge
policy here. Put compiler, CLI, lease, worker-replay, snapshot, object-storage,
and input API regressions in c2j. Put Codex adapter implementation tests in c2ops.
The [migration map](NATIVE_TEST_MIGRATION.md) records the split and retired tests.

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

Adaptive consultation cases cover native feedback, nested advice and session
reuse without a checkpoint-file API. The packaged smoke is
`native-nested-advice-returns-once`. These cases do not restart a worker.
The supplemental `native-state-boundary` probe checks suspended-parent payloads
and selected document materialization with session markers; those markers do not
prove Codex checkpoint restoration. A durable-continuation claim additionally
requires a recorded restart and uninterrupted control, inspecting actual retained
sessions, human direction, documents and routing. Inspect bindings and produced
artifacts as well as final outputs to exclude state-file round trips. Native failed-child cases confirm that the attempt's goal stays
open. Mocked goal status cases cover recipe branching; they do not
exercise an open goal's replacement/wakeup lifecycle.

For deterministic multi-job checks, use `runtime.controls.scenario` with the
SQLite backend. The queue publication scenarios in
[`queue-publication-scenario.test.json`](../recipe-tests/adaptive3/queue-publication-scenario.test.json)
admit real callers before their shared receiver can lease, advance the branch
before publish workspace preparation, and select caller versus receiver
cancellation independently. They also declare worker stop/join, runtime reopen
and a native post-merge continuation. The ordinary scenarios in
[`ordinary-publication-scenario.test.json`](../recipe-tests/adaptive3/ordinary-publication-scenario.test.json)
cover advancement, failed native merge and cancellation before checkout.

These declarations exercise the production recipe includes and hook adapter.
They add no runtime service or worker restart authority. Scenario outcomes and
dispatch prohibitions remain required checks after expected job failures;
declaring a restart is not evidence that publication recovered. Keep failures
failed until the exact-source and retained-byte assertions pass. See the pinned
c2j native-testing guide for the supported controller schema.

## Child report recovery checks

`recipe-tests/adaptive3/child-recovery.test.yaml` exercises child results,
invalid reports, and child retry. Run it explicitly:

```sh
c2j test run --file recipe-tests/adaptive3/child-recovery.test.yaml --case-timeout 3m
```

The pinned public source runtime supports `effects.children[].await: terminal`,
response `after_call` gates and ordered native events. The public-build dependency
suite uses `bind` and `outputs_expr` to name actual generated child IDs in scripted
agent decisions. It covers reassignment, required failures, active work, completed
continuation reuse, human resolution of ambiguity, current verification and withheld
outcome approval. Focused dependency tests bind IDs through ordinary recipe inputs.
These controls exercise orchestration; scripted choices do not evaluate model
interpretation. The older npm 0.0.124 release lacks these fixture capabilities.
