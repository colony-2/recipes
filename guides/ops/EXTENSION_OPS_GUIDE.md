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

For local extensions see the [review manifest](../../recipes/review-v2/op.yaml)
and its [renderer](../../recipes/review-v2.py). For package authoring and
execution contracts use the [c2ops guide](https://github.com/colony-2/c2ops/blob/published/EXTENSION_OPS_GUIDE.md).
