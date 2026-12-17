# Verification of the queue and review changes

## Initial repair at `8014649` and review guidance at `86430dc`

| Focused suite | Result | Boundary exercised |
|---|---:|---|
| `integration-routing` | 19 passed | Explicit Submit with empty or unrelated history, saved proof, lost response, known receiver, actual landing, explicit and ordinary recovery |
| `candidate-flow` | 6 passed | Real Verify identity, reuse, fresh checks and mismatch on base |
| `merge-queue-caller` | 26 passed | Existing grouped receiver, rejection, duplicate detection and publication behavior |
| `confirmed-integration` | 11 passed | Retained merge state and failure handling |
| `change-count-scope` | 6 passed | Review guidance delivered to the intended assessment phases |

In the first-submit fixture the prepared and landed hash were both `61ce4624fcbcb803f290fefa77c9c64a7636a286`. The native grouped receiver returned that hash and the publication fixture checked the worktree and file content. The case observed one grouped start and one publication. The lost-response cases separately simulated an unacknowledged start and observed one start across two submissions. [Executable cases](../../../recipe-tests/adaptive3/integration-routing.test.yaml)

Runs used the repository’s pinned c2j `4633d0e1395ceb8a9b865057964adce5498a77c2` and disposable repositories. This host lacks the required mounted Nix store. The focused runs used installed executables for package declarations, and the prompt suite used local metadata for its already-mocked agent. The positive routing cases ran the real receipt producer, grouped receiver and Git merge. The unchanged assertions for the five suites and the new assertions ran in this environment. The complete Nix-backed repository Verify hook remains unverified here.

The 74 Python tests passed across Adaptive3, merge-queue and review contracts. The timeout policy checked 161 files, the repository build check passed and the changed native suite declarations validated with their original dependency declarations.

## Follow-up removing the extra Submit proof

All 12 routing cases, 5 candidate-flow cases and 26 existing queue-caller cases passed under the same pinned c2j and host-tool setup. The regression supplied an accepted change with a saved placeholder base and no check logs. Its single queue start omitted that unusable cache entry. The receiver ran the configured check, landed the expected hash and published once. The existing queue-caller test also confirmed reuse of a matching result. All 46 Adaptive3 and 23 merge-queue Python tests passed. [Routing regression](../../../recipe-tests/adaptive3/integration-routing.test.yaml)

## Queue verification by submitted hash, commit `381282e`

The submitting build ran Verify once. Its authorized Submit reached a grouped receiver pinned to the same disposable revision. The receiver landed the exact submitted hash without invoking Verify, including with an unusable legacy receipt. A changed hash ran the configured hook, and a failing changed-hash check prevented landing. The focused native runs passed all 70 cases across integration routing (12), fast-forward (13), queue caller (26), selection and repair (11), publisher merge (7) and the multi-caller publication scenario (1). The Adaptive3 and queue Python suites passed all 62 tests. The repository build and timeout checks passed. These runs used the pinned c2j and host-tool setup described above. [Routing cases](../../../recipe-tests/adaptive3/integration-routing.test.yaml) · [Receiver cases](../../../recipe-tests/adaptive3/merge-queue-fast-forward.test.yaml)
