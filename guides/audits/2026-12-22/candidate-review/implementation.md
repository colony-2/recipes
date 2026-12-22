# Who chose the commit?

In `resume-c2j-package-advice-20261221` the owner requested verification of
`659090e7`. Queue preparation at task 438 produced `66be2238` with the same
tree and parent. Task 463 verified that second commit. The independent
reviewer treated the owner's earlier choice as binding, and the owner asked
the requester to resolve it. The actual assignment required verification
of the delivery candidate and reserved the release decision.

The [six evaluations](../../../adaptive4/BEHAVIOR_EVALUATIONS.md#who-required-the-exact-commit)
separate the owner decision from the reviewer's judgment. The controls change
who imposed the pin, which commit passed, or whether release is now ready.
A new unit test checks that a passing assessment of a different candidate
clears the disputed finding without transferring old release authority.

The incident ran on `b090475`. We reproduced the reviewer's mistake on
`f7b10b9` and changed the [review prompt](../../../../recipes/adaptive4/processes/prompts/validate.yaml).
It separates the assignment and decisions from the owner's suggested check.
Reviewers trace requirements to their source and compare the prepared commit
with its own receipt. Advice reviews retain their separate feedback source.
The [owner](../../../../recipes/adaptive4/owner/instructions.yaml) now challenges
unsupported requirements and rechecks its own assumptions internally. Queue
preparation, verification identity and release controls are unchanged.
[Test results](test-results.md) cover both versions.
