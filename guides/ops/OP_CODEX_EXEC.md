# c2ops `codex` Op

Runs Codex CLI non-interactively through the selector-backed c2ops extension and returns normalized status/summary.

Use this selector form in recipes:

```yaml
op: nix:github:colony-2/c2ops/published#codex
```

The skill entrypoint is `nix:github:colony-2/c2ops/published#skill-run`.
Both packages use saved sessions. See the [owner turn](../../recipes/adaptive5/turn.yaml)
for a fresh session and a resumed checkpoint.
In deterministic tests, mock model responses by selector or node path, or match
`extension_execution` when unambiguous. Package metadata still requires Nix.

## API configuration and secret references

Bind the Codex API secret explicitly in each calling recipe node:

```yaml
inputs:
  api:
    api_key: ${{ context.secrets.?codex_api_key.orValue(null) }}
```

With c2j's trusted-input permissions model, references authored in the root
recipe repository, including its same-repository includes, resolve without a
`perms` block. This applies to both Codex selectors. Optional references preserve
the default provider when API settings are absent. Leave `api.base_url` to the
op manifest's default config reference; config references require neither a
permission grant nor an explicit recipe binding.

Bind `api.api_key` explicitly: the c2ops manifest's secret default originates in
another repository and still requires a grant if used implicitly. The trust root
is the repository containing the root recipe, regardless of the target workspace.

Supplying the credential as an input does not grant the op permission to retrieve
it again through `c2j secret get`. Omitting `perms` preserves the normal delegated
Git-profile and child-job submission defaults. Add delegated grants only when an
op actually needs those additional runtime capabilities. Enclosing ceilings
still constrain secret references.

When a project recipe includes these recipes across a repository boundary, the
caller must authorize `codex_api_key` at that include, for example:

```yaml
include: git+https://github.com/colony-2/recipes.git//build.yaml@main
perms:
  jobdb:
    secrets:
      resolve: [codex_api_key]
    jobs:
      submit: true
```

That include policy authorizes the included recipe's input references and bounds
its delegated capabilities; it does not itself put the model secret into every
op's lease. Add any required concrete Git-profile secret names to the boundary
policy. Submitting the shared recipe directly establishes its repository as the
trust root and needs no such include policy.

See c2j's [node permission guide](https://github.com/colony-2/c2j/blob/main/GUIDE-Node-Permissions.md)
for the runtime contract.

This op also emits output artifacts:
- `stdout.jsonl`
- `stderr.txt`

## Session and outputs

Use `instructions` for a new session and `prompt` for the current task. Pass the
returned session checkpoint when resuming. Use the current [operation paths](../authoring/context.md).
The [owner turn](../../recipes/adaptive5/turn.yaml) checks `status` and
`output_schema_valid` before consuming `response`. The [creation helper](../../recipes/create/helpers/agent-turn.yaml)
also selects which files cross the task boundary. Keep raw diagnostics private.

## Skill Source Resolution

When `skills` refs are provided, c2ops `codex`:
1. Resolves each ref to a concrete commit.
2. Fetches/checks out repository content for that commit.
3. Copies all subdirectories under the referenced skills root into the invocation skill staging area.
4. Emits resolved refs in `skills_installed` output.

Skills and credentials are invocation configuration, not session contents.
Supply needed skill sources on every call. Local skills reside in `.agents/skills`.
Session objects exclude credentials, config.toml, and installed skills.

See the [published manifest](https://github.com/colony-2/c2ops/blob/published/codex/op.yaml)
for installed inputs and outputs. The [shared recipe guides](../../runtime/README.md)
are available by URL. They are not automatically installed as skills.
