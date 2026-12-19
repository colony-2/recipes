# Adaptive4 regression evidence

Tested the Recipes changes based on `2aeff8d` with c2j `source-4633d0e1395ceb8a9b865057964adce5498a77c2`. See the [test statements](../../../../recipe-tests/adaptive4/statements.md) and [reproduction instructions](../../../adaptive4/ASKME.md#reproduce-the-checks).

| Check | Result |
| --- | --- |
| `c2j test run --directory recipe-tests/adaptive4` | All 26 cases in seven suites passed. A reply-only attempt was corrected before presentation. The reserved release required one human exchange. In a separate negative case, a revision labeled “yes” could not merge until an explicit release decision arrived. |
| `python3 -B -m unittest discover -s recipe-tests/adaptive4` | 26 passed. Independently validated 86 scripted owner responses against their runtime schemas in the native reports. |
| Original job replay | Ten sampled decisions were valid under the original schema. The revision rejects the four `interview` selections and both legacy `ask.presentation` requests. The two integration requests, consumer check and investigation still validate. |
| Cortex parser and matcher at `cb78fc93860a2bd70acaeb7648da332465c3bdcb` | The original forms fell back to standard review. New generated and owner-written questions with reports selected the board. Enabling reply uploads on a copy reproduced the fallback. Open feedback retained uploads. |
| Pinned AskMe generator with local HTTPS fixture | The adapter successfully made seven requests covering preparation, exploration and audit. The owner received the selected answers. A separate case with no tenant key reached direct alignment before any provider call. A simulated provider failure kept the response private. |
| Repository checks | `c2j test validate --directory . --json` validated 232 selected suites with zero failures. `bash build.sh`, the recipe timeout policy and `git diff --check` passed. |

The owner and human replies were scripted. The HTTPS fixture used synthetic data and the provider's test transcript. These checks do not measure live model choices, production gateway availability or rendering in a deployed browser.
