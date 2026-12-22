# Go release demo

`demo.yaml` exercises the actual shared include and returns the build-hook result.
It is a **nonpublishing** entrypoint: `release_requested` is hard-coded false.
Use it to check that an ordinary merge has no release effects. The native suites
cover the explicit-request gate and a disposable, isolated publisher contract
with local fixture bytes. None of these runs is a GitHub or npm release.

For a later live qualification, authorize the exact merged SHA, dedicated
GitHub mirror, already-existing disposable npm package, C2-selected tag policy
and Apple signing identity. The GitHub operator must confirm Actions and all
other publisher triggers are disabled **before** receiving source. Mirror the
approved commit and tree unchanged; install the [thin release hook](../build-hooks/go-release-publish.yaml)
in the separate demo project, pinning the reviewed Recipes revision. Review the
[configuration and retry policy](../../recipes/go-release/README.md). Run only
after the C2-native publisher has been accepted and delivered. Confirm four
assets and checksums anonymously, verify and execute the signed artifact on a
native macOS worker, and install the exact public npm version in a clean home.
Do not wait for or edit production consumers as part of the demo.
