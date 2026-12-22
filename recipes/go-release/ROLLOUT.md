# Go release rollout

Decision: requester receipt `21a17e47-acbd-476e-be84-fdb4459497ef`, November 30,
2026. Keep GitHub tags and Releases, and finish Recipes work before waiting on
external delivery. The publisher runs in C2. Do not dispatch GitHub Actions,
GitLab CI, CircleCI or any other hosted publisher. The earlier hosted relay and
trust-registration plan is superseded. No live demo, consumer edits or cutover
are authorized by this work.

## What must land first

1. **Recipes** reviews the [shared flow and contract](README.md) and completes
   focused and repository verification. The candidate is deliberately disabled
   for release writes until qualified npm readiness exists.
2. **c2ops**, working with **C2 infrastructure and the npm package administrator**,
   identifies supported unattended authentication for the approved public
   package from a C2 worker. Return an immutable C2 operation selector, accepted
   configuration and permissions, merge and package publication receipts,
   installation from trusted cache on the target worker, and isolation/retry
   evidence. The token-isolation child `HtCQ4fjGRHYycf2jUod9HtGtxcY` is tracked
   separately. Its existing agreement does not establish supported unattended
   authentication, nor does a fixture's token prove npm authority.
3. **Recipes** binds the qualified readiness and publish operations at the printed
   contract, retries the native handoff tests with the landed pin, and checks
   public read-back and no-write failure. Readiness must be non-mutating and
   validate publisher/package authorization and availability before reservation.
   The publish operation takes only the validated successful prepare result and
   exact stored tarball, with no checkout or lifecycle scripts. It must validate
   the tarball manifest and bytes independently before credential exchange;
   reconcile matching observations, and refuse conflicts and unknown state.
4. **Demo project and destination administrators** confirm a public disposable
   repository with Actions and all other publisher triggers disabled **before**
   receiving source, plus a previously existing disposable npm package. Obtain
   separate approval for the exact SHA, destinations, tag policy, and Apple
   identity. Confirm all public assets, Apple acceptance plus native macOS
   verification/execution, and a clean exact-version public npm install. Neither
   direct-token fallback nor manual staging/bootstrap is part of this path.

## Adoption is owned by each consumer

| Consumer | Preserve / qualify before enabling |
| --- | --- |
| c2j | Match `internal/buildinfo` version/commit/date symbols, `npm/c2j`, archive names and private Go dependency read policy. Preserve existing Linux and macOS verification; fence the `main` release workflow. |
| Cortex | Qualify UI generation in the same SHA-bound build or an auditable committed input, plus the required SDK and UI embedding smoke. Preserve both web and native coverage. |
| JobDB | Qualify a committed downloader wrapper and its SDK/symbols. Fence **both** the `main` and tag-triggered reusable publisher path; settle Homebrew/cask separately. |
| Gitvend | Keep GHCR separate. Qualify module/linker, wrapper, Compose and macOS checks; fence the legacy tag/npm writers without dropping those outcomes. |

Owners compare current tag history and release notes presentation against the
existing workflow, grant only scoped secrets, create/protect the state branch,
and record the one writer for tags, release assets, and npm versions. After a
failure, retry publication from the original C2 merge receipt: do not remerge,
delete the checkpoint, cut a new tag, or restore the previous writer while that
reservation is active. A new npm name requires its own unattended bootstrap
decision and proof; success for an existing name does not qualify it.
