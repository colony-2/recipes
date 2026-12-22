# Why Recipes verification failed

Job `EILJPE61hsOlbPa05rvIt5nmycA` was repairing the verification baseline for
`resume-go-release-20261221`. Its Verify task 179 ran candidate `de08616` on
`b090475`. All 49 cases in the seven original suites passed, then 11 cases
in five other Adaptive3 suites failed. The job stopped for a scope decision.

Replaying the same suites on `e4054e8` identified three distinct issues.

- **A real session reset.** The loop discarded a valid owner checkpoint after
  two rejected choices. Rejections now count toward progress review independently
  of session selection. The third rejection still triggers review.
- **Stale scenarios and assertions.** A typed reply can lead to a withdrawal
  review. Only a human Withdraw submission for the current job can close it.
  Recovery and failed configuration now exercise that path. Redirect goes through
  the production action check. The build cases follow owner checkpoints through
  editing and reporting separately from independent reviews.
- **Test infrastructure.** Permission probes sent multiline diagnostics through
  a JSON result that failed to parse. They now retain diagnostics as artifacts
  and assert the actual permission and Git effects. Scripted AskMe calls use
  the provider's pinned schema locally so verification needs no provider
  checkout or live generation. The c2j source pin supports those bindings.

The broader run caught one more regression from `e4054e8`. The dependency
feedback test packaged Adaptive3 under its fixture directory while its child
selector still requested a missing root file. The selector now loads the
packaged workflow, keeping the queue and approval checks intact.

The repair carries forward the job's test work while keeping the current
interview dependencies and independent review checks. It leaves the Verify
hook, deployment behavior, and Go release unchanged.

See [the reproduction and checks](test-results.md).
