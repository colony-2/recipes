# AskMe with Adaptive4

Align runs AskMe automatically. The owner writes a short introduction, names the outcome and selects the material to share. Cortex shows the first relevant question and lets the reader open supporting files. It follows dependencies without another owner turn. One submission returns all applicable answers and comments. Saving a document or returning a final answer never opens a review by itself.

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

For capacity planning, Adaptive4 asks for eight candidate questions with a maximum of 16 questions and 24 provider requests per generation. These limits cover all branches. The reader sees only questions reachable through their answers.

**Data sent to the provider** includes the assignment, introduction, owner focus, selected public Markdown, prior decisions and submitted preferences. Keep secrets out of these fields. Private alignment files stay out of the exchange.

## Check a job

1. Inspect `align` and its `askme/generate` task. A successful call produces a packet. An empty packet or a budget stop can be a valid outcome. Inspect the question count, stop reason and audit status.
2. A missing-secret diagnostic means the job could not obtain `ask_api_key`. Check both the tenant secret and its availability to this execution. For other failures check the configured model, base URL, worker trust, credentials and JSON response contract. Never paste the key into a prompt or a report.
3. Missing credentials, a provider failure or an unusable packet invoke the fallback in the same exchange. The owner can supply up to three fallback questions. An empty list accepts open comments and attachments. The diagnostic stays with the owner.
4. Verify that the request carries `question_dependencies`. Each prerequisite names an earlier choice and its value. Other and Skip never activate a branch. Going back removes unreachable answers. New owners do not select IDs. Older saved activities can still be dispatched.

## Reproduce the checks

From the Recipes root, run the [provider test](../../recipe-tests/adaptive4/askme-provider.live.yaml) with a local AskMe checkout containing the pinned commit. It runs the real generator against the upstream HTTPS fixture on localhost port 8443 with synthetic documents and credentials. It needs OpenSSL, Git, Python and a working c2j test environment. Set `SSL_CERT_FILE` if the system CA bundle is outside `/etc/ssl/certs/ca-certificates.crt`.

```sh
bash recipe-tests/adaptive4/check_askme.sh /path/to/askme --out-dir /tmp/a4-provider
```

To verify the actual forms against the receiving client, use Node with TypeScript stripping and a trusted local Cortex checkout. Choose the revision being deployed. The revision must support question dependencies.

```sh
c2j test run --file recipe-tests/adaptive4/interview.test.yaml --out-dir /tmp/a4-generated
c2j test run --file recipe-tests/adaptive4/research.test.yaml --out-dir /tmp/a4-authored
node recipe-tests/adaptive4/check_cortex.mjs /path/to/cortex \
  HEAD \
  /tmp/a4-generated/summary.json /tmp/a4-authored/summary.json /tmp/a4-provider/summary.json
```

The check executes the consumer's review parser and board matcher on the actual c2j requests. It also enables reply uploads on a copy to verify fallback. These checks exercise transport, routing and form compatibility. Assess model quality and the reader's experience separately using the [behavior probes](BEHAVIOR_EVALUATIONS.md).
