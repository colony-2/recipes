# Shared Go release

Use `recipes/go-release.yaml` from the consuming repository's **post-merge**
publish hook. Pin a reviewed Recipes commit; see the [thin hook](../../examples/build-hooks/go-release-publish.yaml).
The example reads Adaptive5's runner-provided `c2-original-request.txt` Publish
document and treats the exact original build prompt `Release Go artifacts` as
explicit intent. Titles, owner instructions, and near matches do not count.
Ordinary work, unrecoverable original intent, and batches with more than one
accepted contribution skip before release configuration, secrets or publisher
readiness. An importer must supply intent only from an approved release request
and pass `candidate`, `merged_hash` and `target_branch` from the native merge
unchanged. Do not grant a freestanding caller release write authority merely
because it knows a SHA.

The output contract follows c2j's release workflow at
`ac8a10e2576c3101044ff79c93894bbaa9083ec3`: four CGO-disabled Go binaries (Linux
and Darwin, amd64 and arm64), `<binary>_<version>_<OS>_<arch>.tar.gz`, README,
license and selected docs, and SHA-256 `checksums.txt`. The C2 workflow does not
run GitHub Actions, GitLab CI or any other hosted publisher. GitHub remains the
destination for tags and binary downloads; npm remains the public wrapper registry.

## Configuration

Configure these **non-secret string** values in the consuming tenant's JobDB.
Use dedicated tenant/config namespaces when qualifying different destinations.
Array and map options below are strings containing JSON. Blank defaults marked
required fail preflight on an explicit request; they do not prevent a skip.

| Setting | Default / contract |
| --- | --- |
| `go_release_repository` | Required; canonical case-sensitive `github.com/OWNER/REPO`, matching recorded origin. Only public repositories are supported. |
| `go_release_branch` | `main`; must match the hook's target branch after normalizing one optional `refs/heads/` prefix. Tags and other refs are not accepted. |
| `go_release_state_branch` | `c2-release-state`; dedicated writer-only metadata branch, distinct from the source branch. |
| `go_release_first_tag` | `v0.0.1`; used only when there are no stable tags or reservations. Stable `v` tags advance the largest numeric version's patch. |
| `go_release_binary` | Repository leaf. Must also be the npm package leaf. |
| `go_release_module` | `.`; committed Go module relative to repository root. |
| `go_release_entrypoint` | `./cmd/<binary>`; relative to the module. |
| `go_release_go_version` | `1.26.1`; the pinned tool also maps `1.26` and `1.26.8`. |
| `go_release_linker_symbols` | `{"version":"main.version"}`; Go linker symbols indexed by `version`, optional `commit` and `date`. Values are injected from the reserved version, verified source SHA and commit UTC date. |
| `go_release_documents` | `["README.md","LICENSE","docs"]`; repository-relative path(s), default `docs` omitted if absent. Only root README/license are copied to the wrapper; other paths are binary archive docs. |
| `go_release_npm_wrapper` | `npm/<binary>`; committed c2j-style `bin/cli.js` and `scripts/postinstall.js`. The package must declare `0.0.0-development`. Descriptive fields, keywords, license, authorship and Node engine stay in the project manifest. |
| `go_release_npm_package` | Required; existing public package name, including scope when applicable. |
| `go_release_npm_dist_tag` | `latest`; public registry only, public access only. |
| `go_release_check_args` | `["version"]`; argv for native archive and exact-version npm install smoke. |
| `go_release_check_stdout` | Required; exact stdout including newline and `{version}`, e.g. `c2j version {version}\n` (actual LF in the setting). |

Grant only these secrets to the exact post-merge hook path under the consuming
cell's hook policy. Limit the cross-repository include to the same names. Do not
grant release secrets to candidate verification or general build/installer tasks.

| Secret / capability | Use |
| --- | --- |
| `GO_RELEASE_GITHUB_TOKEN` | Repository-scoped GitHub Contents authorization for state, tags and Releases; no npm authority. |
| `MACOS_SIGN_P12` | Base64 Developer ID Application PKCS#12, no wrapping whitespace. |
| `MACOS_SIGN_PASSWORD` | PKCS#12 password. |
| `APPLE_API_ISSUER` | App Store Connect issuer UUID. |
| `APPLE_API_KEY_ID` | App Store Connect key ID. |
| `APPLE_API_KEY` | PKCS#8 PEM contents, not a path. |
| Consumer read-only Git profile and Go dependency policy | For private modules, establish authorized read-only Git/proxy access on the Go build worker and qualify its `GOPRIVATE`/checksum policy. Do not pass a release token or assume the old `READ_ALL_C2_REPOS` token is available. |
| Required npm publisher | No current secret or selector default. Requires a reviewed/published C2-native provider with supported unattended auth. `NPM_TOKEN`, manual staging and hosted workflows are not fallbacks. |

For c2j set the three `github.com/colony-2/c2j/internal/buildinfo` symbol names,
its existing npm package and `c2j version {version}` with trailing LF. Set up the
dedicated state branch with rules allowing only the release principal and
prohibiting deletion or non-fast-forward changes. Fence old tag/release/npm writers
before enabling the new one. A protected state ref is an integrity boundary,
**not** private storage: it contains public-destined artifact bytes and non-secret
configuration. Confirm the branch does not trigger another publisher and accept
its advance visibility and growth. Checkpoint files must be smaller than 95 MiB;
unsupported sizes fail closed rather than publishing unretained assets.

## Order and recovery

1. Preflight the pinned checkout, destination and committed wrapper. Check for a
   qualified npm publisher, and check signing inputs and tool, before any
   release write. This candidate's publisher adapter deliberately returns
   `ready:false`; it has no runtime override or fallback.
2. Prove the SHA and tree are reachable on GitHub's authorized branch. Reserve
   one patch tag for the SHA with a conditional fast-forward state update. No
   tag is created at reservation. Another merge waits until completion; lost
   pushes are reconciled by rereading the authoritative state. The same update
   records the C2 job and invocation that alone may ship this reservation.
3. Cross-build the pinned tree, sign each Darwin Mach-O with `rcodesign` 0.29.0,
   submit its ZIP envelope to Apple and require accepted notarization. Keep the
   Apple submission IDs in pack provenance. Package and checkpoint final bytes,
   then smoke the native archive with no publishing credentials.
4. `github-release` creates or reconciles only the matching tag and marked
   release, verifies draft bytes and checks anonymous public downloads. Adapt
   that verified output to npm's descriptor contract. Credential-free
   `npm-publish` **prepare** stamps a copy of the wrapper, packs once and
   install-checks the tarball against the verified downloaded binaries.
5. Checkpoint the successful prepare result and exact tarball. Recheck name,
   version, length, SHA-256, SHA-512 SRI and embedded manifest/config before
   handing off. An isolated provider must repeat those checks before acquiring
   write authority, upload those same bytes without executing or repacking, and
   reconcile uncertain responses. No checkout, installer or signer belongs in
   that credential-bearing task.
6. Independently read public npm metadata, download/hash the canonical tarball,
   verify the requested dist-tag, install the exact version with clean config,
   and compare its executable and CLI output. Only then close the reservation.

Retry the original C2 publication at its original merge receipt. If GitHub
already succeeded, download and verify it again; use the checkpoint rather than
rebuilding/re-signing or replacing assets. If npm has the same bytes, verify and
finish without uploading. Unknown state, a conflicting immutable version,
wrong dist-tag, changed release settings or missing checkpoint block recovery.
An overlapping request reports in-progress or uncertain ownership without
shipping. A new job may acquire the same reservation only after C2 confirms
that the exact previous job is archived and completed or ended with a task
failure. The ownership update retains the tag and checkpoints. An unreadable
job, cancellation or timeout without supported stop proof, or a legacy
reservation without an owner does not authorize takeover. There is no lease
expiry or manual override.
Completed retries report the retained prior verification instead of moving an
older version back to `latest`. Never delete/reset the state branch, reassign a
reserved tag, or bump again to recover an incomplete release. Coordinate any
repair with the GitHub and npm owners.

An explicitly authorized demo is a separate change after delivery of the
provider; see the [demo entrypoint](../../examples/go-release/demo.yaml) and
[demo notes](../../examples/go-release/README.md). See
[test statements](../../recipe-tests/go-release-statements.md) before cutover.
