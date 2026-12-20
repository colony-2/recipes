# Cell memory and team preferences

A contributor can teach the next owner how this team likes to work. Assume the contributors to a cell are generally consistent. **One clear statement about recurring work is enough.** Apply it to the current job first. Preserve it when it would change a future decision in this repository.

A team preference is a default. A specific instruction for the current job takes precedence. Established requirements, verification, release holds and delivery authority still apply.

## What to keep

| What the contributor says | What a future owner should do |
| --- | --- |
| “I usually want to see the full documents.” | Include the full documents with the short introduction and questions. The reader can choose how much to read. |
| “For anything nontrivial, brainstorm alternatives before settling on a design.” | Compare plausible approaches before recommending one. A small mechanical edit can proceed directly. |
| “We already use `pnpm install`. Adding this dependency should keep that working.” | Preserve the clean install command and verify it when changing dependencies. Protect the behavior with an appropriate regression test. |
| “Just send me a summary this time.” | Apply the exception to this job. Leave existing defaults in place. |
| “For my account only, always show the full document.” | Honor the individual request here. The current shared guidance has no per-person entries. |

The scope of the statement matters more than the pronoun. A person saying “I prefer” can establish a team default. A chosen implementation option, a skipped question or an unselected AskMe suggestion gives little evidence about future jobs. Use the original question with its reply, including any explanation in Other. If the evidence conflicts with existing guidance, resolve the current work on its merits and leave the default alone until the change is clear.

## What goes in Git

Use a **Team preferences** section in the applicable `AGENTS.md`. Keep guidance short, scoped and useful without its original conversation. For example, a cell might have the following section.

```markdown
## Team preferences

- For a nontrivial design, compare viable alternatives before recommending one.
- When sharing a proposal, include the complete document with the short introduction and questions.
```

Keep source receipts and discussion in the job. Omit names, email addresses and quotations from shared preferences. Update a superseded preference in place. Reuse existing coverage. Put product guarantees in the relevant tests and development guide during implementation. Add a team preference only when it teaches the next owner something further.

## How Adaptive4 records a preference

1. Apply the feedback now. In [the Cortex install job](https://jobs.colony2.com/c2/jobs/C23NiGgb1DybdlrQcnRFH9r6XBKC9), a helper worked but added a prerequisite. The later correction would have changed the task to investigating how to preserve the original command. A note by itself would leave the regression unresolved.
2. After a local implementation change, choose [`remember`](../../recipes/adaptive4/activities/remember.yaml) before review when a durable lesson remains. Give the proposed future behavior in `instruction`. Use `source: assignment` for a direct request, or the submission ID from a human reply. An agent's parent assignment alone cannot establish the default.
3. C2 resumes the owner in a separate writable task with the source. The owner checks existing guidance and can leave it unchanged. C2 records any edit as a local commit and captures the isolated Git diff in `review/team-guidance.diff`. The original implementation report and attachments stay available.
4. [Review](../../recipes/adaptive4/activities/review.yaml) verifies the combined candidate and sees the guidance diff separately. Preserve the original tests and any reserved decision. Mention the new default and its location in the final recap. There is no routine “remember this?” form.
5. A later owner reads the relevant `AGENTS.md` in its checkout. The next job needs no access to the earlier conversation.

For example, the owner can return this next activity from implementation.

```yaml
next_step: {activity: remember, source: assignment}
instruction: Compare alternatives before recommending a design for nontrivial changes.
label: recording team preferences
documents: []
handoff: null
```

This is an optional secondary edit. Read-only jobs, work without a local change, already accepted results and submitted or landed changes cannot use it to create another contribution. An explicit assignment to maintain guidance can use ordinary implementation. The [queue](../../recipes/adaptive4/processes/merge-queue-prepare.yaml) and [direct merge](../../recipes/adaptive4/processes/integration.yaml) can squash local commits into one reviewed contribution.

## Future individual preferences

A later version could store scoped exceptions in the same repository. For example, one contributor might always want the full documents and another might want alternatives before any substantial design. Match the requester through a reliable identity, then apply an explicit request first, an individual preference second and the team default last. This version records shared defaults only.

[Behavior evaluations](BEHAVIOR_EVALUATIONS.md) describe how to check whether a fresh owner makes a better decision.
