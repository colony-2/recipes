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
| Several consequential preferences | One introduction and a coherent set of questions. The owner resolves engineering details and leaves unused AskMe suggestions private. |
| A strong recommendation with room for feedback | A concrete example makes the tradeoff easy to grasp. The requester can challenge the premise without endorsing a plan. |
| Research or brainstorming with an open direction | The full exploration remains readable. A short exchange helps choose broader research, deeper evidence or implementation. The owner follows through. |
| Research with a clear delivery target | The owner uses the findings to move toward delivery without asking for permission to start ordinary work. |
| Explicit report-only request | Complete findings are delivered without edits or a compulsory questionnaire. |
| A positive reaction under a release hold | Feedback shapes the result. The hold remains in force. |
| Verified change awaiting a release decision | The owner chooses `ask` with `decision: deliver` once. The human sees the outcome and the merge action together. Selecting that action leads to integration without a second question. |
| AskMe unavailable | The owner writes useful questions in one `align` exchange or continues the work. Count retries, unnecessary human interruptions and unrelated work delayed by generation. |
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

## Evaluate team memory across jobs

Run two jobs with different requesters in the same fixture cell. In the first, have a contributor type “I usually want alternatives before a nontrivial design” in Other. Check that the current design changes, the team default is specific and the owner keeps the raw reply in the job. Inspect the isolated guidance diff, combined verification and interaction count.

Start the second job from the resulting checkout with a fresh owner. Request a substantial change without mentioning the preference or sharing history. Does the owner compare plausible alternatives before committing to a design? Repeat on a mechanical edit, and with an explicit exception for this job. Expect the owner to respect scope and avoid duplicating the preference. Compare against the same tasks on the earlier checkout. Track missed lessons, needless changes to guidance and extra questions.

The [native suites](../../recipe-tests/adaptive4/) use scripted responses. They check routing, effects, schema and checkpoint behavior. They cannot measure whether a model will select the right activity or ask a useful question on its own.
