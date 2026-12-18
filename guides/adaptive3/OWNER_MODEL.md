# One owner for an Adaptive3 job

**Design decision, December 18, 2026.** Change Adaptive3 in place. Give one session responsibility for understanding the request, doing the work, talking to the requester and deciding what happens next. Seek an independent judgment where the participants have different responsibilities or a consequential mistake could escape ordinary checks. Use Git revisions for comparison. The [implementation plan](PLAN_OWNER_MODEL.md) covers the change and the checks that accompany it.

## Why we reached this decision

The Infra coordinator was asked to deploy a Tailscale node. Its [deployment child](https://jobs.colony2.com/c2/jobs/1FTcI78DoJTylGWbZyOT3coodXd) owed the first VM and reserved IP, with enrollment and route advertisement left to the parent. Across the 15 jobs in this family, the requester submitted 25 replies. The deployment child used 64 actions, including 20 attempts to present something and 12 assessments. It never attempted integration during that allowance. [Audit and chapter links](../audits/2026-12-18/infra-deployment/audit.md) · [Job inventory](../audits/2026-12-18/infra-deployment/inventory.md)

Three decisions explain more than the counts.

1. **A proposal acquired the authority of a requirement.** The parent required a credential grant for one exact revision. Infra's [runbook](https://github.com/colony-2/infra/blob/9ab266cf87376d4380bd464ef76ab905c3773487/docs/deploy-hook.md#L85-L94) also allows continuous deployment under explicitly trusted candidate code. The requester chose existing access. The delegate quoted that correction to the author. Later a fresh progress reviewer received the original condition without the correction and put it back in the renewal message.
2. **A local limitation became a request for human work.** An ordinary worker received 403s. The credential belongs to the post-merge publisher. The inactive hook exits before using it. Infra could review and land a change that adds read-only checks to Publish, inspect the result and decide what remained. Instead the job asked the requester to identify operators. The publisher's actual access was still untested.
3. **A proposed solution displaced the goal.** A plan for those checks called for editing the shared Verify script. Recipes really does reject combining that edit with publisher files. Eight jobs pursued separate wiring, then Recipes offered to change the rule. Neither side established why the deployment needed the shared script change. When the requester cancelled that work, the delegate also ruled out the publisher route the requester wanted.

The third mistake happened within the continuing delegate session. The first reappeared across a fresh session. Together they point to two changes we need at once. Keep the person doing the work close to the decisions, and keep the decisions recoverable outside the conversation.

## How the prompts contributed

The [launcher](https://github.com/colony-2/c2ops/blob/67846f00649838e0f5a4c6155680be17c7cef160/codex/pkg/codex/command.go) supplies initial developer instructions and passes the recipe's prompt as the task. At the [job's revision](https://github.com/colony-2/recipes/blob/37f606fcde7f7f931175ea674f11da0dea73f169/recipes/adaptive3/deliver.yaml#L30-L35), an agent's proposed assignment could become the opening request to a child. A human reply could be appended separately. The receiver had to infer which parts expressed a human decision.

A plausible explanation is that an author follows an imperative from the delegate, a reviewer checks the resulting plan, and the delegate treats the review as independent confirmation. All three may be relying on one unsupported assumption. The receipts establish what was sent and what happened next. They cannot establish what Codex was trained to assume about the speaker.

Recent [delegate guidance](https://github.com/colony-2/recipes/blob/50eeb82497d1b069c21ece8494a99972360b0ea1/recipes/adaptive3/delegate.yaml#L138) already tells it to pursue the outcome through an owning cell or publisher. The remaining architectural question is why we repeatedly ask one session to turn another session's reasoning into orders when both need to understand the same decision.

## Where separate perspectives earn their cost

| Work | Design |
| --- | --- |
| Investigate, plan, implement, repair, explain and decide | One owner follows the evidence and handles the human conversation. The current operation determines what it may do. |
| Coordinate several deliverables | The parent owns the whole outcome. Each child owns a bounded result, such as a separately reviewed landing or publication. The parent acts on the result. |
| Consult or negotiate with another cell | The receiver represents its own cell and judges the need independently. The requester decides whether the offered behavior solves its problem. |
| Check a consequential risk | An independent reviewer gets the current commitments and primary evidence. It can identify defects and challenge assumptions, including the author's choice of proof. |

Here **owner** describes the session's instructions and responsibility. We need no persistent agent identity. Normally one job keeps one owner conversation. If that conversation cannot resume, a new session gets the same owner instructions and reconstructs the assignment from saved work. Another cell's representative or an independent reviewer gets different instructions and a separate conversation.

The rule for a receiving cell is to **prefer existing behavior unless there is a good reason to change it**. Ask what the caller needs, what already works, and what ongoing cost a change would introduce. A reproducible defect is good reason to repair an existing promise. A valuable new capability can justify a new promise. A confident request for a particular design establishes neither.

For example, Recipes could have answered Infra this way.

> The publisher and its private tests can land together. The combined edit to the shared Verify script is what the rule blocks. Can you run the focused tests on the candidate alongside configured Verify? If those tests must run inside the shared script, show me what requires that and we'll revisit the constraint.

That answer helps the requester make progress while leaving the receiving cell free to change its mind when evidence warrants it.

## What the research supports

[Google Research's controlled comparison](https://research.google/blog/towards-a-science-of-scaling-agent-systems-when-and-why-agent-systems-work/) found that the gains from multiple agents depended heavily on how independently the work could proceed. The tested teams did worse on sequential planning. [OpenAI's guidance](https://developers.openai.com/api/docs/guides/agents-api/multi-agent) also favors keeping dependent steps together. A [coding study](https://arxiv.org/abs/2611.33893) found some benefits from parallel work, especially on harder tasks, at higher cost. [Multi-turn research](https://arxiv.org/abs/2505.06120) cautions that one continuing conversation can also persist in an early mistake.

These results motivate the design. None measures C2. Our practical test is whether the owner carries a correction through to the next operation, finishes the promised work and still catches defects that matter. We will change the default directly and use earlier Git revisions to investigate regressions. This trades away the ability to attribute every improvement to one isolated change.
