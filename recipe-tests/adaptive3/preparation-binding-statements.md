# Preparation and native Plan

| Importance | Level / dependencies | Files | Expectation |
| --- | --- | --- | --- |
| Critical | Integration / c2j, Python, cmark, Pillow | `preparation-binding.test.yaml`, `preparation-evidence.yaml`, `review-links.yaml` | Preparation and Plan resolve the linked report and its sibling transcript from the authorized producer, without attaching either document. |
| Critical | Integration / c2j, Python, cmark, Pillow | `preparation-binding.test.yaml`, `preparation-evidence.yaml`, `review-links.yaml` | A same-named transcript from another producer cannot stand in for the authorized sibling, even when both names appear in the job's documents. |
| Critical | Integration / c2j native review, Python, cmark, Pillow | `preparation-binding.test.yaml`, `dispatch.yaml`, `delegate-present.yaml` | A scope reply grants no Plan approval. Review before Complete approves exactly the three assessed attachments, the overview, and each assessed reading detail. |
| Critical | Integration / c2j native review, Python, cmark, Pillow | `preparation-binding.test.yaml`, `dispatch-check.yaml` | Plan approval leaves both verified candidates waiting for their own merge approvals. |
| High | Integration / c2j, Git, Python | `publication-ref.test.yaml`, `validate.yaml` | Captured advice and delivery load the workflow and continue to honor the captured publication settings. |
