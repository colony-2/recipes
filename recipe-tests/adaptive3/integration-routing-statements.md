# Adaptive3 queue routing

| Expectation | Regression | Priority | Level / dependencies |
|---|---|---|---|
| Choosing Submit checks the accepted and verified change B, without consulting the repair for change A. | `integration-routing.test.yaml` | Critical | Native integration / c2j, disposable Git |
| Choosing Recover follows change A’s recorded receiver without enqueueing B again. | `integration-routing.test.yaml` | Critical | Native integration / c2j, receiver fixture |
| If the queue cannot tell whether B was submitted or merged, the job stays open with a specific explanation and neither submits nor recovers A. | `integration-routing.test.yaml` | Critical | Native integration / c2j, disposable Git |
| Without an explicit choice, existing callers still follow the recorded queue recovery path. | `integration-routing.test.yaml`, `merge-queue-caller.test.yaml` | High | Native integration / c2j, disposable Git |
| Submit accepts the legacy base placeholder only when the successful saved check ran on the exact accepted prepared contribution. | `integration-routing.test.yaml` | Critical | Native integration / c2j, disposable Git, retained command and workspace |
| A mismatched head, base or contribution, a failed check, or missing verification evidence blocks Submit. | `integration-routing.test.yaml` | Critical | Native integration / c2j, disposable Git, retained command and workspace |
| Accepting valid legacy verification does not append or recover when the queue state is uncertain. | `integration-routing.test.yaml` | Critical | Native integration / c2j, disposable Git |
| A first explicit Submit and Submit after another change failed each enqueue the approved contribution once and return its receiver’s receipt. | `integration-routing.test.yaml` | Critical | Integration / c2j, Git |
| When a start loses its response, a later Submit for the same change preserves the uncertainty and creates no second entry. | `integration-routing.test.yaml` | Critical | Integration / c2j |
