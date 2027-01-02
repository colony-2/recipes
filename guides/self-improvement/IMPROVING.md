# Turn findings into tested improvements

Use this method when observed jobs motivated the requested work. For ordinary
recipe edits, use [general improvement guidance](../RECIPE_IMPROVEMENT_GUIDE.md).
The [documentation map](../README.md) routes to the existing technical contracts;
the [audit skill](../../.agents/skills/audit-recipe-jobs/SKILL.md) keeps this method
within the current build phase.

## Choose a bounded plan

Use the observed causal chain to choose changes. If the owner lacked a fact,
fix the handoff. If it had the facts and misjudged the request, try a shorter
instruction and replay the decision with the context it had at the time. If the
recipe overrode a sound choice, inspect the condition and the invariant it protects. Prefer repairing a current
contract, instruction, or transition when that addresses the problem. A larger
redesign is appropriate when evidence shows the current mechanism is the cause;
compare alternatives and explain the cost. Avoid both habitual rewrites and a
rule that every improvement must be incremental.

In `improvement-plan.md`, make each selected operation understandable:

- Describe it as a bug fix, enhancement, or clarification in ordinary text.
- Link the observed behavior and evidence; name the desired outcome.
- Identify the responsible cell and concrete recipe, prompt, hook, or test changes.
- State meaningful regression checks and the behavior the next audit should see.
- Record priority, dependencies, material risks, deferred work, and the stopping point.

Do not introduce special finding keys, parallel tracking maps, or a machine schema
just to organize this report. Markdown headings and direct evidence references
usually suffice. Base the classification on the recorded decisions and outcomes.

Implement recipe-owned work in this cell. For c2j/c2ops/application defects, record
a concise owner-specific bug report or feature requirement and use ordinary serving
consultation when needed. Do not require this improvement job to solve every
external failure or submit new delivery jobs beyond the requested constraints.
If no change is justified, explain that conclusion and retain the useful audit.

## Carry the plan into Adaptive5

When the owner selects planning, prepare the evidence and proposed fixes in
[the plan](../../recipes/adaptive5/plan.yaml). The plan index should explain
the selected work and test statements. Put the detailed inventory and audit in
supporting documents. Record the observation window once. The same owner
uses the plan, alignment answers and selected files during implementation.
An independent reviewer needs the evidence behind each change, even when
the owner remembers the original investigation.

Assess this cycle against the requested deliverables and selected fixes. It does
not require historical jobs to succeed retroactively, future production cohorts
to finish before merge, or runtime provenance that is irrelevant to the fix.
Retain important existing product requirements while correcting overreaching
generated validation choices. Ask a human only for a necessary unresolved decision;
there is no routine audit-plan approval checkpoint.

Work in the owning cell. Inspect saved evidence before starting over.
For a dependency, check the receiving cell’s merge and any required
publication before claiming it is available to a consumer. See
[artifact bindings](../RECIPE_ARTIFACTS_REFERENCE.md), [node scope](../NODE_SCOPE_SPEC.md),
[the hook contract](../BUILD_HOOKS_USER_GUIDE.md) and [operations](../ops/README.md).

## Test the boundary that failed

For deterministic bugs, reproduce the actual failing contract or transition when
possible, then demonstrate the corrected outcome. Cover a relevant negative case
and a healthy behavior that must remain possible. Useful examples are:

- Rephrased blockers exhaust a bound; real candidate progress still continues.
- Selected parent artifacts are retrievable; unrelated documents are not copied.
- Independent review and negotiation stay read-only. The same working owner can discuss a plan and implement it.
- A child failure reaches the parent even while a goal remains open.
- An investigation's valid report can complete without certifying the parent's product outcome.

Use native c2j cases with actual artifact, command, workspace, permission, hook,
and child-job behavior where those are the relevant boundaries. Script agent
responses to validate orchestration. Test output schemas independently of mocked
`output_schema_valid` flags. Do not add assertions that simply repeat prompt
wording or claim that scripted decisions prove an LLM's reasoning quality.
For a judgment change, compare sampled replies to the original prompt and the
revision using the same evidence. Include a case where the human really is needed.
Report what the samples suggest, then check the effect in a later live cohort.

Run focused native cases while implementing and report their results. The Recipes
verify hook runs the repository-wide CI checks before merge and returns failures
for repair. Record the c2j version, recipe revision, commands, outcomes, and
any genuinely unavailable coverage.
Use [native testing](../NATIVE_RECIPE_TESTING.md) and the
[case examples](../../examples/authoring/README.md). A fixture that skips
the failed boundary can confirm a local branch while missing the original bug.

### Evaluate an owner decision

For a prompt change, save a redacted case with the exact request, activity,
allowed outcomes, visible evidence, prior answers and session context. Write the
acceptable actions and failure conditions before comparing variants. Include a
similar case where the opposite action is correct.

Replay each variant on the same cases with the same model, tools and settings.
Repeat uncertain decisions and record the number of runs. Score the proposed
action, structured outcome, human interruption and delivered evidence separately.
For example, a good explanation paired with a wait for a nonexistent child
fails the routing check. Report inconsistent runs and missing context. A scripted
recipe test establishes what the framework does with a choice. A model replay
estimates how often the owner makes that choice.

## Assess, review, and observe the next cycle

In `implementation.md`, compare the result against the plan: changes completed,
deviations and reasons, external gaps, test evidence, and limitations. Keep the
normal review brief focused on the outcome and decision. Distinguish deterministic
fixes from prompt guidance whose practical effect needs later observation.

Finish this bounded cycle after its selected work and normal review/publication.
Do not start another census because jobs appeared while implementation was running.
For the next cycle, carry a short prior audit/assessment and concrete expectations:
fewer unnecessary questions, fewer unchanged retries, faster useful failure
handoffs, correct evidence retrieval, or clearer review decisions.

Compare jobs using the new recipe/session context with a relevant earlier cohort.
Keep observation windows and denominators explicit. Faster honest failure can be
an improvement even if a raw failure count rises. Existing jobs retain captured
recipes, so their old behavior does not by itself disprove a fix. Merge and passing
tests establish a reviewed candidate, not proof that every deployed worker or
active job has adopted it.
