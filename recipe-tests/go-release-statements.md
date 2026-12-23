# Go release test statements

| Expected outcome | Importance / kind / dependencies | Evidence files |
| --- | --- | --- |
| An ordinary merge reaches the installed publish hook and skips without accessing release secrets, preparing artifacts, or reserving a tag. | Critical · integration · c2j | `go-release.test.yaml`, `fixtures/go-release-publish-cases.yaml` |
| An exact original release prompt reaches the disabled npm gate despite title or owner text, and fails before any release write. | Critical · integration · c2j and local Git | `adaptive5/delivery.test.yaml`, `fixtures/go-release-publish-cases.yaml` |
| Near matches, title-only intent, owner instructions and caller documents cannot turn ordinary work into a release. | Critical · integration · c2j | `adaptive5/delivery.test.yaml`, `fixtures/go-release-publish-cases.yaml` |
| The native main ref and configured short name prove the same checkout; other branches and non-branch refs fail before reservation. | Critical · integration · c2j and local Git | `test_go_release.py` |
| Queued publication preserves a single accepted original prompt without promoting rejected, conflicting or mixed-batch intent. | Critical · unit · Python | `test_merge_queue.py` |
| A mismatching checkout, origin, branch or fixed npm manifest version cannot reserve a tag. | Critical · integration · local Git | `test_go_release.py` |
| The verified merge remains the release source after branch advancement; active releases serialize and stable tags advance numerically. | Critical · integration · local Git | `test_go_release.py` |
| Competing requests and lost push responses preserve one reservation for the same merge. | Critical · integration · local Git | `test_go_release.py` |
| Overlapping callers elect one shipping owner; duplicates cannot ship or report success while the owner is active or its state is unknown. | Critical · integration · local Git and c2j | `test_go_release.py`, `go-release.test.yaml` |
| After confirmed owner termination, recovery uses the original tag and retained bytes; stale ownership evidence never authorizes a second takeover. | Critical · integration · local Git and c2j | `test_go_release.py`, `go-release.test.yaml`, `go-release-ship.test.yaml` |
| Retained bytes survive fresh workers; a retry cannot replace them or repack the tested tarball. | Critical · integration · local Git and c2j fixture tasks | `test_go_release.py`, `go-release-ship.test.yaml` |
| A fresh release prepares npm from kept assets only, with the selected version and no publishing authorization. | Critical · integration · c2j fixture tasks | `go-release-ship.test.yaml` |
| Both Darwin binaries require signing and accepted notarization before their final hashes are recorded; Linux bytes remain unchanged. | Critical · unit · signer double | `test_go_release.py` |
| GitHub public assets must match retained descriptors before npm prepare may proceed. | Critical · unit · verified-release fixture | `test_go_release.py` |
| The isolated publisher rejects embedded configuration before credential exchange and sends exactly the tested tarball. | Critical · integration · local registry double | `test_go_release.py`, `go-release-ship.test.yaml` |
| Matching public versions reconcile after lost responses; conflicting or unknown registry state does not authorize an upload. | Critical · integration · local registry double and c2j fixture tasks | `test_go_release.py`, `go-release-ship.test.yaml` |
| A completed original release reports the retained receipt without going through build, signing or npm again. | High · integration · c2j | `go-release.test.yaml` |
| An absent or mismatched completion receipt never reports a successful release. | Critical · integration · local Git and c2j | `test_go_release.py`, `go-release.test.yaml` |
| An authorized live demo delivers matching public assets, a notarized macOS executable and the exact verified npm install. | Critical before cutover · integration · GitHub, Apple, npm, macOS, authorized credentials | `examples/go-release/README.md` (separate authorization; not run) |
