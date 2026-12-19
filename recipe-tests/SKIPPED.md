# Excluded tests

Live suites require explicit `--include-live`. Suites that call a hosted model need
configured credentials. The [Adaptive4 AskMe test](../guides/adaptive4/ASKME.md#reproduce-the-checks)
uses a local HTTPS fixture and a synthetic key.
There are no retained disabled legacy build cases; those workflows and their
fixtures were removed. See [the cleanup assessment](../guides/ASSESSMENT_LEGACY_WORKFLOW_REMOVAL.md)
for deterministic results. Eighteen full-creation cases currently fail at the
known fixture identity boundary; they are enabled, not skipped. The user requested
a documented c2j requirement for that support.
