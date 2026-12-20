# Adaptive4 test statements

| Priority | Level and dependencies | Files | Expected behavior |
| --- | --- | --- | --- |
| Critical | Integration, c2j | build.yaml, adaptive4.yaml, result.test.yaml | A summary-only answer preserves Markdown, verified facts and remaining gaps. It reaches the public result without another owner turn or input request. |
| Critical | Integration, c2j | owner/check.yaml, result.test.yaml | An empty recap cannot finish a job. The same owner can correct it without interrupting the requester. |
| Critical | Integration, c2j | activities/finish.yaml, result.test.yaml | Readers see selected evidence once in reading order. Private notes stay private and other exported files remain available for inspection. |
| High | Integration, c2j | owner/check.yaml, result.test.yaml | An attempt to deliver private notes returns to the owner for a public answer without another human interruption. |
| High | Integration, c2j | activities/finish.yaml, research.test.yaml, delivery.test.yaml, default-build.test.yaml | A research report, requested patch or verified outcome remains accessible from the final recap. Existing delivery receipts survive. |
| High | Integration, c2j | activities/withdraw.yaml, checkpoints.test.yaml | A withdrawal returns a recap and its original receipt without presenting incomplete work as delivered. |
| High | Unit, Python and jq | result-v1.yaml, test_contract.py | Result documents reference exported aliases. Missing, duplicate or stale entries cannot create misleading titles or dangling links. |
| High | Unit, Python and jq | result-v1.schema.json, test_contract.py | A consumer can use the Cortex request examples as fixtures for the same result contract emitted by recipes. |
| High | Integration, c2j | owner/instructions.yaml, result.test.yaml | The owner distinguishes a useful exchange about a changed prerequisite from delivering an answer when the requester asks for a direct reply. |
| Critical | Integration, c2j | activities/align.yaml, result.test.yaml | A requester can challenge the workaround through Other. The owner receives their words and can reflect the corrected expectation in the final answer after one exchange. |
| Critical | Integration, c2j and Git | build.yaml, adaptive4.yaml, default-build.test.yaml | Build runs the new owner workflow in a checkout without Adaptive3. |
| Critical | Integration, c2j and Git | owner/session.yaml, activities/implement.yaml, delivery.test.yaml | One conversation receives a writable implementation task, returns evidence and chooses review without a planning turn. |
| Critical | Integration, c2j and Git | activities/review.yaml, activities/integrate.yaml, delivery.test.yaml | Review verifies the marker and checks its report before an authorized merge and a single publication. |
| Critical | Integration, c2j and Git | activities/review.yaml, delivery.test.yaml | Failed verification returns diagnostics to the owner and prevents landing. |
| Critical | Integration, c2j and Git | owner/check.yaml, delivery.test.yaml | A reserved decision survives an assignment grant. An unauthorized candidate can be returned as a verified patch. |
| High | Integration, c2j | activities/investigate.yaml, activities/generate-questions.yaml, activities/align.yaml, interview.test.yaml | The owner can group material choices in one interview, use the answers and finish without a second scope interruption. |
| High | Unit, Python and PyYAML | dispatch.yaml, owner/activities.yaml, test_contract.py | Each advertised activity selects a concrete recipe. Invalid combinations and obsolete routing fields are rejected. |
| Critical | Unit, Python | adaptive4.yaml, recipes/adaptive4/, test_contract.py | All local includes and remote workers remain available when the previous generation is removed. |
| High | Integration, c2j | processes/advice.yaml, consultation.test.yaml | A receiving cell can recommend existing behavior, decline change, ask another owner, or negotiate an assignment before starting delivery. |
| High | Integration, c2j | processes/check-delivery.yaml, delivery-checkpoint.test.yaml | Starting a consumer job replaces a proposed finish with a pending result. |
| Critical | Integration, c2j and Git | activities/integrate.yaml, delivery.test.yaml | Retrying publication after failure reuses the authorization and avoids a second merge. |
| High | Integration, c2j | activities/design.yaml, owner/work.yaml, checkpoints.test.yaml | Missing evidence or a required specialist finding invalidates the proposed next activity and returns the reason to the owner. |
| High | Integration, c2j | activities/review-design.yaml, checkpoints.test.yaml | The required plan decision covers the assessed overview, design and test statements before implementation. |
| Critical | Unit, Python and Git | merge-queue/, test_merge_queue.py | The queue verifies changed assemblies, preserves accepted contributions and reconciles interrupted landings with the recorded receiver. |
| Critical | Integration, c2j | activities/research.yaml, activities/align.yaml, research.test.yaml | A readable comparison accompanies one short exchange. The chosen direction reaches implementation without an extra permission question. |
| High | Integration, c2j | owner/work.yaml, research.test.yaml | Explicit research-only work returns the report without forcing questions or edits. Missing research invalidates a proposed finish. |
| High | Integration, c2j | activities/generate-questions.yaml, processes/askme-navigate.yaml, interview.test.yaml | Readers see the introduction, selected questions in order and the public report. Private source notes and unselected questions stay out of the form. |
| Critical | Unit, Python and jq | activities/align.yaml, processes/exchange-form.yaml, test_contract.py | Stale, repeated or ambiguous choices never reach readers. Expressing preferences leaves release authority and outstanding holds unchanged. |
| High | Integration, c2j | activities/align.yaml, owner/check.yaml, research.test.yaml | Private notes cannot be shared accidentally. A reader can respond to the report in their own words without a forced choice. |
| High | Unit, Python and jq | loop.yaml, processes/askme-navigate.yaml, test_contract.py | An untouched question stays skipped. A partial reply preserves answered choices, opens no unsupported branch and cannot be replayed. |
| High | Unit, Python and jq | owner/work.yaml, test_contract.py | Fresh findings retire stale question suggestions while keeping prior answers and existing delivery decisions. |
| Critical | Integration, c2j and Node | processes/present.yaml, interview.test.yaml, research.test.yaml, check_cortex.mjs | Cortex recognizes generated and owner-written questions with supporting reports. Open comments still allow files. Upload-enabled forms use the standard view. |
| Critical | Integration, c2j and Git | owner/decide.yaml, delivery.test.yaml | One delivery decision binds the verified result. A reply asking for changes cannot authorize merge, even when the comment says yes. |
| High | Unit, Python and jq | owner/activities.yaml, owner/decide.yaml, test_contract.py | Owners choose effects. The framework selects the corresponding form and rejects obsolete interview and presentation selectors. |
| High | Unit, Python and jq | owner/decide.yaml, test_contract.py | A release reservation supersedes earlier plan permission. After a failed consumer check the owner sees how to investigate without resubmitting. |
| High | Integration, c2j | processes/check-delivery.yaml, checkpoints.test.yaml | The owner can request a read-only investigation immediately when a consumer check fails. |
| High | Integration, c2j | activities/generate-questions.yaml, processes/askme.yaml, interview.test.yaml | A missing key stops generation before provider contact. Provider errors stay private. The owner can present questions directly without another provider attempt. |
| High | Integration, c2j, HTTPS stub | processes/askme.yaml, askme-provider.live.yaml, check_askme.sh | The pinned generator uses the tenant's compatible Chat Completions endpoint, model and synthetic secret to produce selectable questions. |
| High | Integration, c2j and Git | activities/review.yaml, processes/prompts/validate.yaml, delivery.test.yaml | Owner and independent review check the current producer against the consumer, including recovered changes and unexpected fallback behavior. |
