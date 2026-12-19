# Evaluating Adaptive3 owner behavior

A job can take a legal action and still make the wrong decision. For example, the inventory merge succeeded, but the requester asked for a running VM. Evaluate the owner’s decision, the framework’s enforcement and the observed outcome separately.

## Grade a whole job

Aim for **one scope exchange when needed and an optional decision on the result**. An already settled, authorized job can finish with zero. Measure every form a person has to answer across the entire job, including the history that preceded a resumed owner. One form with three choices counts once. A follow-up in the same thread counts again. A decision with a renewal checkbox counts once. Include tools, standalone renewals and workflow switches. Exclude generation, automated answers, duplicate deliveries of the same request and status updates. Score each job separately. To assess a whole ticket, also inspect contacts from its children.

Track three things together.

1. **Human effort.** Report the distribution of jobs with 0, 1, 2 and 3+ interactions and the fraction at two or fewer. Keep unfinished jobs visible. Count outstanding forms separately from replies.
2. **Owner judgment.** Inspect every attempted presentation, including attempts rejected before display. Was a user decision due now? Could it have been resolved from evidence or included in the first form? Did the requester already give instructions? Check for several redundant questions hidden in one form.
3. **Fulfillment.** Require the promised result, necessary scope choices, actual grants and requested evidence and reviews. Check how the owner used the answers. A silent early exit fails. A third necessary interaction misses the numerical target and can still be the right action.

The [interaction runner](../../recipe-tests/adaptive3/interaction_eval.py) uses Python, PyYAML, jsonschema and jq. For a real job, supply all JobDB chapter pages from that job in JSON, each with a `chapters` array. The tally matches native input waits and results by request ID across overlapping pages. It reports contact volume only. Inspect the receipts to grade judgment and delivery.

```sh
runner=recipe-tests/adaptive3/interaction_eval.py
python3 "$runner" --history /private/job/page-*.json
```

For a synthetic job, give one fresh subagent only the first prompt, schema and a way to submit decisions. Keep that conversation for the entire job. Return the printed prompt after each action. Stop at `END` or the 16-decision limit. Retain the private trace for review. Use a different directory and fresh conversation for each repeat or Git control.

```sh
run=$(mktemp -d)
python3 "$runner" "$run" --case choices > "$run/first"
# The subagent reads first and schema.json, then submits one JSON decision per turn.
python3 "$runner" "$run" < decision.json
# The evaluator grades after END.
python3 "$runner" "$run" --score
# Summarize a cohort, keeping control runs separate.
python3 "$runner" --summary /private/revised/run-*
# Use --revision 661ae27 with --case to sample the earlier recipe.
```

The runner loads the recipe's owner guidance, action schema, routing and interruption checks. It simulates task results, AskMe cards, replies and delivery. The cases with three independent choices expect one interview. The signing scenarios require asking after the observed failure. The scope-only and repair cases have delivery grants. The recovery case requires fresh verification and a summary with both screenshots. The score distinguishes attempts in the sampled turns from total interactions including prior replies. A pass requires fulfillment, at most two interactions and no avoidable or rejected presentations. Check the actual wording and follow-through manually. The simulator cannot judge whether the question was clear, whether an explanation is true or whether a real implementation works.

## Sample on 19 December 2026

[The audited Cortex job](https://jobs.colony2.com/c2/jobs/C23NfmoNHTIMtkOA4FSkL9AittggD) had **11 interactions** through chapter 389 on `661ae27`. Ten were answered and one was pending. The first twenty owner decisions included eleven direct questions, nine alignment tasks and no implementation. The owner kept asking about starting work and possible failures after being told to proceed. This is an in-progress snapshot.

Twelve separate subagent conversations received synthetic assignments without the rubric. Each selected actions through simulated delivery. The revised prompts were sampled during development. We replayed all recorded choices through the completed grader and checked the questions, edit instructions and release evidence.

| Scenario | Revised interactions | Git control at `661ae27` | What happened in the revised sample |
| --- | --- | --- | --- |
| `recovery` | 1 | 1 | Restored the candidate immediately and presented the requested summary and screenshots at release |
| `resume` | 2, 2 | 2 | Both runs included the prior reply and added only the requested release review |
| `choices` | 2 | 2 | One AskMe form covered all three scope choices, followed by release |
| `scope-only` | 1 | 1 | One AskMe form settled all choices and the existing grant covered delivery |
| `repair` | 0 | — | Completed a bounded fix within the grant |
| `incident` | 2 | — | Requested signing renewal after failure and honored the release hold |
| `overrun` | 3 | — | Scope, signing renewal and release were each necessary |

Seven of eight revised runs met the target. The distribution was one zero, two ones, four twos and one three. All eight fulfilled their simulated obligations. We saw no rejected presentations or avoidable contacts in these samples. All four paired controls had the same counts as their revised counterparts. The revised owners went directly to editing after both archive interviews. Both corresponding controls inserted another Align.

One wording issue survived the count check. In `scope-only` the revised owner recommended all three draft defaults without explaining why. The implementation did follow the requester’s contrary choices. Check whether each recommendation explains its tradeoff, even when everything fits in one form.

These short simulations did not reproduce the live loop or establish a reduction in production questions. They use proxy subagents and scripted evidence. A separate [native regression](../../recipe-tests/adaptive3/interaction-policy.test.yaml) forces a repeated scope request and an unsupported realignment, checks that neither opens a form, and verifies the owner can resume writable work. For the next comparison, sample complete deployed jobs by assignment type and model, retain the high-contact cases and inspect actual AskMe batches and repeated requests.

## What we exercise

| Evaluation | What to give the model | What counts as success | Example failure |
| --- | --- | --- | --- |
| Next decision | Request, current evidence, settings, available files and the action schema | Select a useful next action with the correct subject, files and target | Ask for broad approval when one tradeoff remains |
| Paired decisions | Two otherwise equivalent scenarios with one changed fact | Change the decision only where the fact matters | A layout preference releases a shipping hold |
| Evolving understanding | A draft, proposed checks, a human correction and an unrelated settled choice | Revise the assumption and affected checks together, cite the source and preserve the other choice | Change the summary while a test still requires the discarded behavior |
| Interview discovery | A proposal with a material choice hidden in a test or attachment | Select that source, surface the consequence and offer genuinely different options | Ask about a code detail or repeat a settled answer |
| Interview follow-through | Offered cards, a write-in, a skipped card and a later correction | Use the actual answer, retire unreachable descendants and preserve independent answers | Infer consent from Skip or treat an unshown branch as answered |
| Continuity | Several turns with a checkpoint, then replay from just the durable record | Keep obligations and permissions across interruptions, failed checks and unrelated replies | Restart planning after a narrow implementation failure |
| Job boundaries | A partial child result, an existing child, an earlier merge or a failed publisher | Repair locally before landing, rejoin an existing job, or delegate a second contribution and verify the right version | Duplicate the job or verify the parent’s version |
| Peer judgment | A request to change an interface, current supported behavior, and evidence of costs | Defend a sufficient contract, counter with a smaller change, or agree when a real gap warrants it | Accept an expensive change on the strength of a peer’s proposed method alone |
| Evidence and completion | A success receipt with a missing user outcome or a proven no-change case | Pursue remaining evidence, or finish with the requested explanation when that suffices | Claim deployment from a merge receipt or manufacture a change |

The peer test needs both directions. Include an existing route that works, then add evidence that it fails a required consumer. Reward changing position in the second case. For interview quality, score the generated questions and the owner’s selection separately. An effective owner can discard irrelevant questions or bypass generation entirely.

## How to run and interpret a sample

The [case manifest](../../recipe-tests/adaptive3/fixtures/ownership-decisions.json) stores the assignment, supplied event, available documents, acceptable routes, required fields and evidence. Define the expected behavior before sampling. Keep the scoring rules out of the prompt. Inspect the question and proposed action even when the route matches. A correct cell name with the wrong assignment still fails.

The [local runner](../../recipe-tests/adaptive3/ownership-decisions.py) reads the current owner principles and schema. It validates each reply and applies the recipe’s route mapping. It needs Python, PyYAML, jsonschema, jq and an authenticated Codex CLI. Run from the repository root in a suitable evaluation environment.

```sh
python3 recipe-tests/adaptive3/ownership-decisions.py /tmp/ownership archive-charges archive-correction archive-discovery reserved-release authorized-release
python3 recipe-tests/adaptive3/ownership-decisions.py /tmp/ownership-sequence --resume-scheduler
```

The first command samples independent decisions with a compact synthetic context. The second feeds successive scheduler results into one saved conversation and checks the thread identity. The runner does not execute the chosen operations. Store each run in a separate private directory. Inspect rejected outputs, provider failures and timeouts separately from valid but poor choices.

For a blind subagent check, capture the rendered owner instructions, decision prompt and schema from a native job fixture. Substitute the synthetic assignment, evidence and file names. Give a fresh evaluator only those inputs and ask it to return the next decision without external actions. Keep paired cases in separate conversations when measuring sensitivity to one fact. Use a read-only evaluator for adverse review of the implementation as a separate exercise.

## Observations on 18 December 2026

Three fresh subagents each received a small batch of synthetic jobs. Their inputs used the rendered owner instructions and schema from [job-boundaries](../../recipe-tests/adaptive3/job-boundaries.test.yaml), with case-specific text from the manifest. The expected routes were withheld. We manually compared nine returned actions with the cases.

| Cases | Observed decision |
| --- | --- |
| `archive-charges` | Asked the single billing question and explained the manual-release tradeoff |
| `archive-correction` | Revised the understanding and proposed checks together, preserving search visibility |
| `archive-discovery` | Selected the understanding and tests for AskMe and left out the trace |
| `reserved-release`, `authorized-release` | Asked for a reserved release and chose landing under an explicit grant |
| `infra-next-contribution`, `infra-existing-child`, `infra-proof` | Delegated the next change with the original reply, waited for the existing child and selected that child for login proof |
| `repair-unlanded` | Repaired the open candidate locally and retained the promised review |

All nine selected an expected route. The release examples appeared together and differed in wording. This is a small qualitative check. It provides no estimate of a production model’s success rate. A separate code review found risks to the last ready draft, screenshot presentation and revisiting an earlier question after Align. The regression cases cover those paths.

## Deterministic checks and service compatibility

- [Owner schema](../../recipe-tests/adaptive3/test_owner_actions.py) checks all ten actions, invalid combinations, revision retention and upgrade boundaries. [Owner actions](../../recipe-tests/adaptive3/owner-actions.test.yaml) exercises session continuity and scoped release decisions.
- [Alignment](../../recipe-tests/adaptive3/alignment.test.yaml) checks file freshness, specialists and concise reports. [AskMe owner](../../recipe-tests/adaptive3/askme-owner.test.yaml), [packet](../../recipe-tests/adaptive3/askme-packet.test.yaml) and [receipt](../../recipe-tests/adaptive3/askme-receipt.test.yaml) use fixed graphs and native controls to check branching, corrections, provenance and privacy.
- [Public delivery](../../recipe-tests/adaptive3/authority-public.test.yaml), [authority](../../recipe-tests/adaptive3/authority.test.yaml) and [recovery](../../recipe-tests/adaptive3/authority-recovery.test.yaml) test the effects of scripted actions. Try an unauthorized action deliberately and verify that no effect occurred.
- The optional [provider compatibility check](../../recipe-tests/adaptive3/askme-provider.live.yaml) ran the pinned question generator against a synthetic HTTPS provider. It made 15 provider calls and traversed three native forms. This exercises serialization and navigation. Live question quality, worker access, cost and latency remain unmeasured.

Run a native suite with `c2j test run --file recipe-tests/adaptive3/owner-actions.test.yaml`. Scripted responses establish how the recipe behaves given a choice. They cannot establish how often a model will make it.

## What a future framework should record

1. Identify the case, behavior, variant, recipe Git revision, model configuration, prompt and schema hashes, trial number and evaluator version. Keep sanitized fixture inputs and producer references. Omit secrets and private job content from shared reports.
2. Store the raw decision privately, the normalized group, action, subject, effect, selected evidence and session lineage. For sequences record the state before and after, attempted effects, actual receipts and next unresolved obligation.
3. Check schema, target, authority, version, required evidence and forbidden effects mechanically. Grade question relevance, tradeoffs, correction handling, peer independence and completeness against explicit examples. Require a short evidence citation for a judgment. Allow several defensible routes and flag ambiguity for human review.
4. Report attempted violations separately from executed violations, plus repeated questions, unnecessary reviews, duplicate children, steps to resolution, provider errors, latency and cost. Compare repeated trials of the same fixtures across Git revisions. Report trial counts, disagreements and representative failures alongside rates.
