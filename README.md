# C2 recipes

This repository maintains the adaptive software-development recipe, root-owned
cell creation, authoring guides, and native c2j tests. [PURPOSE.md](PURPOSE.md)
describes this cell's responsibilities.

## Build

[`build.yaml`](build.yaml) runs [Adaptive4](recipes/adaptive4/README.md).
One owner chooses discrete activities and keeps responsibility for the result.
A work task can report the result and select the next activity in a single turn.
C2 records progress, runs the activity and returns any new evidence. A simple
change can start with implementation. See the [build process](ADAPTIVE_BUILD_PROCESS.md)
and [principles](guides/adaptive4/PRINCIPLES.md).

```sh
c2j submit --recipe-file ./build.yaml \
  --inputs-json '{"title":"Retry handling","prompt":"Add retry handling"}' --run --embed
```

`prompt` is required. The [public inputs](build.yaml) also support a title, target
directory, documents, verification and queue settings, model overrides, recovery
and delivery authority. A release reservation requires its own human decision.

Edit a task brief in [activities/](recipes/adaptive4/activities/). The owner receives
[standing instructions](recipes/adaptive4/owner/instructions.yaml) at session start.
An organization can supply build hooks and ask for specialist checks.
The owner can consult another cell, negotiate an assignment and collect a child
job's result when needed.

Use the [documentation map](guides/README.md) and
[general improvement guidance](guides/RECIPE_IMPROVEMENT_GUIDE.md) for recipe work.
For analysis of observed job behavior, the repository skill
[audit-recipe-jobs](.agents/skills/audit-recipe-jobs/SKILL.md) works within ordinary
build phases and existing hooks. Put the JobDB, bounded cohort, and constraints
in the normal build request. The [backgrounder index](guides/self-improvement/README.md)
explains invocation, evidence, planning, tests, and later observation.

Repository hooks live under `.c2/recipes/hooks/build/`. See the
[hook guide](guides/BUILD_HOOKS_USER_GUIDE.md) and
[examples](examples/build-hooks/README.md). Package requests use the explicit
reference/probe contract and the configured package approval policy; accepted
changes are validated before adoption.

## Cell creation

[`create.yaml`](create.yaml) runs in the cell named `root`. Human review covers
cell names, repository identities and exact initial purposes.
After approval it registers cells with `c2j cell create`, starts destination-owned
initialization jobs, and completes after every required initialization succeeds.
Successful creation returns the legacy `merged: true` alias with an empty
`merged_hash`; creation preserves root configuration and history.
Creation alone does not complete the original feature request.
See [creation behavior and failure handling](recipes/create/README.md).

The helpers still needed by creation remain in [`recipes/kernel/`](recipes/kernel/README.md).
The old heavy/light build, ticket/job workflows, superpowers family, and their
exclusive helpers and tests have been removed.
Adaptive4 is the default build path. The retained Adaptive workflow and shared
helpers live in `recipes/adaptive/`. Adaptive2 has been retired.

## Tests

Use the c2j runtime pinned in [`.c2j-version`](.c2j-version), Nix with flakes,
and the public `colony2` Cachix cache. [CI](.github/workflows/recipes.yml) installs
these dependencies and records the exact runtime version. Install the selected runtime
with `bash scripts/install-c2j.sh /tmp/recipes-c2j` and put `/tmp/recipes-c2j/bin`
first on `PATH`; see [native testing](guides/NATIVE_RECIPE_TESTING.md).

```sh
c2j test run --directory . --case-timeout 10m --out-dir .c2/test-results
```

Deterministic suites mock model responses and declare human answers while exercising
native artifacts, Git, reviews, child jobs and publication. Public build coverage
lives in `recipe-tests/adaptive4/`. Previous-generation regressions have their own fixtures.
Older Adaptive and shared-helper regressions live in `recipe-tests/adaptive/`.
Creation coverage is in `recipe-tests/`. Documentation examples are also discovered. Live model/skill checks
are opt-in with `--include-live` and require configured authentication.

See [retirement expectations](recipe-tests/retirement-statements.md),
[coverage ownership](guides/NATIVE_TEST_MIGRATION.md), and
[the cleanup assessment](guides/ASSESSMENT_LEGACY_WORKFLOW_REMOVAL.md).

## Authoring

Read the [authoring guide](guides/RECIPE_AUTHORING_GUIDE.md),
[operation catalog](guides/ops/README.md), and [scope rules](guides/NODE_SCOPE_SPEC.md).
Use `c2j self` to confirm the cell, then submit local recipe YAML directly;
there is no separate recipe registry/update step.

`docs/examples/` contains small executable examples. `recipes/smoke/` contains
opt-in execution checks. Historical proposals and audits in `guides/` describe
past revisions and are not alternate active workflow contracts.
