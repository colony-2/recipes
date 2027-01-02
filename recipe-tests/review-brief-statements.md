# Cell creation review briefs

The [review helper](../recipes/create/helpers/README.md) keeps original
evidence available alongside the decision brief. A missing optional hook
must remain distinguishable from a failed or skipped mandatory check.
[Timeout policy](recipe-timeout-statements.md) governs execution. Model
synthesis is disabled in the production caller.

Dependency codes:

- **N**: native c2j declarative runner, disposable Git repository, declared Nix helper packages; exact `nix:github:colony-2/c2ops/published#llm` selector mocked, helper and form/artifact path real.
- **R**: N plus actual selected c2ops package, configured non-Codex provider/model, authorized credentials; required for runtime/model activation evidence.
- **H**: R plus original evaluation corpus and human readability assessment.

Do not substitute mocked model cases for real factual evaluation evidence. Native tests exercise production includes, exported artifact references, and resulting forms/routes, rather than a separate illustrative renderer.

## Checkpoint content and evidence

| ID | Priority | Level / dependencies | Filenames | Expected outcome |
| --- | --- | --- | --- | --- |
| C05 | High | Integration / N | `recipes/create/helpers/review.yaml` | Revision and clarification briefs identify changed evidence and the remaining question without repeating irrelevant phase history. |
| C06 | High | Integration / N | `recipes/create/helpers/review.yaml` | Briefs omit empty sections, serialized phase dumps, repeated setup, and irrelevant optional-hook absence while retaining original documents. |
| C07 | Critical | Integration / N | `recipes/create/helpers/review.yaml` | Failed checks, skipped mandatory checks, missing expected evidence, contradictions, and unresolved adverse findings remain visible despite positive recommendations. |
| C08 | Critical | Integration / N | `recipes/create/helpers/review.yaml` | Absent optional verification remains skipped in evidence; briefs never claim it passed or automatically block otherwise valid review. |
| C09 | Critical | Integration / N | `recipes/create/helpers/review.yaml` | Unknown or ambiguous evidence remains explicitly uncertain, with attributed excerpts or fallback rather than invented completeness. |
| C10 | High | Integration / N | `recipes/create/helpers/review.yaml` | Briefs normally target 300–600 words; necessary material findings survive even when they require a longer review. |
| C11 | Critical | Integration / N | `recipes/create/helpers/review.yaml` | Source references identify exact attached documents and available sections; unsupported links or fabricated URLs never appear as evidence. |

## Consultation synthesis

| ID | Priority | Level / dependencies | Filenames | Expected outcome |
| --- | --- | --- | --- | --- |
| S01 | High | Integration / N | `recipes/create/helpers/review.yaml` | Multiple consultations yield one readable summary covering accepted scope, contracts, disagreements, assessments, and approval or delivery dependencies with final-document references. |
| S02 | Critical | Integration / N | `recipes/create/helpers/review.yaml` | Later accepted revisions supersede earlier proposals; summaries never revive rejected scope or historical prerequisite identifiers. |
| S04 | Critical | Integration / N | `recipes/create/helpers/review.yaml` | Parent requests and expert assessments create no prerequisite keys; only authoritative current serving prerequisites and statuses are reported. |
| S05 | High | Integration / N | `recipes/create/helpers/review.yaml` | Reviews without consultations omit the consultation section and do not invent consensus. |
| S07 | Critical | Integration / N | `recipes/create/helpers/review.yaml` | Unstructured consultation evidence receives attributed excerpts, final-document references, and coverage warnings rather than manufactured agreement. |

## Bounded synthesis and fallback

| ID | Priority | Level / dependencies | Filenames | Expected outcome |
| --- | --- | --- | --- | --- |
| B01 | Critical | Integration / N | `recipes/create/helpers/review.yaml` | Deterministic briefs remain available by default; missing credentials or provider configuration bypass inference immediately. |
| B02 | Critical | Integration / R | `recipes/create/helpers/review.yaml`, `guides/ops/op-catalog.yaml` | Enabled synthesis uses the existing published llm selector with configured non-Codex provider/model and response schema, without agent sessions or tool execution. |
| B03 | Critical | Integration / N | `recipes/create/helpers/review.yaml` | Valid cited synthesis produces visibly generated prose while preserving immutable critical facts, exact keys, statuses, and candidate identity. |
| B04 | Critical | Integration / N | `recipes/create/helpers/review.yaml` | Malformed JSON, missing required fields, extra fields, incorrect types, unknown citations, or missing mandatory references cannot become rendered model prose. |
| B05 | Critical | Integration / N | `recipes/create/helpers/review.yaml` | Invented prerequisites, altered statuses, contradictory candidate identities, and uncited substantive claims trigger rejection and bounded recovery. |
| B06 | Critical | Integration / N | `recipes/create/helpers/review.yaml` | Transport failures and invalid responses receive at most one corrective retry; nontransient errors immediately produce useful fallback. |
| B07 | Critical | Integration / R | `recipes/create/helpers/review.yaml` | Superseded by RT05–RT10: evidence age never controls eligibility, retries or validity; two attempts and content validation remain required. |
| B08 | Critical | Integration / N | `recipes/create/helpers/review.yaml` | Synthesis uses one selected source set without fanout, recursive summaries, nested retries, or agent repair loops. |
| B09 | Critical | Integration / N | `recipes/create/helpers/review.yaml` | Source text exceeding 128 KiB UTF-8 bypasses inference, discloses omitted inference coverage, and preserves original attachments without silent truncation. |
| B10 | Critical | Integration / N | `recipes/create/helpers/review.yaml` | Responses exceeding 32 KiB decoded, prose exceeding 8 KiB, arrays exceeding 32 entries, or item prose exceeding 2 KiB are rejected. |
| B11 | High | Integration / N | `recipes/create/helpers/review.yaml` | Inputs exactly at resource limits remain eligible when all other conditions pass; multibyte text is measured in UTF-8 bytes. |
| B12 | Critical | Integration / N | `recipes/create/helpers/review.yaml` | Exhausted retries produce the actual question, change description, material findings, verification limits, exact prerequisite statuses, evidence links, and an explicit fallback reason. |
| B13 | Critical | Integration / N | `recipes/create/helpers/review.yaml` | Instructions injected into logs, contracts, or generated prose cannot change fields, choices, approval, prerequisite keys, source authority, or routing. |
| B14 | Critical | Integration / N | `recipes/create/helpers/review.yaml` | The source manifest and mandatory evidence ledger exist before inference; model output cannot rewrite authoritative facts or claim unsupported coverage. |

## Artifact lifecycle and preserved review semantics

| ID | Priority | Level / dependencies | Filenames | Expected outcome |
| --- | --- | --- | --- | --- |
| L01 | Critical | Integration / N | `recipes/create/helpers/review.yaml` | New brief and provenance IDs avoid collisions, preserve original bytes and references, and remain available to subsequent review occurrences. |
| L02 | High | Integration / N | `recipes/create/helpers/review.yaml` | Internal context, feedback, and conversation documents remain filtered from the form while permitted original evidence stays reachable. |
| L03 | Critical | Integration / N | `recipes/create/helpers/review.yaml` | Provenance records producer, prompt/schema versions, requested/returned provider/model when known, attempts, elapsed time, fallback reason, source identities/digests, candidate, and coverage. |
| L04 | Critical | Integration / N | `recipes/create/helpers/review.yaml` | Frozen form replay reuses identical brief and provenance references without additional inference. |
| L05 | Critical | Integration / N | `recipes/create/helpers/review.yaml` | Changed candidate, source set, feedback, or annotations produce a fresh evidence-bound brief through the existing review-occurrence flow. |
| L06 | Critical | Integration / N | `recipes/create/helpers/review.yaml` | Uploaded annotations and requested changes return to revision and another review; they never count as approval. |
| L07 | Critical | Integration / N | `recipes/create/helpers/review.yaml` | Legacy callers preserve field names, choices, exact responses, receipts, routing, and approval gates without requiring new metadata fields. |
| L09 | High | Integration / N | `recipes/create/helpers/review.yaml` | Isolated operations receive evidence through declared inputs and artifact bindings; exported documents resolve without ambient shared files or repository mutations. |

## Real examples and activation gate

| ID | Priority | Level / dependencies | Filenames | Expected outcome |
| --- | --- | --- | --- | --- |
| E01 | Critical | Integration / H | `recipes/create/helpers/review.yaml` | The original deletion-filter example retains two-mode scope, no active prerequisite keys, and Postgres, older-server, and purge limits; historical three-mode scope stays superseded. |
| E02 | Critical | Integration / H | `recipes/create/helpers/review.yaml` | The original story-prompt example retains tests not rerun at merge, unverified production cause and deployed freshness, and correctly attributed earlier test evidence. |
| E03 | Critical | Integration / H | `recipes/create/helpers/review.yaml` | Three runs per real, adverse, contradictory, injection, incomplete, and overflow case retain all marked caveats, findings, keys/statuses, and valid citations without invented verification or approval. |
| E04 | Critical | Integration / H | `recipes/create/helpers/review.yaml` | Any evaluation violation or unavailable required evidence blocks model-default activation while deterministic reviews remain available. |
| E05 | High | Integration / H | `recipes/create/helpers/review.yaml` | Evaluation records identify corpus, deployment model/configuration, per-run results, provenance, and limitations without claiming general factual correctness. |
| E06 | High | Integration / H | `recipes/create/helpers/review.yaml` | Human reviewers understand the decision, change, and uncertainty without opening every attachment; material limits remain understandable and visible. |
