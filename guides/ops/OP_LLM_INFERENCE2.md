# Structured replies with llm2

Use `nix:github:colony-2/c2ops/published#llm2` for a single model call. Bind the configured provider, model and appropriate credentials per the [published manifest](https://github.com/colony-2/c2ops/blob/published/llm2/op.yaml).

```yaml
- id: assess
  op: nix:github:colony-2/c2ops/published#llm2
  inputs:
    default_provider: ${{ inputs.provider }}
    default_model: ${{ inputs.model }}
    prompt: ${{ inputs.prompt }}
    response_schema:
      type: object
      required: [summary]
      additionalProperties: false
      properties:
        summary: {type: string}
```

The structured `response` is a JSON string. With `response: '{"summary":"One change."}'`, use `${{ json_parse(sequence.assess.outputs.response).summary }}` to obtain `One change.`. Mock that string shape using the same selector in a deterministic test. A Codex turn has a [different response contract](OP_CODEX_EXEC.md).
