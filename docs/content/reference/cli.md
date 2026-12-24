---
title: "CLI"
weight: 41
---

Check `c2j version` against `.c2j-version` in the Recipes checkout. Run
`c2j self` to inspect the cell and task context. The installed CLI documents
available commands with `c2j --help` and flags with `c2j COMMAND --help`.

## Submit a job

A normal submission uses the default build. Custom recipes accept a Git
selector through `--advanced-recipe` or a local YAML file through
`--advanced-recipe-file`. Supply a nonblank prompt even if the recipe
only declares named inputs.

```sh
c2j submit "Run the greeting example" \
  --advanced-recipe-file docs/examples/recipes/hello-command.yaml \
  --inputs-json '{"name":"C2"}' --embed --run
```

Use `--inputs-file docs/examples/inputs/hello.yaml` in place of `--inputs-json`
to read JSON or YAML. Use `--prompt-file PATH` in place of a positional prompt
and repeat `--artifact NAME=PATH` to attach files.

## Inspect or continue

```sh
c2j list --self --embed --json
c2j job log "$JOB" --embed --json
c2j run one --job-id "$JOB" --embed
```

`--embed` selects the local JobDB. For a server, set `--jobdb` to the tenant URI.
Within a running task, use its configured connection and child submission broker.
A local embedded database cannot replace that broker.

## Test the examples

```sh
c2j test validate --directory docs/examples/tests
c2j test run --directory docs/examples/tests
```
