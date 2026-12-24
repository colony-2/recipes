---
title: "Recipe Files"
weight: 31
---

A recipe file has metadata, optional input schema, optional normalized root inputs, and one root node.

The root node can be:

- `op`
- `sequence`
- `state`
- `child_group`
- `parallel`

Intermediate nodes can also use `include` and `shared` references after resolution.

Minimal sequence recipe:

{{< example "examples/recipes/hello-command.yaml" >}}

Important fields:

- `id`: stable recipe identifier.
- `version`: author-controlled recipe version.
- `desc`: human-readable description.
- `input_schema`: validates submitted inputs and applies `default_value`.
- `inputs`: normalizes submitted values for the root node.
- `outputs`: exports recipe result values.

Use `schema_version: 2` for new input contracts. Use `string`, `number` and
`boolean` for scalar values, `object` and `array` for structured data,
`artifact` and `artifact_map` for files, and `checkpoint` for a session.
The schema version is independent of the recipe release version. Each included
file declares its own schema version.

Use optional-safe access for inputs that may be absent:

```yaml
inputs:
  mode: '${{ first_nonempty(inputs.?mode, "auto") }}'
```

Use raw CEL expressions when the target field should stay a map, list, boolean, number, or artifact key:

```yaml
inputs:
  parsed: '${{ json_parse(inputs.payload_json) }}'
```

Use Go-style string interpolation for ordinary strings:

```yaml
inputs:
  label: "ticket {{ inputs.ticket_id }}"
```
