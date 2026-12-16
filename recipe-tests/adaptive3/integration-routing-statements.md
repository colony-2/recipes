# Adaptive3 queue routing

| Expectation | Regression | Priority | Level / dependencies |
|---|---|---|---|
| Choosing Submit checks the accepted and verified change B, without consulting the repair for change A. | `integration-routing.test.yaml` | Critical | Native integration / c2j, disposable Git |
| Choosing Recover follows change A’s recorded receiver without enqueueing B again. | `integration-routing.test.yaml` | Critical | Native integration / c2j, receiver fixture |
| If the queue cannot tell whether B was submitted or merged, the job stays open with a specific explanation and neither submits nor recovers A. | `integration-routing.test.yaml` | Critical | Native integration / c2j, disposable Git |
| Without an explicit choice, existing callers still follow the recorded queue recovery path. | `integration-routing.test.yaml`, `merge-queue-caller.test.yaml` | High | Native integration / c2j, disposable Git |
