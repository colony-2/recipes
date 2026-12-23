# C2 recipes

This repository maintains the adaptive software-development recipe, root-owned
cell creation, authoring guides, and native c2j tests. [PURPOSE.md](PURPOSE.md)
describes this cell's responsibilities.

## Build

[`build.yaml`](build.yaml) starts [Adaptive5](recipes/adaptive5/README.md) by
default. One owner answers questions, explores options, plans with the requester
and implements changes. A separate reviewer checks the work. After verification,
implementation proceeds to the merge queue and configured publication.

```sh
c2j submit --advanced-recipe-file ./build.yaml --title "Project layout" \
  --run --embed "Where do the integration tests live?"
```

The [public inputs](build.yaml) support documents, model and reasoning overrides,
verification and a threshold for repeating review. A reserved release, direct
merge, recovery from another job, a custom iteration limit or a mismatched
delivery grant retains the [Adaptive4 workflow](recipes/adaptive4/README.md).

To switch a running job, see [workflow upgrades](recipes/adaptive5/README.md#upgrading-a-running-job).
A change to the default leaves running jobs on their pinned revisions.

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
The retained Adaptive workflow and shared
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
lives in `recipe-tests/adaptive5/`. Previous-generation regressions have their own fixtures.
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
