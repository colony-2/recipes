# Adaptive5 test statements

Paths are relative to `recipes/adaptive5/`. Integration tests use c2j with SQLite and recorded agent replies.

| Priority | Level | Files | Expected behavior |
| --- | --- | --- | --- |
| Critical | Integration | adaptive5.yaml, turn.yaml | Triage attributes the request and routes answers to review, simple work to implementation and uncertain requests to the chosen discovery activity. |
| High | Integration | adaptive5.yaml, review.yaml | Brainstorm revisions replace previous files, show the current index and can finish or move into planning with feedback. |
| Critical | Integration | plan.yaml, review.yaml | Each plan revision produces a new question tree. Only applicable answers, free text and comments reach the owner alongside that plan. |
| Critical | Integration | adaptive5.yaml, turn.yaml | The owner continues across activities. A separate reviewer checks the work and resumes after the owner responds. |
| Critical | Integration | adaptive5.yaml, turn.yaml, work.yaml | Each turn names the current operation's absolute artifact paths. Following a prompt literally must never place handoff files in the Git checkout. |
| Critical | Integration | adaptive5.yaml, work.yaml | A snag returns human guidance. Small repairs avoid unnecessary review. Substantive changes restart cleanup and independent review. |
| Critical | Integration | cells.yaml | Start new work with the nested Adaptive5 recipe, route creation through root and wait for blocking or named jobs. Never resubmit an existing ID. |
| High | Integration | cells.yaml | Reject malformed requests before dispatch. Return unsuccessful child results to the owner without claiming delivery. |
| Critical | Integration | adaptive5.yaml, queue.yaml | Rebase and verification failures return evidence to the owner. A successful change lands through the existing queue and publishes once. |
| Critical | Integration | adaptive5.yaml, queue.yaml | Queue rejection permits repair. An uncertain landing or failed publication cannot finish successfully or trigger blind resubmission. |
| High | Integration | turn.yaml | Missing required plan or review files stop the handoff before another agent receives incomplete work. |
| Critical | Integration, Git | ../../build.yaml, adaptive5.yaml | Ordinary builds use Adaptive5. A completed delivery reports one confirmed merge and publication through the public result. |
| Critical | Integration | ../adaptive4/continue.yaml, adaptive5.yaml | A pinned Adaptive4 job resumes its assignment with fresh instructions, saved work, human decisions, outstanding child IDs and the caller's result fields. |
| Critical | Integration | ../adaptive4/continue.yaml, continue.yaml | Compatibility checks have no work effects. A malformed transfer or incompatible release condition cannot start a second owner or publish work. |
| Critical | Integration, Git | checkpoint.yaml, continue.yaml | A human can switch revisions during review. The selected commit resumes the same session, activity, documents and child jobs without repeating the review. |
| Critical | Integration | review.yaml, checkpoint.yaml | Ordinary replies, keeping the current revision and failed preflight stay on the current workflow. Failure after takeover cannot replay the previous owner. |
| High | Integration | ../../build.yaml | A reserved release, direct merge or recovery job retains its Adaptive4 controls. An ordinary build with model overrides still uses Adaptive5. |
