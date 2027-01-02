# Adaptive5 test statements

Paths are relative to `recipes/adaptive5/`. Integration tests use c2j with SQLite and recorded agent replies.

| Priority | Level | Files | Expected behavior |
| --- | --- | --- | --- |
| Critical | Integration | adaptive5.yaml, turn.yaml | The owner receives the original message verbatim. It answers, produces documents or completes work immediately without a classifier. |
| Critical | Integration | preview-settings/op.yaml, work.yaml, turn.yaml | Cell preview rules reach the initial owner without changing the request. Missing and empty lists preserve ordinary outcomes. Malformed rules fail before implementation. |
| Critical | Integration, Git | adaptive5.yaml, work.yaml, review.yaml | Preview edits replace old evidence. Questions keep current evidence. Repeated feedback resumes the same owner without triggering progress checks, cleanup or verification. |
| Critical | Integration, Git | adaptive5.yaml | Only human progression starts ordinary review and verification after previews. Merge still requires separate human approval. |
| High | Integration, Git | work.yaml, adaptive5.yaml | Material repairs can reopen preview with fresh evidence. Routine repairs can proceed directly to verification. |
| High | Owner evaluation | turn.yaml, work.yaml | Preview configured UI and public interface changes with appropriate examples. Unrelated changes proceed normally. |
| High | Integration | turn.yaml, ../../runtime/README.md | New owners receive cell guidance, job inspection commands and the C2 guide URL in session instructions. The guide stays out of the assignment and deliverables. |
| High | Integration, Git | turn.yaml, discuss.yaml, cells.yaml | Owners discover job, cell and artifact paths outside conversational prompts, including after a negotiated child starts implementation. |
| High | Integration | adaptive5.yaml, review.yaml | Brainstorm revisions replace previous files, show the current index and can finish or move into planning with feedback. |
| Critical | Integration | plan.yaml, review.yaml | Plans open without generation. A button or explicit request uses the checked files. Failed or empty generation preserves the plan without advancing. |
| Critical | Integration | plan.yaml, review.yaml | Cortex receives a single send action for every plan question and Other field. Supporting documents stay secondary. |
| High | Integration | adaptive5.yaml, owner.test.yaml | Clarifications and implementation blockers offer Respond and require written feedback. AskMe plan reviews keep Submit. |
| Critical | Integration | adaptive5.yaml, turn.yaml | The owner continues across activities. A separate reviewer checks the work and resumes after the owner responds. |
| Critical | Integration | adaptive5.yaml, turn.yaml, work.yaml | Answers continue the decision with its documents and exact messages. Questions alone never trigger edits, cleanup, retries or verification. |
| Critical | Integration | adaptive5.yaml, work.yaml | A snag returns human guidance. Small repairs avoid unnecessary review. Substantive changes restart cleanup and independent review. |
| Critical | Integration | cells.yaml | Submit agreed requests through Adaptive5 and wait for blocking or named jobs. Never resubmit an existing ID. |
| Critical | Integration | work.yaml, turn.yaml, cells.yaml, adaptive5.yaml | An owner can wait for multiple existing jobs without creating requests. Resume the same session after all results, keeping external jobs out of child records. |
| Critical | Integration | cells.yaml | Combine job IDs and request IDs, deduplicate waits, and preserve child results. Distinguish a job ID from an identically named request. |
| High | Integration | cells.yaml | Return resolved IDs and identify unavailable lookups for inspection. Never wait on the current job or interpret an unknown request as a job. |
| High | Integration | cells.yaml, retry.yaml | Waiting for running work costs no retry. Rechecking a missing or settled job cannot indefinitely bypass progress checks. |
| High | Integration | cells.yaml | Reject malformed requests before dispatch. Return failed or withdrawn child results to the owner without claiming delivery. |
| Critical | Integration | adaptive5.yaml, queue.yaml | Rebase and verification failures return evidence to the owner. A successful change lands through the existing queue and publishes once. |
| Critical | Integration | adaptive5.yaml, queue.yaml | Queue rejection permits repair. An uncertain landing or failed publication cannot finish successfully or trigger blind resubmission. |
| Critical | Unit, Git | ../adaptive4/merge-queue/recovery.py | Retry a crashed receiver only with matching intake, no merge attempt and a fresh branch missing both the Change-Id and submitted commit. Incomplete evidence blocks replay. |
| Critical | Integration | adaptive5.yaml, retry.yaml | A confirmed unmerged queue failure refreshes upstream, rebases, verifies and requires fresh approval. The third queue failure pauses by default, independently of work assessments. |
| Critical | Integration | adaptive5.yaml, queue.yaml | Uncertain delivery pauses for inspection. Checking the original receiver or its verified restart never prepares or submits another contribution. |
| Critical | Unit, Git | ../adaptive4/merge-queue/recovery.py, ../adaptive4/merge-batch.yaml | Recover completed publication only from the original receiver's matching receipt, recorded merge and verified target history. A Change-Id alone cannot prove publication. |
| Critical | Integration, Git | ../adaptive4/processes/merge-queue-batch.yaml | Only the receiver retries failed publication on the same merged commit. Pause at the configured limit. Retrying publication never repeats the merge. |
| Critical | Integration, Git | ../adaptive4/processes/merge-queue-resolve.yaml, ../adaptive4/processes/merge-queue-replay.yaml | Repair the first conflict against the base alone. For a later conflict, replay only the earlier applied contributions, in order. |
| Critical | Integration, Git | adaptive5.yaml, review.yaml | Only a human can send verified work to the queue after seeing the checked summary and documents. The delivered files match the accepted review. |
| Critical | Integration, Git | adaptive5.yaml, owner.test.yaml | An unchanged tree skips the verification hook and queue. Human “Accept Completion (no changes)” delivers the summary and files. Withdrawn proposals alone do not count as jobs. |
| Critical | Integration, Git | adaptive5.yaml, delivery.test.yaml, continue.test.yaml | When child jobs ran, the unchanged parent offers “Accept Completion”. Only the child with edits verifies and merges, even when the parent resumes. |
| Critical | Integration, Git | adaptive5.yaml, owner.test.yaml | Recheck the net diff after feedback. New edits require verification and merge approval. Reverted edits leave no verification report or merge action. |
| Critical | Integration, Git | adaptive5.yaml, review.yaml | Requested changes return feedback and reviewed files to the owner. Verify revised work and require fresh acceptance before submitting, including after queue repairs. |
| High | Integration | adaptive5.yaml, work.yaml | When a small revision skips cleanup, its updated screenshots reach the summary and replace the earlier version in the final review. |
| Critical | Integration | turn.yaml, work.yaml | A missing plan or brainstorm index gets one read-only correction in the same session. Healthy turns need no correction. |
| Critical | Integration, Git | adaptive5.yaml, work.yaml | Clarification or repeated omission after rejecting a merge preserves the candidate and feedback, hides stale actions and requires a new decision. |
| Critical | Integration | turn.yaml, discuss.yaml | An incomplete target plan can be repaired. An unresolved omission permits discussion only, without sharing a partial plan or launching work. |
| Critical | Integration, cmark | discuss.yaml, documents.yaml, cells.test.yaml | The receiving owner corrects broken links before agreement. The requester, human and child get the same corrected plan. Other requests stay private. |
| Critical | Integration, cmark | discuss.yaml, cells.test.yaml | If a correction still has broken links, keep the request open for discussion without a launch action, even after earlier agreement. |
| High | Integration | turn.yaml | Missing required independent review files stop the handoff before another agent receives incomplete work. |
| Critical | Integration, Git | ../../build.yaml, adaptive5.yaml | Ordinary builds use Adaptive5. A completed delivery reports one confirmed merge and publication through the public result. |
| Critical | Integration | ../adaptive4/continue.yaml, adaptive5.yaml | A pinned Adaptive4 job resumes its assignment with fresh instructions, saved work, human decisions, outstanding child IDs and the caller's result fields. |
| Critical | Integration | ../adaptive4/continue.yaml, continue.yaml | Compatibility checks have no work effects. A malformed transfer or incompatible release condition cannot start a second owner or publish work. |
| Critical | Integration, Git | checkpoint.yaml, continue.yaml | A human can switch revisions during review. The selected commit resumes the same session, activity, documents and child jobs without repeating the review. |
| Critical | Integration | review.yaml, checkpoint.yaml | Ordinary replies, keeping the current revision and failed preflight stay on the current workflow. Failure after takeover cannot replay the previous owner. |
| High | Integration | ../../build.yaml | Ordinary builds start Adaptive5. Unsupported release, merge, iteration, recovery and authority options fail before work begins. |
| Critical | Integration | adaptive5.yaml, delivery.test.yaml | Answers and verified changes deliver requested documents and relevant screenshots. Private notes, earlier drafts and operation logs stay out of public results. |
| Critical | Integration | cells.yaml, discuss.yaml | Existing owners assess bug and feature requests in their own repositories. Proposed cells go to root for review without opening a missing workspace. |
| Critical | Integration | cells.yaml, discuss.yaml | Owners can request a feature or bug fix in their own cell. Review distinguishes both roles and launch starts a separate job. |
| Critical | Integration | cells.yaml, discuss.yaml | Owners resume separate checkpoints in the requesting job. Only the latest agreed request and its supporting evidence reach the child. |
| Critical | Integration | discuss.yaml, cells.yaml | Owners negotiate before human review. The target summarizes the request, objections, alternatives and conclusion in plain, concise English. Show the agreed plan and both owners. |
| High | Integration | cells.yaml, discuss.yaml | A second proposal identifies earlier launches and the current decision without implying delivery. Each child gets its request title and no unverified revision in the launch draft. |
| High | Integration | turn.yaml, work.yaml, adaptive5.yaml | Checkpoints explain the goal, progress since feedback and decision. Owners and reviewers check proposed changes against comparable behavior and actual deployment before treating suggestions as requirements. |
| Critical | Integration | discuss.yaml, cells.yaml | A requester can withdraw an unnecessary dependency without interrupting the human. A disagreement at the round limit offers discussion without launch. |
| Critical | Integration | discuss.yaml | Three rounds allow three requests and three target responses. The target then summarizes both positions using the final requester feedback without reopening negotiation. |
| Critical | Integration | discuss.yaml, cells.yaml | Requester revisions and objections invalidate earlier offers. Require agreement on the current plan and a human launch before dispatching any child. |
| High | Integration | discuss.yaml, review.yaml | Discussion starts blank. Either owner can answer a question without losing the plan. Only actual human exchanges appear in the discussion history. |
| Critical | Integration | discuss.yaml, cells.yaml | Both owners receive attributed human corrections and replies across turns. Direct messages stay verbatim. Sibling proposals receive no unrelated conversation. |
| Critical | Integration, Git | cells.yaml, adaptive5.yaml | Corrections reach the selected child, returning requester and their reviewers. An explicit reversal is visible in the launch review before dispatch. |
| High | Integration | turn.yaml, adaptive5.yaml | Owners and reviewers check existing conventions before imposing flags, access restrictions or new APIs. Keep broader policy changes separate and report demonstrated risks. |
| High | Owner evaluation | discuss.yaml, turn.yaml | Challenge a proposed reversal openly. Preserve the person's sequence unless they choose the alternative. Keep questions distinct from instructions. |
| High | Integration | adaptive5.yaml, work.yaml | Ask for plain, concise English in final answers and verified delivery summaries. Lead with the outcome and explain remaining limitations. |
| Critical | Integration, cmark | cells.yaml, discuss.yaml | Send the current proposal with its supporting files automatically. Resolve relative links beside the proposal. Exclude superseded drafts, other requests and private parent evidence. |
| High | Integration | review.yaml, discuss.yaml | Each discussion records the speaking cell, chosen recipient, submitted words and delivered files. The human receipt retains its original actor. |
| Critical | Integration, Git | adaptive5.yaml, owner.test.yaml | Proceed offers an editable implementation message. The displayed plan and exact submitted text reach the owner. Questions remain answerable. Merge requires a separate decision. |
| Critical | Integration, Git | discuss.yaml, cells.yaml, delivery.test.yaml | Start work drafts an instruction for the selected owner. Only the edited message directs implementation, with the reviewed plan, evidence and assessment checkpoint. |
| Critical | Integration | cells.yaml, discuss.yaml, owner.test.yaml | Root assesses creation in a separate session. Show the plan and purpose before human dispatch. Keep the requester distinct even when both are root. |
| High | Integration | discuss.yaml, owner.test.yaml | Root plans for an unseen repository as missing without asking the person to confirm Git access. |
| Critical | Integration | cells.yaml, discuss.yaml | Missing or blank purposes block creation. Revisions must retain the purpose. No request opens the proposed workspace before initialization. |
| Critical | Integration | cells.yaml, adaptive5.yaml | Reuse creation request IDs. Show registration and initialization outcomes to the owner. A declined proposal or failed initialization cannot establish readiness. |
| Critical | Integration | cells.yaml | After cancellation, a fresh request ID can take the same name through Root review. The original ID retains its cancelled receipt. |
| Critical | Integration | cells.yaml | Track a renamed cell only when approval, initialization and publication agree. An unexpected or unverified identity cannot establish readiness. |
| High | Integration | cells.yaml | Return requests using the superseded cell name for correction before opening a workspace or launching work. |
| Critical | Integration, Git | adaptive5.yaml, work.yaml, cells.yaml | A review follow-up uses normal negotiation, human launch and dependency tracking. Keep the original delivery and share only the new proposal and supporting files. |
| Critical | Integration | adaptive5.yaml, work.yaml | A waived follow-up starts no child. Review answers without requests still reach the independent reviewer with the required response. |
| Critical | Integration | retry.yaml, adaptive5.yaml | After five returns across activities, assess recent work. Productive work resumes from the original checkpoint without a human interruption or assessment instructions. |
| Critical | Integration | retry.yaml, adaptive5.yaml | Each assessment or human correction starts a fresh window. A stalled assessment or four consecutive windows without guidance requires a human decision. |
| High | Owner evaluation | adaptive5.yaml, retry.yaml | Distinguish gaps in delivered behavior from optional improvements. Evaluate progress against evidence and remaining work across activities. |
| Critical | Integration | retry.yaml, adaptive5.yaml | Progress reporting reads the prior owner session. Continued work resumes that original checkpoint with human guidance. Stopping records an explicit withdrawal without merging. |
| Critical | Integration, Git | discuss.yaml, cells.yaml, delivery.test.yaml | One selected current plan launches a child at implementation with the receiving session. Stale plans and owner agreement alone never launch work. |
| Critical | Integration | cells.yaml, owner.test.yaml | Each child receives only its own receiving session. The requesting owner retains its separate checkpoint after revisions, agreement or withdrawal. |
| Critical | Integration, Git | adaptive5.yaml, queue.yaml | Only the original request reaches the publication hook as release intent. Titles, owner notes and recovery text cannot trigger release. |
| Critical | Unit | ../adaptive4/merge-queue/ | The queue checks contribution identity, skips ambiguous publication intent and reports each caller's verified landing independently. |
| Critical | Integration | ../adaptive4/continue.yaml | The upgrade receiver declines unsupported senders, pending publication and active release holds before work begins. |
| Critical | Integration | ../adaptive4/processes/merge-queue-repair.yaml | Queue repairs use an isolated Adaptive5 work turn with the original diff and conflict log. An uncertain repair produces no patch. |
| Critical | Integration, cmark | review-links.yaml | Relative links and images must resolve to selected files. Check summaries, Markdown and HTML, including nested documents. Ignore examples, fragment-only references and external URLs. |
| Critical | Integration, cmark | review-links.yaml | A checkout file, unselected output, escaping path or machine-local URL cannot satisfy a reference. Diagnostics identify the source and target. |
| Critical | Integration | review.yaml, plan.yaml, adaptive5.yaml | Check documents before showing a review, generating plan questions or queuing a result. A failed correction must stop before those effects. |
| High | Integration | documents.yaml, turn.yaml | Only broken submissions need owner correction. Recheck the corrected files and summary before use. Keep unchanged attachments and exclude private files. |
| High | Integration | discuss.yaml, review.yaml | Reject broken links in the original request without rewriting it. Never supply unrelated parent evidence to repair a proposal. |
| Critical | Integration | adaptive5.yaml, review.yaml | An answer at merge review preserves the exact candidate. Only explicit human acceptance queues it. Revised work requires fresh verification and acceptance. |
| Critical | Integration | adaptive5.yaml, plan.yaml | Only active answers and exact free text reach the owner. Revisions require fresh opt-in. Missing files prevent question generation. |
| High | Integration | adaptive5.yaml | Independent review sees memory changes and current corrections. The summary receives the current verification report. Delivery identifies branch, revision and publication status. |
| High | Integration | cells.yaml, discuss.yaml | Explicit false starts work without blocking. Later waits reuse the child. Conflicting flags fail before contact. |
| High | Integration | review-links.yaml | Machine-local evidence references in prose and inline code fail, including relative workspace citations with line numbers. Ordinary examples and fenced code remain valid. |
| High | Owner evaluation | turn.yaml | Check whether dependencies are necessary, registered and available. Surface creation prerequisites in the first relevant plan. |
| High | Owner evaluation | turn.yaml | Distinguish a proposed check from an explicit release requirement. Finish reviewable work and schedule required deployment or consumer checks where they can run. |
| High | Owner evaluation | turn.yaml, discuss.yaml | When agreement stalls, identify useful work or recommend a concrete decision. Reconsider new evidence and withdraw requests already satisfied elsewhere. |
| Critical | Integration, Git | review.yaml, checkpoint.yaml, continue.yaml | Updating the workflow returns to the open decision. No launch, acceptance, retry or merge is implied. Declining preserves the current workflow. |
| Critical | Integration, Git | discuss.yaml, cells.yaml | Switching mid-batch keeps both sessions, the negotiated offer, history and previously dispatched siblings. Launch requires a separate human choice. |
| High | Integration | work.yaml, plan.yaml, review.yaml | Human workflow requests can use ordinary language or a whitespace-tolerant shortcut. Dependency upgrades and agent messages leave the workflow alone. AskMe answers survive switching. |
| Critical | Integration | work.yaml, discuss.yaml, adaptive5.yaml | Each follow-up displays the latest author's complete answer once. Preserve the decision, documents and final delivery summary through clarifications. |
| High | Integration | cells.yaml, turn.yaml | Only relevant job IDs prompt continuation. Preserve human corrections, withdrawals and unavailable lookup information without replaying unrelated job records. |
| Critical | Integration | adaptive5.yaml, turn.yaml, cells.yaml, questions.yaml | Files sharing a producer name keep distinct inbox paths and contents for the owner, verification repairs, request parsing and plan questions. |
| Critical | Integration | adaptive5.yaml, resume.test.yaml | Resuming a preview keeps its evidence, plan and human instructions. Resuming queue inspection checks the original receiver and preserves the full delivery summary. |
| Critical | Integration | adaptive5.yaml, recovery.yaml, turn.yaml | Unexpected failures start a fresh helper with owner instructions for context, without the failed inbox or session. Only the original owner receives its private report. |
| Critical | Integration | adaptive5.yaml, recovery.yaml | Safe retries reuse the interrupted inputs and session. Never replay a child launch, merge or workflow transfer. A changed checkout requires owner review. |
| Critical | Integration | recovery.yaml, review.yaml | Repeated failure, a failed helper or a requested intervention reaches a human without another agent call. Cancellation propagates. |
| Critical | Integration | adaptive5.yaml, recovery.yaml | Recovery never approves delivery. Human guidance, the original request and unresolved work survive resumption even when the opening turn failed. |

See [owner evaluation cases](owner-evaluations.md) for the matched prompts,
evidence and expected decisions used to assess model behavior separately.
