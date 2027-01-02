---
name: recipe-job-debugging
description: Trace an individual C2 recipe job through owner decisions, reviews, child handoffs and delivery. Use when work stalls, the displayed decision seems wrong or a completed job may have missed its goal.
---

# Debug a recipe job

Start with the question the person needs answered. Use [c2j inspection and recovery](https://raw.githubusercontent.com/colony-2/c2j/refs/heads/main/skills/runtime/c2j-operations/references/inspection-and-recovery.md) to locate the actual job, pinned recipe, contributing tasks and receipts. A parent, its children and the queue receiver may run different revisions. Follow the recorded transition across any workflow switch.

Compare the original assignment and latest human correction to the first unexpected step. Inspect only the relevant boundaries.

- **Wrong action or repeated question.** Compare the exact submitted direction, text and actor to the prompt and files that reached the owner. Then compare the owner's structured outcome and summary to the next state, displayed question, speaker, revision and available actions. A clarification may leave the same plan or candidate open. Distinguish an old message in history from the current decision.
- **Missing document.** Follow the producer file through its outbox, the selected document map, link check and review or result. Check the attachment ID and the path relative to the linking file. A file in a checkout or a private artifact may never have been selected.
- **Dependency appears stuck.** Trace the request ID, target response, agreement or objection, human launch choice, actual dispatched job ID and wait. A target session in the parent is still negotiation. Inspect the delivered job and consumer checkout before concluding that the dependency is usable. Compare the currently blocked goal with the work the child actually accepted.
- **Repeated repairs.** Compare changed files, failing checks and the progress assessment across successive attempts. Identify whether a new failure was discovered or the same obstacle recurred. For missing tools or Docker, consult [worker execution](https://raw.githubusercontent.com/colony-2/c2j/refs/heads/main/skills/runtime/c2j-operations/references/worker-execution.md).
- **Uncertain completion.** Follow the candidate, queue receiver, landed hash and any publication receipt. An unchanged tree can have a valid completion without a merge. A successful child can still leave the parent's goal unmet. Check for an existing external effect before recommending a retry.

Report the current state, decisive evidence, remaining gap and smallest useful next action. Identify who can take it. Distinguish observed facts from missing evidence. A request for diagnosis alone leaves jobs and human decisions untouched.
