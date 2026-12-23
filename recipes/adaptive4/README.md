# Adaptive5 dependencies at Adaptive4 paths

New builds use [Adaptive5](../adaptive5/README.md). Some files retain their
addresses because callers load them by path.

- A pinned Adaptive4 job checks and transfers its assignment through
  [continue.yaml](continue.yaml). The receiver starts a fresh Adaptive5 owner.
- [Upgrade review](processes/upgrade-review.yaml) resolves a revision for the
  requester's choice. Adaptive5 also uses it for subsequent upgrades.
- [The queue](../adaptive5/queue.yaml) submits work to [merge-batch.yaml](merge-batch.yaml).
  That receiver runs [merge-check.yaml](merge-check.yaml) for probes, verifies
  the assembled work and publishes once. Conflict repairs use the Adaptive5
  work turn.
- [result-v1.yaml](result-v1.yaml) remains a standalone
  [result formatter](../../guides/RESULT_V1.md) for other recipes.

For an older job, read the owner loop and its guidance at that job's pinned
Git revision. The current tree has no Adaptive4 build entry point.
