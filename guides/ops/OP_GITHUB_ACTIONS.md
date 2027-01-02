# GitHub Actions in build hooks

When the repository already has a useful workflow, start with the [Verify hook example](../../examples/build-hooks/verify-gha.yaml). Use `nix:github:colony-2/c2ops/published#gha` for a single workflow, or `#gha-many` for several independent workflows. Select whole workflows, each with its own inputs. Use the repository's supported dispatch inputs.

Check that the run actually tests the candidate. A remote run on the default branch alone cannot verify a private candidate. Workflow worktrees are disposable. Return the status, a useful summary and selected logs through the [hook contract](../BUILD_HOOKS_USER_GUIDE.md#hook-contract). When collecting several results keep each workflow's name in the attachment path.

Resolve credentials at the hook boundary. See the published [gha](https://github.com/colony-2/c2ops/blob/published/gha/op.yaml) and [gha-many](https://github.com/colony-2/c2ops/blob/published/gha-many/op.yaml) manifests for backend selection and inputs.
