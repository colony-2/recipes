# AskMe feature request — prepare focused follow-up interviews for Adaptive3

**Follow-up to the first release.** [Adaptive3 will first consume V1 unchanged](adaptive3/PLAN_INCREMENTAL_ALIGNMENT.md#first-release-with-the-current-op). Recipes can display two or three alternatives and walk supported branches across native forms. This request improves later question generation and host compatibility.

**Target cell** — `askme`

**Requested change** — Extend [`ops/question-set`][op] so callers can specify the choices their client supports and prepare a new interview from current material, new evidence and previously submitted answers. Keep existing callers working unchanged.

## Why we need it

In the [Adaptive3 implementation plan](adaptive3/PLAN_INCREMENTAL_ALIGNMENT.md), one owner keeps an evolving account of the intended outcome, the evidence, the proposed behavior and what remains open. At any point the owner can supply that document and selected material such as proposed tests, a measured change summary or a description of a screen. AskMe looks for consequential assumptions the owner may have missed. It prepares a question tree that the person can walk without waiting for a model between answers.

The first round should challenge assumptions across the supplied material, even when the owner has a narrow focus. A later round should concentrate on what changed or remains unresolved. Ask only when different plausible answers would affect the work. When the person chooses **Send my answers**, the job owner reconciles the actual replies with the work and decides how to proceed. A person should be able to steer the work without reading the underlying documents or repeating settled preferences.

## What already works

At [AskMe `4c33130`][ask], `question-set` already accepts named Markdown or a stored `documents_file`, explores hypothetical branches, validates prerequisites and returns a walkable `InterviewPacketV1` with exploration details. Keep that model. Each invocation prepares one packet. The caller owns continuity.

Two gaps remain for richer integration.

1. [Adaptive3’s interview contract][adaptive] calls for three distinct substantive choices, plus host-provided Other and Skip. [The generator][generator] permits two or three choices and may require special outcomes the host never emits. Replaying the [alerts fixture][fixture] produced six questions after audit. Five had two choices, and one depended on `frequency=not_sure`. That packet is valid for V1. A host offering only three choices, a write-in and Skip cannot walk it as intended.
2. We can include prior feedback as Markdown today. The op has no explicit way to distinguish submitted replies, the owner’s interpretation and the particular decision to explore next. The [standalone app][prompt] already has guidance on settled issues and reopening earlier choices. We want that behavior available to a stateless caller.

## Requested behavior

### 1. Generate a graph the host can present

Let a caller request exactly three distinct, meaningful substantive alternatives per card and declare which reserved outcomes can activate follow-ups. Apply these constraints to initial questions, expansions, repairs and audit additions. Validate the final graph, including inherited prerequisites and packets shortened by a budget limit.

For a host using the proposed three-choice policy, **Other** accepts a write-in and **Skip** expresses no preference. Neither should consume a substantive choice. Skip must never activate a branch. Allow a host to disable all reserved prerequisites, including `none_fit`, when it sends unexpected text back to the owner for interpretation. A host that supports more outcomes should retain the ability to use them.

When only two credible alternatives exist, avoid inventing a third or disguising a skip as a choice. Return caller-only references and reasons for known omissions, including questions dropped when a dependency was removed. Report unexplored branches when the generation budget runs out. Report gaps even when other cards remain usable. Distinguish a complete packet with no questions, partial coverage and an invalid result. The owner can ask about a missing decision directly.

### 2. Prepare another round from submitted feedback

Let the caller supply revised source documents together with optional context for the next round.

- **Submitted evidence** includes caller-supplied references, original question text, offered choices, actual selections, typed replies and explicit skips. Include the originating packet and question versions for interview answers and the source exchange for direct replies. Distinguish current answers from superseded history. Recipes supplies the submitted path only. Omit drafts and inactive descendants from current preferences.
- **New evidence** identifies changes since the last round, such as a failed check, a newly discovered cost or a constraint from another cell. Include source references and distinguish facts from proposed implications.
- **Owner’s focus** identifies the unresolved behavior, what prompted the follow-up and how different answers could change the work. Treat this as the owner’s account. Preserve the distinction between it and the person’s words.
- **Reopening a decision** should have a specific reason. If a prior answer is affected, link the question to the supplied answer reference and give the participant a brief explanation of what changed. A new implication of an answer can warrant a follow-up even without new external evidence.

Use this context throughout preparation, expansion and audit. Avoid repeating settled preferences under new wording. Treat skips and rejected premises as unresolved where relevant. Keep hypothetical paths separate from real replies. Generate a fresh, self-contained packet whose `requires` conditions resolve within that packet. A participant should never have to replay an earlier interview to unlock a question.

### Example for a two-round fixture

The first interview asks what happens to queued jobs when a workspace is archived. The person writes “Finish jobs that are safe to repeat.” They also choose “Only in search” for where archived workspaces appear.

A check now shows that retrying some jobs could duplicate charges. The owner supplies the finding and asks for a second interview about the remaining jobs.

> Some jobs could charge someone twice if repeated. What should archiving do with those jobs?
>
> **Hold them for review** · **Delay archiving until they finish** · **Archive now and let them finish**

Only **Hold them for review** should open a question about releasing held jobs. Search visibility stays settled. If the person had skipped the search question, the generator could not claim they chose search.

If the participant changes **Hold** to **Delay**, the client retires the release answer. The next packet must work with only the still-relevant submitted path. The host is responsible for reconciling that path against the graph before submission.

## Suggested interface and compatibility

The names below are illustrative. AskMe can choose the API. A stored context artifact would let a recipe pass exact submitted evidence without putting a transcript into a title or inline prompt.

```yaml
documents_file: ${{ sequence.bundle.artifacts["documents.json"] }}
choice_policy:
  substantive_choices: 3
  allowed_reserved_prerequisites: []
round_context_file: ${{ sequence.bundle.artifacts["round-context.json"] }}
```

Keep the existing input and V1 output contracts when the new options are absent. Preserve stored-artifact validation, provider limits, usage reporting and question versioning. If extra provenance or diagnostics would break the closed V1 schema, use an explicitly versioned result or compatible companion output. Keep internal references and raw feedback out of participant-facing text and diagnostics.

## Acceptance and handoff

- Exercise the existing one-round fixtures unchanged. Include the current two-choice and reserved-outcome cases.
- Exercise the constrained host with a controlled provider. Include a disallowed prerequisite introduced during audit and a shortened packet. No published branch should require an unavailable control.
- Return a mixed packet with one valid card, one binary decision omitted under the requested policy and one dependent branch removed. Explain the omissions privately.
- Start with the owner focused on search and a cancellation assumption visible only in the tests. Show how generation can challenge the assumption independently.
- Replay the two-round example. Show the exact submitted text and owner focus reaching generation separately, a conditional follow-up, and no need to resubmit an earlier answer.
- Cover a corrected answer, a skip, a genuinely reopened choice and an unsupported prior-answer reference. Reject invalid references. Verify that a later packet can be walked without a model or an AskMe session.
- Document the input and output shapes, failure behavior and a minimal c2j consumer example. Return a fetchable commit for Recipes to pin. Include one sample generated follow-up for human review of relevance and wording.

## Scope boundary

No new AskMe session service, feedback assessment op, approval logic or storage integration is requested. Cortex owns the controls, local drafts and cross-device checkpoints. A pause or checkpoint never submits answers. Recipes selects source material, supplies explicitly submitted feedback separately from the owner’s interpretation, validates the returned path and records the handoff. The owner decides whether to ask again. AskMe prepares the requested packet.

[ask]: https://github.com/colony-2/askme/tree/4c33130f7f2eefc5ffa2e31a1ebd05266eff085e
[op]: https://github.com/colony-2/askme/blob/4c33130f7f2eefc5ffa2e31a1ebd05266eff085e/ops/question-set/README.md
[generator]: https://github.com/colony-2/askme/blob/4c33130f7f2eefc5ffa2e31a1ebd05266eff085e/ops/question-set/packet.py
[fixture]: https://github.com/colony-2/askme/tree/4c33130f7f2eefc5ffa2e31a1ebd05266eff085e/tests/fixtures/interview/v1
[prompt]: https://github.com/colony-2/askme/blob/4c33130f7f2eefc5ffa2e31a1ebd05266eff085e/app/prompts/system.txt
[adaptive]: https://github.com/colony-2/recipes/blob/50eeb82497d1b069c21ece8494a99972360b0ea1/recipes/adaptive3/prepare-interview.yaml
