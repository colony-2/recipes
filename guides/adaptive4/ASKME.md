# AskMe with Adaptive4

The owner can write questions directly in `align`. Only `generate_questions` uses AskMe. It returns private suggestions. The owner decides whether to show any of them and writes the introduction for the selected questions. Neither saving a document nor opening a question board requires an AskMe provider.

## Configure a compatible gateway

Set these **tenant configuration** keys for the job. Substitute the actual HTTPS base and the model identifier served by that gateway.

```yaml
ask_api_base_url: https://gateway.example.com/v1
ask_model: your-served-model
ask_cache_mode: implicit
```

Store the gateway token separately as the **tenant secret** `ask_api_key` and make it available to the job running the operation. Store only the token. AskMe adds the Bearer prefix. The [recipe](../../recipes/adaptive4/processes/askme.yaml) reads `context.secrets.ask_api_key` directly. Configuring the owner’s Codex credentials does not supply it.

| Setting | Behavior of the pinned operation |
| --- | --- |
| `ask_api_base_url` | Routes requests. Omission sends them to `https://api.openai.com/v1`. Include the gateway's path prefix and omit `/chat/completions`, credentials, query parameters and fragments. |
| `ask_model` | Required. The model ID must start with a letter or digit and use up to 128 letters, digits or `._:/-` characters. A URL is invalid. |
| `ask_cache_mode` | Optional. The default `auto` uses implicit caching for custom URLs. `implicit` omits provider-specific cache fields. |
| `ask_provider` | Optional metrics label. Defaults to `openai_compatible` on a custom URL. Setting the label alone leaves routing unchanged. |

The [pinned AskMe adapter](https://github.com/colony-2/askme/blob/4c33130f7f2eefc5ffa2e31a1ebd05266eff085e/ops/question-set/main.py#L61-L122) sends an HTTPS POST to the base plus `/chat/completions` using Bearer authentication. The model must accept `messages` and [JSON mode](https://developers.openai.com/api/docs/guides/structured-outputs#json-mode) (`response_format: {"type":"json_object"}`) and return a JSON string in `choices[0].message.content`. A Responses-only endpoint will fail. AskMe validates the generated content and may make several calls for exploration, audit and repair.

Use a worker with Python 3.11 or later on Unix, support for staged `x-c2j-artifact-file` inputs and a trusted HTTPS route to the provider. No separate AskMe service is required. See the [operation contract](https://github.com/colony-2/askme/blob/4c33130f7f2eefc5ffa2e31a1ebd05266eff085e/ops/question-set/README.md).

For capacity planning, Adaptive4 asks for eight candidate questions with a maximum of 16 questions and 24 provider requests per generation. The owner typically selects one to three questions for a single human exchange.

**Data sent to the provider** includes the assignment, the owner's focus, selected Markdown and prior submitted AskMe preferences when present. Private working notes selected for generation can reach the provider even when the reader never sees them. Choose appropriate source material and gateway access.

## Check a job

1. Inspect `generate_questions` and its `askme/generate` task. A successful call produces a packet. An empty packet or a budget stop can be a valid outcome. Inspect the question count, stop reason and audit status.
2. A missing-secret diagnostic means the job could not obtain `ask_api_key`. Check both the tenant secret and its availability to this execution. For other failures check the configured model, base URL, worker trust, credentials and JSON response contract. Never paste the key into a prompt or a report.
3. A failed provider call sends no form. The next decision omits generation so the owner can proceed with the intended work or write questions directly in `align`. A later decision can use the generator again. An invalid source file can be corrected before any provider call.
4. Inspect `align` separately. One to eight questions use the Cortex question board with optional comments and supporting documents. The reader can upload an annotated copy in an open feedback exchange (`questions: []`). A reply upload option on a question form causes Cortex to show the standard form.

## Reproduce the checks

From the Recipes root, run the [provider test](../../recipe-tests/adaptive4/askme-provider.live.yaml) with a local AskMe checkout containing the pinned commit. It runs the real generator against the upstream HTTPS fixture on localhost port 8443 with synthetic documents and credentials. It needs OpenSSL, Git, Python and a working c2j test environment. Set `SSL_CERT_FILE` if the system CA bundle is outside `/etc/ssl/certs/ca-certificates.crt`.

```sh
bash recipe-tests/adaptive4/check_askme.sh /path/to/askme --out-dir /tmp/a4-provider
```

To verify the actual forms against the receiving client, use Node with TypeScript stripping and a trusted local Cortex checkout. Choose the revision being deployed. The example uses the commit from job `C23Nhu04TqCjfTEO56vnP3yKkScO1`.

```sh
c2j test run --file recipe-tests/adaptive4/interview.test.yaml --out-dir /tmp/a4-generated
c2j test run --file recipe-tests/adaptive4/research.test.yaml --out-dir /tmp/a4-authored
node recipe-tests/adaptive4/check_cortex.mjs /path/to/cortex \
  cb78fc93860a2bd70acaeb7648da332465c3bdcb \
  /tmp/a4-generated/summary.json /tmp/a4-authored/summary.json /tmp/a4-provider/summary.json
```

The check executes the consumer's review parser and board matcher on the actual c2j requests. It also enables reply uploads on a copy to verify fallback. These checks exercise transport, routing and form compatibility. Assess model quality and the reader's experience separately using the [behavior probes](BEHAVIOR_EVALUATIONS.md).
