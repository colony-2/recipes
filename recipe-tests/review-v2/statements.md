# Structured review contract

These checks cover the [review form builder](../../guides/REVIEW_V2.md).
For owner decisions and question flow see [Adaptive5](../adaptive5/statements.md).
The shared contract vectors also support independent consumer validation.

| ID | Priority | Kind | Dependencies | Filenames | Expectation |
| --- | --- | --- | --- | --- | --- |
| V01 | Critical | Integration | c2j | `recipes/review-v2.yaml`, `recipe-tests/review-v2/forms.test.yaml` | Generated forms open structured reviews with complete request and response schemas and no ordinary fields or native review kind. |
| V02 | Critical | Integration | c2j | `recipes/review-v2.yaml`, `recipe-tests/review-v2/forms.test.yaml` | New forms use final direction rules; legacy, mixed, partial, null and forbidden-with-uploads declarations fail before opening input. |
| V03 | High | Unit | Python | `recipes/review-v2.py`, `recipe-tests/review-v2/test_contract.py` | Duplicate identifiers and metadata naming unattached documents are rejected; valid original references retain producer coordinates. |
| V04 | High | Unit | Python | `recipes/review-v2.py`, `recipe-tests/review-v2/test_contract.py` | Generic text, choice, boolean and number settings accept valid declarations and reject incompatible controls, unsupported keywords and contradictory bounds. |
| V05 | High | Unit | Python | `recipes/review-v2.py`, `recipe-tests/review-v2/test_contract.py` | Choice validation distinguishes false, zero, null and strings, rejects numerically duplicate choices, and counts string lengths by Unicode code points. |
| V06 | High | Unit | Python | `recipes/review-v2.py`, `recipe-tests/review-v2/test_contract.py` | Declared nullable resets succeed; incomplete reset pairs and invalid current or default values fail without filling response defaults. |
| V07 | High | Unit | Python | `recipes/review-v2.py`, `recipe-tests/review-v2/contract-vectors.json` | Portable patterns accept supported Unicode search cases and reject unsupported syntax, leading-zero repeat bounds and excessive repeats. |
| V08 | Critical | Integration | c2j native structured submission | `recipes/review-v2.yaml`, `recipe-tests/review-v2/native.test.yaml` | A direction configured to forbid feedback accepts empty text and rejects nonempty text, whitespace and uploads. |
| V09 | Critical | Integration | c2j native structured submission | `recipes/review-v2.yaml`, `recipe-tests/review-v2/native.test.yaml` | Required contributions reject every declared whitespace-only case, including U+FEFF; meaningful Unicode text succeeds and remains byte-for-byte unchanged. |
| V10 | Critical | Integration | c2j, artifact storage | `recipes/review-v2.yaml` | Required contributions accept permitted upload-only responses; settings, originals and earlier discussion never satisfy the new contribution requirement. |
| V11 | Critical | Integration | c2j native structured submission | `recipes/review-v2.yaml`, `recipe-tests/review-v2/native.test.yaml` | Missing contribution fields, unknown properties, undeclared or inapplicable settings and incorrectly typed edits fail; valid sparse edits preserve omitted values. |
| V12 | High | Integration | c2j, published Cortex validators | `recipe-tests/review-v2/contract-vectors.json` | Producer and consumer agree on identical declaration, contribution, whitespace, scalar, reset, Unicode-length and portable-pattern vectors. |
| V26 | High | Integration | c2j | `recipe-tests/review-v2/forms.test.yaml`, `recipe-tests/review-v2/forms.yaml` | An unfamiliar fixture setting changes fixture output; omission preserves its value, applicable sparse edits work, and declared reset restores its default. |

## Run the local checks

```sh
python3 -B -m unittest discover -s recipe-tests/review-v2
c2j test validate --directory recipe-tests/review-v2
c2j test run --directory recipe-tests/review-v2
```

Cortex owns consumer rendering and browser checks. Local producer tests
cannot establish that a deployed client renders or submits every case.
