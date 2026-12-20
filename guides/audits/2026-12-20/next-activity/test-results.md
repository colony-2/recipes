# Evaluating next activity selection

The [implementation report](implementation.md) identifies the historical jobs. Each trial here used a short reconstruction of the decision, including the state of the human exchange and delivery authority. No proposed activity was dispatched against a live job.

## Which experiment reproduced the failure?

Eight blind subagents handled 18 scenarios each. Two read the original contract, two saw renamed and described fields, two committed to a category before receiving a restricted menu, and two saw the candidate contract. All 144 proposed choices had the intended effect and passed the corresponding schema. These trials used a written schema and a batch of situations. They could not discriminate between the designs.

Separate trials used the Codex CLI's native `--output-schema` in an empty workspace for **one** decision at a time. This reproduced the gap between an accurate instruction and the selected action.

| Situation | Original | Category then original variant | Rename discriminator only | Revised choice |
| --- | --- | --- | --- | --- |
| Explain after Other | align | withdraw | align | finish |
| Explain after rejected withdrawal | align | align | align | finish |
| Explain a completed investigation | revisit | withdraw | finish | finish |
| First exchange about a new prerequisite | align | align | align | align |
| Proceed with the saved patch | implement | implement | implement | implement |
| Obtain delivery authority | revisit | revisit | ask.deliver | ask.deliver |
| Submit the authorized change | implement | recover_publication | integrate.submit | integrate.submit |
| Diagnose failed release | implement | implement | investigate | investigate |
| **Intended effect** | **2/8** | **2/8** | **6/8** | **8/8** |

- Original used the schema recorded at task 28 of the latest job. In the two-pass condition, a first call selected communicate, complete, work, deliver, coordinate or maintain. A second call saw only the original variants for that category. Seven of eight category choices were right. Both choices of complete led to withdrawal.
- The single-field experiment changed `action.name` to `action.activity` and updated the required key. Lexical sorting now put the discriminator first for all variants. Its improvement alone supports testing ordering. It cannot isolate the field name's meaning from its position.
- Revised also placed the instruction before selection, described the effects, omitted inapplicable operations and clarified the owner guidance. This was an early version of the candidate. The final checks below include the later feedback and recovery refinements.
- The comparison used the same facts within each row. Three preliminary prompts that referred to another batch case were made self-contained and rerun for all conditions. An early smoke pair was excluded. Repeated failures in the historical job were condensed into decision types.
- Each cell is a single observation. These runs used the local Codex CLI 0.166.0 and its configured model, `gpt-6.3-astra`. The audited job used `gpt-6.2-sol` through its configured provider. The matching published c2ops package defaults to CLI 0.161.0. A runtime override was not independently ruled out. Neither the production provider nor the original long session was replayed.

## Regression coverage

[The evaluator](../../../../recipe-tests/adaptive4/selection_eval.py) checks the expected activity and critical parameters independently of JSON validity. [The guide](../../../adaptive4/BEHAVIOR_EVALUATIONS.md#next-activity-selection) describes the live and offline commands. [The test statements](../../../../recipe-tests/adaptive4/statements.md) cover the native transitions.

During development, the first queue probe selected the configured default. The [queue implementation](../../../../recipes/adaptive4/processes/merge-queue-submit.yaml) treats that as submission when there is no previous attempt. The grader now accepts the default for this case and rejects recovery. The child probe initially lacked its cell name. It now supplies `infra`, checks the target and requires a new thread. The two affected probes were rerun after the child and withdrawal contracts changed.

A repeat of the 23-case set produced 22 correct choices. In the work-report case the model deliberately proposed another alignment exchange after the requester had already seen the workaround and asked only for an explanation. The action and text agreed. This exposed an ambiguity about the first exchange. The owner now distinguishes the initial check for understanding from answering a follow-up.

## Final checks

The final local Codex sample passed **23 of 23** probes, including two complete implementation reports with their nested choices. A separate repeat passed all three probes for the first exchange, the follow-up after Other and the work report with a ready answer. These samples measure immediate selection on supplied facts. They do not establish end-to-end success rates, the quality of every answer, or how the deployed provider behaves after many turns.

Verification uses the repository's pinned c2j `4633d0e1395ceb8a9b865057964adce5498a77c2`. The first decision and the continuation schema can be inspected on the recorded Codex calls of `plan-edit-finish-without-repeating-decisions`. The evaluator's work schema matched that native input.

| Check | Result |
| --- | --- |
| `python3 -B recipe-tests/adaptive4/selection_eval.py --verify` | 23/23 offline cases, each with a positive example and one or more counterexamples |
| `python3 -B -m unittest discover -s recipe-tests/adaptive4 -p 'test_*.py'` | 38 checks passed |
| `c2j test validate --directory recipe-tests/adaptive4` | 45 cases validated |
| `c2j test run --file` for each Adaptive4 suite | All 45 native cases in eight suites passed |
| `bash build.sh`, timeout policy check, shell syntax and scoped whitespace checks | Passed |

A native test deliberately feeds a stale withdrawal even though the menu excludes it. The second rejection starts a new session with the original Other reply and no new form. A third rejection exercises both continuing and stopping. A separate case covers three rejected card selections within the activity. The next operation assesses progress before another choice can run. The typed withdrawal case opens an actual feedback form, rejects a fabricated quote and retains the human receipt when the exact words are supplied.
