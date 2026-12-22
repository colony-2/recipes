# Verification repair checks

The baseline was a clean checkout of `e4054e8` with its pinned c2j. Across
the 12 suites identified by job `EILJPE61hsOlbPa05rvIt5nmycA`, 18 of 138
cases failed locally. Counts differ from task 179 because it ran a pending
repair on an older base. The local runner could resolve the AskMe selector.

| Failure on main | Local cases | Regression check on the repair |
| --- | ---: | --- |
| Agent instructions and reporting | 3 | Both settings cases and the public merge case passed with the current startup and resume prompts. |
| Continuation permission probes | 6 | All 14 cases passed, including denied credentials and missing cross-repository grants. |
| Withdrawal checks and recovery | 8 | The checker and workflow cases passed with actual review identity. Four new negative cases reject incomplete or unrelated authority. |
| Redirect after repeated rejection | 1 | All 13 dispatch record cases passed, including budget, receipt and pending work checks. |

The original session test passed despite a second startup on turn three.
Checking every checkpoint made it fail on the old loop. Both interaction
cases passed with the loop repair. The three receiver recovery cases also
checked that the owner received the original failure before withdrawal.

The two AskMe manifests matched the upstream file at `4c33130` byte for
byte. The Adaptive3 packet and owner suites passed all 14 cases. The
repository checks also passed 67 Adaptive3 and 46 Adaptive4 Python tests
and all 49 offline activity selection cases with the hook's Go toolchain.

All 142 cases across the 12 focused suites passed after the repair.
The separate `dependency-feedback-cannot-skip-queue` case failed to load
the legacy workflow before the selector fix. It passed with the original
merge, marker, grouping, verification policy and receipt assertions.

These are focused results. The configured repository Verify run records
the full candidate result in its own `tests.log`.
