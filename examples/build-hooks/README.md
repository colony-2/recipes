# Build hook examples

Copy the appropriate example to `.c2/recipes/hooks/build/` in the consuming
repository. Choose one implementation per hook and replace the example
commands with the repository’s own commands.

| Install as | Example |
| --- | --- |
| `verify.yaml` | [Run a local build script](verify.yaml) or [dispatch an existing GitHub Actions workflow](verify-gha.yaml) |
| `publish.yaml` | [Publish the merged commit](publish.yaml) or [use the Go release recipe](go-release-publish.yaml) |

Read the [hook contract and test guide](../../guides/BUILD_HOOKS_USER_GUIDE.md)
and [permissions guide](https://github.com/colony-2/c2j/blob/main/GUIDE-Local-Recipe-Hooks.md).
For GitHub Actions, check [candidate selection and credentials](../../guides/ops/OP_GITHUB_ACTIONS.md).
For Go releases, follow the [publisher requirements](../../recipes/go-release/README.md).
