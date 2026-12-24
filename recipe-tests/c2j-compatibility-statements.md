# Agent compatibility checks

Check provider behavior separately from scripted model decisions. See
[the Codex operation](../guides/ops/OP_CODEX_EXEC.md) for configuration.

| Priority | Kind / dependencies | Files | Expected outcome |
| --- | --- | --- | --- |
| Critical | Integration / c2j, c2ops, Nix | `recipes/create/helpers/agent-turn.yaml` | Fresh and resumed agents can use the authorized Codex credential without exposing its value in results. |
| Critical | Integration / c2j, c2ops, Nix | `recipes/create/helpers/agent-turn.yaml` | Missing optional Codex credentials preserve provider fallback; other secret access remains denied. |
| High | Integration / c2j, c2ops, Nix | `recipe-tests/fixtures/result-repair.yaml` | Repair fixtures create authorized model sessions before checking repair behavior. |
| Critical | Integration / c2j, Nix | `recipes/create/helpers/agent-turn.yaml`, `recipe-tests/agent-failure.test.yaml` | A failed agent call retains its original diagnostic when the request starts or resumes a session. |
