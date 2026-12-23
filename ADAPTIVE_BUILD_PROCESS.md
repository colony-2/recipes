# Adaptive5 build process

[Build](build.yaml) runs [Adaptive5](recipes/adaptive5/README.md). The owner
works in discrete tasks. The recipe records the result of each task, carries
the session to the next one and handles human input, child jobs and delivery.

```mermaid
flowchart TD
    T[Triage] -->|Question| A[Answer review]
    T -->|Explore| B[Brainstorm]
    T -->|Clarify| I[Interview]
    T -->|Plan| P[Plan]
    I --> P
    B -->|Make actionable| P
    P --> Q[AskMe alignment]
    Q -->|Revise| P
    Q -->|Aligned| W[Implement and test]
    T -->|Simple| W
    W -->|Dependency| N[Negotiate with receiving owner]
    N -->|Agreed| C[Child starts at plan]
    C -->|Blocking result| W
    W --> R[Cleanup and independent review]
    R -->|Address concerns| R
    R --> V[Rebase and verify]
    V -->|Repair| W
    V --> S[Summarize]
    S --> M[Merge queue and publication]
    M -->|Changes requested| W
    M -->|Delivered| D[Result]
    A -->|Done| D
    B -->|Done| D
```

The [workflow guide](recipes/adaptive5/README.md) explains review checkpoints,
retry limits, evidence and upgrades. [Behavior checks](recipe-tests/adaptive5/statements.md)
describe the supported paths. Older jobs keep their pinned recipes. Adaptive4
jobs can [switch to Adaptive5](recipes/adaptive5/README.md#upgrading-a-running-job)
when their delivery state permits a handoff.
