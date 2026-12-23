# Extension Ops Guide

## Forward a caller’s optional setting

Keep the default in the extension manifest. Use a CEL optional at the call site
when the caller might omit a value.

```yaml
optional_inputs:
  model: ${{ inputs.agent_settings.?model }}
```

An absent key leaves the manifest default in effect. A present value is passed
to the extension. Normalize legacy empty strings before lookup if your caller
treats them as omission. See [the Adaptive5 owner turn](../../recipes/adaptive5/turn.yaml).

## Overview

Extension ops package an operation with a manifest and executable command.
For shared c2ops, use published Nix packages. Local/Git source ops remain supported.

Selector forms:

- cell-local extension ops: referenced by local path such as `./tools/ops/echo`
- git-backed extension ops: referenced by git selector such as `git+https://github.com/acme/repo.git//tools/ops/echo@main`
- prebuilt Nix ops: `nix:github:colony-2/c2ops/published#rule_gate`

At runtime, an extension op receives a JSON input object on stdin and is expected to write JSON on stdout.

## Choosing A Selector

Use `nix:github:colony-2/c2ops/published#<package>` for the shared ops. The skill
entrypoint uses `#skill-run`; `#codex`, `#rule_gate`, `#llm2`, `#gha`, and
`#gha-many` retain their names. Reference these directly in `op:`. Do not wrap
them in `extension_execution` or repeat the package in dependencies.

Nix packages expose a manifest via `passthru.c2j` and install the same document
at `share/c2j/op.json`. Their `command` starts with a package-relative `bin/`
executable; `run` and `shell` are not supported. Current c2j `main` inspects the
manifest and records the exact output before installation. Workers substitute
prebuilt outputs from configured, trusted caches; they never build a missing op.
Configure the public `colony2` cache using the
[c2ops setup instructions](https://github.com/colony-2/c2ops/blob/published/NIX_PACKAGES.md).
CI advances `published` only after both architectures finish testing, uploading,
and verifying downloads. A pending or failed publication leaves the branch on
the previous available release. Recorded invocations retain their package
identity when the branch moves; cached resolutions may lag behind promotion.
Use `main` only for development against potentially unpublished outputs.

Use a cell-local path when the op lives alongside the current cell or repository content.

Local selector:

```yaml
sequence:
  - id: say_hi
    op: ./tools/ops/echo
    inputs:
      message: hello
```

Git selector:

```yaml
sequence:
  - id: say_hi
    op: git+https://github.com/acme/repo.git//tools/ops/echo@main
    inputs:
      message: hello
```

Supported selector forms:

- `./path/to/op`
- `../path/to/op`
- `git+<repo-url>//<repo-relative-path>@<ref>`
- `nix:github:<owner>/<repo>/<ref>#<package>`

Resolution notes:

- for local recipes, `./...` and `../...` resolve from the local project/worktree
- for git-backed recipes, same-repo `./...` selectors resolve within the recipe source repo at the recipe's ref
- same-repo selectors must not escape the recipe source repo with `../...`
- this guide documents the selector-based author model rather than the old discovered-op compatibility path

## Manifest

The following manifest fields and examples describe local/Git source ops,
whose directories contain `op.yaml`. For the Nix packaging contract, see
[c2j's extension guide](https://github.com/colony-2/c2j/blob/main/EXTENSION_OPS.md).

Example:

```yaml
name: echo
description: Echo input back to the caller
version: 1.0.0

shell: bash
run: python3 main.py

env:
  PYTHONUNBUFFERED: "1"

input_schema:
  type: object
  required: [message]
  properties:
    message:
      type: string
    ref:
      type: string
      default: "${{ context.git.ref }}"

output_schema:
  type: object
  properties:
    message:
      type: string
```

## Manifest Fields

- `name`: optional display/runtime name.
- `description`: optional description.
- `version`: optional version string.
- `shell`: shell used with `run`. Defaults to `bash` when available, otherwise `sh`.
- `run`: shell command to execute.
- `command`: argv form alternative to `run`.
- `env`: extra environment variables added to the process.
- `timeout`: runtime-supported override; Recipes must omit it, including in manifests.
- `input_schema`: required JSON Schema-like input schema used for validation and defaults.
- `output_schema`: required JSON Schema-like output schema used to validate stdout.

The process working directory is engine-controlled. For selector-resolved extension ops, it is the op directory.

## Inputs

Recipe inputs are passed under the node's `inputs:` block:

```yaml
sequence:
  - id: say_hi
    op: ./tools/ops/echo
    inputs:
      message: "${{ inputs.title }}"
```

The runtime behavior is:

1. Start with the authored `inputs` map.
2. Apply any extension-op schema defaults from `input_schema`.
3. Resolve template and CEL expressions.
4. Validate the resolved payload against `input_schema`.
5. Marshal that payload to JSON and pass it to the extension process on stdin.

### Defaults

Extension ops use the standard schema `default` keyword inside `input_schema`.

Example:

```yaml
input_schema:
  type: object
  required: [message, ref]
  properties:
    message:
      type: string
    ref:
      type: string
      default: "${{ context.git.ref }}"
    config:
      type: object
      properties:
        label:
          type: string
          default: "${{ inputs.title }}"
```

Key points:

- defaults only fill missing fields
- explicit user input wins
- string defaults can use normal `{{ ... }}` and `${{ ... }}`
- defaults can be nested inside objects and arrays
- `required` plus `default` is allowed

## Process Contract

### Stdin

The extension process receives a single JSON object on stdin.

Example stdin:

```json
{"message":"hello","ref":"main"}
```

### Stdout

The process must write JSON to stdout.

The simplest form is a plain output object:

```json
{"message":"hello"}
```

Stdout may also use this envelope:

```json
{
  "output": {
    "message": "hello"
  },
  "artifact_refs": {
    "report": {
      "external": {
        "url": "https://example.com/report.txt",
        "expand": false
      }
    }
  }
}
```

Notes:

- extension ops understand the `output` / `artifact_refs` envelope
- if `output_schema` is present, the final output object is validated against it

## Environment

Extension ops do not receive implicit runtime metadata environment variables.

Current behavior:

- the declared input payload is delivered on stdin as JSON
- host execution does not inherit the ambient parent process environment
- manifest `env` is the only environment passed to the extension process

So the process boundary is explicit:

- stdin carries the structured input payload
- manifest `env` carries any additional environment the extension author intentionally declared

## Process paths

Omit op sandbox configuration as c2j removes that support. Use
`context.environment.op.*` for paths passed to the extension process.

```yaml
sequence:
  - id: summarize
    op: ./tools/ops/summarize-artifacts
    inputs:
      artifact_inbox_path: "{{ context.environment.op.inbox }}"
      artifact_outbox_path: "{{ context.environment.op.outbox }}"
```

## Validation Timing

Extension ops are resolved at execution time.

That means:

- the static recipe schema only knows that `inputs` is an object
- concrete `input_schema` validation happens after the op is resolved
- defaults are still applied before template resolution once the op is resolved

## Example

Directory:

```text
tools/
  ops/
    echo/
      op.yaml
      main.py
```

`op.yaml`:

```yaml
name: echo
shell: bash
run: python3 main.py
input_schema:
  type: object
  required: [message, ref]
  properties:
    message:
      type: string
    ref:
      type: string
      default: "${{ context.git.ref }}"
output_schema:
  type: object
  properties:
    echoed:
      type: string
    ref:
      type: string
```

`main.py`:

```python
import json
import sys

payload = json.load(sys.stdin)
json.dump(
    {
        "echoed": payload["message"],
        "ref": payload["ref"],
    },
    sys.stdout,
)
```

Recipe:

```yaml
id: example
version: "1.0"
input_schema:
  title:
    type: string
    required: true
sequence:
  - id: echo
    op: ./tools/ops/echo
    inputs:
      message: "${{ inputs.title }}"
outputs:
  echoed: "${{ sequence.echo.outputs.echoed }}"
  ref: "${{ sequence.echo.outputs.ref }}"
```

If the recipe is run with:

```yaml
title: Hello World
```

The extension process receives stdin equivalent to:

```json
{"message":"Hello World","ref":"<resolved from context.git.ref>"}
```

## Practical Guidance

- Prefer stdin JSON for all business inputs.
- Use manifest `env` only for explicit process configuration that is not part of the typed input payload.
- `input_schema` and `output_schema` are required so validation failures are immediate.
- Use schema `default` for missing-field behavior instead of baking defaults into the script. Use CEL expressions/templates to automatically configure common context values.
- Use cell-local paths for ops that live with the current cell or repo.
- Prefer Nix selectors for published shared ops; use Git selectors for source-based development.
