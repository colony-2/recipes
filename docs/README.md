# c2j Authoring Reference

This directory is a Hugo Markdown site for c2j recipe authoring. It uses the
Relearn documentation theme through Hugo Modules.

From the repository root, use the c2j version in [`.c2j-version`](../.c2j-version)
and a Hugo installation with Go module support.

```sh
c2j test run --directory docs/examples/tests
hugo --source docs --destination public
```

When changing theme dependencies, run Hugo from this directory once to refresh
module metadata:

```bash
cd docs
hugo mod tidy
```

Local layout overrides under `docs/layouts` keep Relearn clear of Hugo 0.159
deprecation warnings. Remove them after an upstream Relearn release carries the
same `hugo.Sites`, `Language.Locale`, and `Language.Direction` changes.

The source site is under `docs/content`. Runnable recipe examples and test suites are under `docs/examples`. The [recipe guides](../guides/README.md) cover build behavior and local conventions.
