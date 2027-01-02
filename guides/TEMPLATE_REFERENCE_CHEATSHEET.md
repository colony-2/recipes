# Expressions used by the shared recipes

Choose the [scope](NODE_SCOPE_SPEC.md) first. Use a single CEL expression for a typed value, interpolation for a message and a bare CEL condition for `when`.

```yaml
inputs:
  files: ${{ inputs.?files.orValue({}) }}
  title: "Check {{ inputs.title }}"
  model: ${{ inputs.agent.?model.orValue('') }}
```

```yaml
transitions:
- to: inspect
  when: has(outputs.result) && outputs.result.status=='stuck'
- to: done
  when: 'true'
```

Guard absent values with `has` or an optional lookup. Check a list's size before indexing. For an extension setting whose absence selects the manifest default, use [optional inputs](ops/EXTENSION_OPS_GUIDE.md).

## JSON and types

| Need | Expression |
| --- | --- |
| Parse command output | `json_parse(sequence.read.outputs.stdout)` |
| Encode a value for a string field | `json_stringify(inputs.settings)` |
| Select a nested field | `jq(inputs.payload, '.user.id')` |
| Select a set of documents | `jq(inputs.files, 'with_entries(select(.key\|startswith("plan/")))')` |
| Pass dynamic data to a static jq program | `jq([inputs.files, inputs.extra], '.[0]+.[1]')` |
| Convert a number or boolean | `int(inputs.limit)`, `double(inputs.rate)`, `string(inputs.count)`, `bool(inputs.enabled)` |

The [review builder](../recipes/adaptive5/review.yaml) stores multiline jq in a YAML block scalar under `vars` and passes the form as data. This keeps user text out of the program. Quote YAML scalar values containing ambiguous punctuation. For the full helper list and Go template syntax, see [c2j data and context](https://github.com/colony-2/c2j/blob/main/skills/c2j-recipes/references/data-context-artifacts.md).
