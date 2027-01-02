# C2 recipes

This repository maintains the adaptive software-development recipe, root-owned
cell creation, authoring guides, and native c2j tests. [PURPOSE.md](PURPOSE.md)
describes this cell's responsibilities.

## Build

[`build.yaml`](build.yaml) starts [Adaptive5](recipes/adaptive5/README.md) for new
builds. One owner answers questions, explores options, plans with the requester
and implements changes. A separate reviewer checks the work. The requester
reviews the summary and files and can ask questions or request changes.
Local changes go through verification and merge approval. With no local changes,
the requester can accept completion without running the hook or merge queue.

```sh
c2j submit --advanced-recipe-file ./build.yaml --title "Project layout" \
  --run --embed "Where do the integration tests live?"
```

The [public inputs](build.yaml) support documents, model and reasoning overrides,
verification, review size, negotiation limits and retries. Unsupported legacy
options fail before work starts. For a reserved release, direct merge or
job-ID recovery, use a pinned older revision that supports those controls.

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
[examples](examples/build-hooks/README.md). Adaptive5 uses verify and publish.
The [Go release recipe](recipes/go-release/README.md) can run from the publish
hook. The [question recipe](ask.yaml) remains available independently.

## Cell creation

[`create.yaml`](create.yaml) runs in the cell named `root`. Human review covers
cell names, repository identities and exact initial purposes.
After approval it registers cells with `c2j cell create`, starts destination-owned
initialization jobs, and completes after every required initialization succeeds.
Successful creation returns the legacy `merged: true` alias with an empty
`merged_hash`; creation preserves root configuration and history.
Creation alone does not complete the original feature request.
The [creation workflow](recipes/create/workflow.yaml), [review helpers](recipes/create/helpers/README.md)
and [initialization job](recipes/create/initialize.yaml) live in [`recipes/create/`](recipes/create/README.md).

## Tests

Use the c2j runtime pinned in [`.c2j-version`](.c2j-version), Nix with flakes,
and the public `colony2` Cachix cache. [CI](.github/workflows/recipes.yml) installs
these dependencies and records the exact runtime version. Install the selected runtime
with `bash scripts/install-c2j.sh /tmp/recipes-c2j` and put `/tmp/recipes-c2j/bin`
first on `PATH`; see [native testing](guides/NATIVE_RECIPE_TESTING.md).

```sh
bash scripts/test-recipes.sh /tmp/recipes-results
```

CI and the Recipes verify hook run the [Adaptive5 checks](recipe-tests/adaptive5/statements.md).
These cover the build, handoffs, review, merge queue, publication and upgrades.
The tests script model responses and exercise real local Git repositories.
Run a standalone recipe's own suite explicitly when changing it.

```sh
c2j test run --file recipe-tests/create.test.yaml
c2j test run --file recipe-tests/ask.test.yaml
c2j test run --file recipe-tests/go-release.test.yaml
```

## Authoring

Read the [authoring guide](guides/RECIPE_AUTHORING_GUIDE.md),
[operation catalog](guides/ops/README.md), and [scope rules](guides/NODE_SCOPE_SPEC.md).
Use `c2j self` to confirm the cell, then submit local recipe YAML directly;
there is no separate recipe registry/update step.

Use [runtime guidance](runtime/README.md) for a job in progress. The [maintainer index](guides/README.md) links to [runnable examples](examples/authoring/README.md) and contracts. [Opt-in skill checks](recipes/smoke/) exercise the external
skill runner. Use Git history for reports about earlier workflows.
