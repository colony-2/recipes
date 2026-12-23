# Adaptive4 build process

[Build](build.yaml) defaults to [Adaptive5](recipes/adaptive5/README.md). This guide covers [Adaptive4](adaptive4.yaml) and jobs using its compatibility options. The job owner chooses the next useful activity. C2 records that choice, runs its recipe and keeps the evidence available to people following the job. An activity can involve several tasks. The owner normally resumes one conversation across them.

## A typical change

```mermaid
flowchart LR
    Start[Read assignment] --> I[Implement and test]
    Start --> D[Investigate or design]
    Start --> E[Research options]
    E -->|Explore direction| A[Align with requester]
    E -->|Direction clear| I
    E -->|Findings only requested| F
    D -->|Feedback useful| A
    D -->|Ready| I
    A -->|Explore further| E
    A -->|Build or revise| I
    A -->|Check the result| R
    I --> R[Review]
    R -->|Feedback on the result| A
    R -->|Finding| I
    R -->|Release decision due| Q[Ask about the result]
    Q -->|Revision| I
    Q -->|Authorized| M[Integrate]
    R -->|Already authorized| M
    M -->|Consumer proof needed| C[Check delivery]
    C --> F[Finish]
    M --> F
    Start -->|Complete explanation| F
```

This is one possible route. A straightforward request can go directly to implementation. A disputed requirement may need investigation or negotiation before editing. A corrective finding can change the next step at any point.

## What a checkpoint means

The owner reports the task result and the next requested activity together when the work itself supplies the evidence. C2 saves the result first. It checks the instruction against that record and starts a separate task with the selected activity’s capabilities. If an intervening process supplies new evidence, the owner receives that evidence before making a new choice. A specialist finding, a failed verification or a queued submission can all change what should happen next.

People can follow a checkpoint without replying. Use `align` when a conversation would help them understand or shape the work. Start with a short paragraph and a few concrete questions. A reader can explore the tradeoffs quickly and open the supporting work for detail. Preserve the words, scope and source of the reply. Use `ask` for specific decisions such as a reserved release. A child job can complete while its parent still owes a promised review.

Research and brainstorming normally lead to delivery. Keep the complete findings available to read. If the direction is open, use the same exchange to explore whether to look farther, examine one approach in depth or start building. Continue toward the outcome once the direction is clear. When the requester explicitly wants findings only, deliver them and stop.

The configured [build hooks](guides/BUILD_HOOKS_USER_GUIDE.md) supply cell-specific research, preparation, verification and publication. Review checks the actual candidate and outcome. Integration uses the queue by default. A merge receipt, publication result and successful consumer check each establish a different fact.

See the [activity reference](recipes/adaptive4/README.md), [design principles](guides/adaptive4/PRINCIPLES.md), [behavior evaluations](guides/adaptive4/BEHAVIOR_EVALUATIONS.md) and [native tests](recipe-tests/adaptive4/).
