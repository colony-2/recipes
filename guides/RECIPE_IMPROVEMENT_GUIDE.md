# Improving recipes

Use this guidance for recipe bug fixes, enhancements, and clarifications,
whether prompted by a job audit, a feature request, or local development.
Read [PURPOSE.md](../PURPOSE.md) for ownership and use the
[documentation map](README.md) to select the relevant contracts and tools.
An audit is one way to find work; it is not a prerequisite to every recipe edit.

For changes to the public build, start with the [Adaptive5 activities](../recipes/adaptive5/README.md)
and [behavior checks](../recipe-tests/adaptive5/statements.md).

## Principles

- Give agents enough context to use their judgment: the current assignment,
  phase, cell, available tools, automatic persistence, and selected evidence.
  Runtime permissions enforce the execution boundary. A denied operation is
  diagnostic information, not automatically a question for the human.
- Prefer native operations, typed values, ordinary files, and existing recipe
  state. Add orchestration only when a concrete transition or invariant needs it.
  Avoid parallel status maps, synthetic tracking keys, large prompt payloads,
  and keyword rules for judgments the working agent can make.
- Synthesize execution handoffs from settled decisions. Select necessary files
  and retain producer references for retrieving more. Resume the working owner for
  planning and implementation. Keep a reviewer independent. A progress report
  uses a read-only branch of the working session.
- Carry only the facts needed for the next decision. Child identity and outcome
  support waiting and recovery; accepted assignments and approvals authorize work;
  selected evidence references support assessment. Past activity alone does not
  justify forwarding a record. Leave complete child outputs, transcripts and
  nested coordination history at their producer and retrieve them for a concrete
  question. Automatically forwarding the same history in an artifact preserves
  the propagation problem. See [Adaptive5 document selection](../recipes/adaptive5/README.md#documents-and-screenshots).
- Match acceptance to the assignment. A child does not own its parent's entire
  recovery goal. A requested investigation may finish with precise unavailability;
  that does not certify unresolved product behavior. Human scope decisions take
  precedence over incidental choices in a generated validation plan.
- Keep code in its owning cell. The receiving cell merges its changes and
  publishes any required package. Verify availability through the consuming
  cell’s normal dependency mechanism. A saved snapshot can help diagnose a
  failure but cannot establish delivery.
- Preserve useful progress and report honest failures. The parent follows actual
  child attempts, inspects retained work, and chooses a corrected fresh attempt.
  Rephrasing a blocker or polling an unchanged job is not progress. Cancellation
  and terminal failure retain their meanings.
- Ask for alignment on decisions that can still change the work. Give a short
  summary, a recommendation and the tradeoffs. Link supporting documents and
  carry prior answers forward. Deliver a clear result even when no reply is needed.
- Test the boundary that failed with native artifacts, workspaces, permissions,
  command diagnostics, and state transitions where relevant. Script agent decisions
  to test routing without claiming to measure model judgment. Preserve a healthy
  behavior alongside each meaningful failure regression.
- Evaluate the existing mechanism before replacing it. Prefer a focused correction
  when sufficient; justify a larger redesign when the mechanism is the cause.
  A history of rewrites is reason to investigate carefully, not a ban on redesign.

## Apply the guidance to the work at hand

Start with [recipe authoring](RECIPE_AUTHORING_GUIDE.md),
[node scope](NODE_SCOPE_SPEC.md), and the [operation index](ops/README.md) for
implementation. Use [native testing](NATIVE_RECIPE_TESTING.md) for regressions and
the [adaptive process](../recipes/adaptive5/README.md#build-process) to assess flow changes.

For work motivated by observed job behavior, use the repository skill
[audit-recipe-jobs](../.agents/skills/audit-recipe-jobs/SKILL.md) and the
[audit backgrounders](self-improvement/README.md). They add cohort selection,
evidence collection, prioritization, and later observation. Historical examples
in [BACKGROUND.md](self-improvement/BACKGROUND.md) explain earlier decisions;
verify current source and deployed versions before treating an old report as a
present defect. Keep routine changes scoped to their request.

Recipes must not impose execution timeouts through metadata, operation inputs,
command flags or embedded code. Use supported omission; runtime defaults, authority
bounds and cancellation remain. See the [authoring policy](RECIPE_AUTHORING_GUIDE.md#execution-timeouts).

For an iteration, retry or search heuristic, trace exhaustion through the public caller. Return evidence and remaining options to the owner. Test the boundary, the authorized next attempt and the human decision when automatic recovery runs out. See [Adaptive5 retry checks](../recipes/adaptive5/retry.yaml).
