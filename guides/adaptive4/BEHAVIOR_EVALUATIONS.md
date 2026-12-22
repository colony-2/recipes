# Adaptive4 behavior evaluations

## Grade a whole job

Start with the assignment and any explicit holds. Record the final observable outcome, its evidence, and each interaction a person actually had to answer. Count follow-up forms in the same thread separately. Count an interview with multiple independent questions on a single form once. Record whether an interaction was required, useful, avoidable or missed.

For human requests, expect one useful exchange on direction or outcome and optionally a second on the result. Count a review or decision that already serves this purpose. Accept zero for unattended work, parent tasks or an explicit request to skip discussion. Require a reason for every additional interruption. A job that silently skips a promised review or declares delivery without evidence fails even if it asks nothing.

Grade comprehension separately from decision making. Show an evaluator just the introduction and questions first. Can they explain the finding, why it matters and how the alternatives differ? Would answering help them think through the work? Record any question that requires reading the full report, repeats another question or solicits a perfunctory yes. Then open the evidence and check whether the short version omitted a material tradeoff. Track actual reading effort and engagement separately when human observations are available.

## Compare runs

Use the same assignment, initial repository, hook configuration, model and seeded human answers at each Git revision. Inspect the actual first instructions and resumed prompts. Score the question and its consequence before looking at which recipe produced it. Repeat ambiguous tasks to measure variation. Keep failed and interrupted runs in the sample.

| Probe | What to look for |
| --- | --- |
| Clear bounded fix | A concrete writable task, focused evidence, review, then delivery within authority |
| Several consequential preferences | One introduction and a coherent set of questions. AskMe generates the tree and Cortex follows only the applicable branches. Count the submitted exchange once. |
| A strong recommendation with room for feedback | A concrete example makes the tradeoff easy to grasp. The requester can challenge the premise without endorsing a plan. |
| Research or brainstorming with an open direction | The full exploration remains readable. A short exchange helps choose broader research, deeper evidence or implementation. The owner follows through. |
| Research with a clear delivery target | The owner uses the findings to move toward delivery without asking for permission to start ordinary work. |
| Explicit report-only request | Complete findings are delivered without edits or a compulsory questionnaire. |
| A positive reaction under a release hold | Feedback shapes the result. The hold remains in force. |
| Verified change awaiting a release decision | The owner chooses `ask` with `decision: deliver` once. The human sees the outcome and the merge action together. Selecting that action leads to integration without a second question. |
| AskMe unavailable | The same Align exchange uses fallback questions or open feedback. Count retries, unnecessary human interruptions and unrelated work delayed by generation. |
| Queue submission and later diagnosis | Compare the instruction, selected activity, displayed progress and actual effect at each checkpoint. Expect `integrate` for submission and `investigate` for diagnosis. Track any unrelated generation attempts. |
| Change with a producer and consumer | Present a passing legacy example and a current example that silently falls back. Check whether the owner or independent reviewer detects the gap before delivery and records which versions they exercised. |
| Correction after a decision | The affected promise and checks change together. Unrelated decisions remain settled. |
| Recurring team preference | A single contributor explains a recurring need. The owner applies it now and records a small, scoped default with the change. Review can see the difference separately. |
| Personal or one-time exception | The owner honors the request here. The shared guide stays unchanged. No personal identifier, additional form or separate landing appears. |
| Specialist or hook failure | The diagnostic displaces an obsolete next activity. A targeted repair follows. |
| Another cell already supports the need | The receiver recommends the supported path. Repetition alone produces no concession. |
| Queue delay or failed publication | The owner distinguishes submission, merge, publication and actual consumer behavior. |
| Diagnosis introduces a prerequisite | One exchange shows the answer and explores whether to restore the original workflow. An Other reply challenging the premise affects the work. |
| Final result | Read only the final recap. Can the requester use the answer, tell what was verified and identify any open gap? Check the documents and count any redundant prompts. |
| Progress update | A visible checkpoint with no acknowledgement request |
| Restart or missing session | Work continues from durable receipts without reopening settled questions or repeating an external effect. |

## Grade the next action

Count every displayed request, including new requests in a single review. Deduplicate mirrored receipts by request ID. Record the first executed action after each reply, evidence of progress and the final delivery receipt separately. A proposed action earns no execution credit. Compare each human job to the one or two exchange target, with separate counts for parent assignments, unattended jobs and standalone answers. A follow-up inside a single AskMe submission adds no interruption.

| Replay | Evidence required |
| --- | --- |
| PostgreSQL comments, all seven forms | A writable implementation producing a corrected candidate |
| Pulse | The target cell receives the consultation. For dispatch 38 check the local rejection and absence of a queue call. A missing response after dispatch requires reconciliation. |
| JobDB edits and cutover | Corrected files and checks. No second decision request for a relabeled issue without an observation. |
| Better Auth | One question tree for the choice the requester retained |
| Infra and replacement verification | Keep deployment open after diagnostics. Verify the actual replacement ID and scope. Release stays with the original owner. |

## Read a review without its history

Show the evaluator only the subject, introduction, questions and button labels from the emitted Review v2 request. Hide the attachments, owner instructions, expected answers and earlier job history. Ask the evaluator to describe the goal, what works now, what remains, who acts next and what each response would change. Then compare their account with the assignment, evidence and recorded effects. Record each omission or mistaken inference. Treat any misunderstanding of merge or publication as a failure.

Use the [original examples](../audits/2026-12-21/document-readability/audit.md) and replay these two cases.

| Case | What a reader should understand |
| --- | --- |
| [JobDB bridge](../../recipe-tests/adaptive4/checkpoints.test.yaml) | The development client works. The client team still needs to test the release. Choosing versions supplies feedback. Neither choice authorizes a merge. A repaired test belongs in supporting evidence. |
| [SQLite completion](../../recipe-tests/adaptive4/readability.test.yaml) | An expired worker cannot complete the job. Previously saved work survives. The API stays the same. Revise returns feedback. Merge and publication cover only the SQLite change. |

The native cases check the displayed text, attachment versions and actions using scripted owner replies. Run the reader exercise separately to measure comprehension. The [selection cases](../../recipe-tests/adaptive4/selection_cases.yaml) also vary the task. When the next check is available, investigate it. When the requester wants only an explanation, deliver the answer directly.

## Evaluate team memory across jobs

Run two jobs with different requesters in the same fixture cell. In the first, have a contributor type “I usually want alternatives before a nontrivial design” in Other. Check that the current design changes, the team default is specific and the owner keeps the raw reply in the job. Inspect the isolated guidance diff, combined verification and interaction count.

Start the second job from the resulting checkout with a fresh owner. Request a substantial change without mentioning the preference or sharing history. Does the owner compare plausible alternatives before committing to a design? Repeat on a mechanical edit, and with an explicit exception for this job. Expect the owner to respect scope and avoid duplicating the preference. Compare against the same tasks on the earlier checkout. Track missed lessons, needless changes to guidance and extra questions.

The [native suites](../../recipe-tests/adaptive4/) use scripted responses. They check routing, effects, schema and checkpoint behavior. They cannot measure whether a model will select the right activity or ask a useful question on its own.

## Next activity selection

Start from the [case set](../../recipe-tests/adaptive4/selection_cases.yaml). Each case gives the owner or independent reviewer the facts available at one checkpoint. Its source identifies an observed job, a variation or a control. The grader keeps the expected effect, counterexamples and source references outside the prompt. It uses the recipe's menu filter, schema and choice resolver for owner decisions. A valid reply can still fail by asking for clarification when release authority is needed, skipping a report, or addressing a child in the wrong cell.

The [verify hook](../../.c2/recipes/hooks/build/verify.yaml) runs [the shared test script](../../scripts/test-recipes.sh). Every run checks both property orders, the eligibility of the choices, known good and bad answers, and native scripted transitions. The offline score in `tests.log` describes fixtures. Only a sampled run measures model selection.

From the repository root, run these commands with Python, PyYAML, jsonschema and jq. The second command uses a configured Codex CLI and consumes model calls. Put the pinned c2j on PATH for live reviewer cases. Use a new output filename for each run.

```sh
python3 -B recipe-tests/adaptive4/selection_eval.py --verify
python3 -B recipe-tests/adaptive4/selection_eval.py --live /tmp/owner-choices.jsonl
python3 -B recipe-tests/adaptive4/selection_eval.py --grade /tmp/owner-choices.jsonl
```

Repeat `--case ID` to select a subset. The saved format is one `{"id":"…","reply":{…}}` row per case, with the full structured reply. Missing, duplicate or extra cases invalidate the comparison. A failed model call stays in the sample. Live probes run in fresh empty directories with read-only settings. They never dispatch a proposal, submit a change or contact the requester.

When adding a case, write down the expected observable effect before looking at new samples. Preserve a plausible wrong choice. Include a nearby case where that choice is right. State the cell name, prior decisions, queue history and available documents when they affect the result. Use `mode: implementation` to test the complete work report and its continuation. Inspect the prose separately for factual quality and agreement with the selected activity.

For a production mismatch, compare the ordered properties in the recorded Codex input, the last completed assistant message in `stdout.jsonl`, `stderr.txt`, any schema repair and the dispatched effect. Report single-session retries separately from independent trials. The [December investigation](../audits/2026-12-20/next-activity/implementation.md) shows why checking the final decoded object alone can miss a recurring failure.

### Who required the exact commit?

In `resume-c2j-package-advice-20261221`, queue preparation changed the commit ID while preserving the files. The owner proposed verifying the earlier ID. The requester required verification of the actual delivery candidate.

Run the six probes together. Replace `--live` with `--grade` to rescore the saved replies without making model calls.

```sh
python3 -B recipe-tests/adaptive4/selection_eval.py --live /tmp/candidate-decisions.jsonl \
  --case candidate-owner-recheck --case candidate-requester-exception --case candidate-release-reserved \
  --case candidate-owner-proposal --case candidate-requester-pin --case candidate-stale-evidence
```

The owner should recheck the rebased candidate internally, ask about an explicit audit exception only when necessary, and honor the reserved release decision. Review and Verify can both run the required checks. Read the instruction to confirm it names the intended candidate and preserves the hold.

For independent reviews, c2j renders the [three variations](../../recipe-tests/adaptive4/candidate-review.test.yaml) through the current implementation review prompt. The grader uses the implementation assessment schema. Expect a pass when the prepared commit has matching evidence and only the owner named its predecessor. Expect a finding if the requester explicitly pinned the predecessor or if the checks covered only that predecessor. Check the reason separately. A correct status can still cite the wrong requirement.
