# Explaining automated work in a job thread

Someone returning to a job should be able to tell what happened since their
last message, who made a recommendation and what needs their attention.
The review should make sense on its own. The thread should let them check
the account without reading every operation.

## What authors can do today

Use `desc` for a short description of a logical activity. Put it on the
call site when the same operation serves several purposes. In
[Adaptive5](../recipes/adaptive5/adaptive5.yaml), both evaluating independent
feedback and preparing the final summary call the same session helper.
Each has its own description. A helper that copies documents needs none.

Keep the decision in the existing review and the outcome in the job result.
Use receipts for facts such as job launches. Ask the owner to explain what
changed, why it matters and what they recommend. Preserve the person's
submitted text separately from the recipe's automatic instructions.

The [pinned c2j](../.c2j-version) accepts `desc` on
[recipe nodes](https://github.com/colony-2/c2j/blob/1fcfaae8cbe9437e130f0b3b21564c389aea88be/pkg/recipe/node.go#L350-L357).
Its [story recorder](https://github.com/colony-2/c2j/blob/1fcfaae8cbe9437e130f0b3b21564c389aea88be/pkg/story/live/recorder.go#L1138-L1144)
builds titles from identifiers. Cortex reads input history for the conversation.
Adding a description alone will not add a message there. Avoid `status` for
this purpose because it can create additional execution chapters.

## Proposed c2j contract

Start with one optional presentation annotation on an operation, include
or composite activity. The following YAML illustrates a proposal. Only
`desc` is available today.

```yaml
review:
  desc: Independently review the changes
  presentation:
    surface: activity
    role: reviewer
    body: ${{ outputs.public_summary }}
```

| Field | Meaning |
| --- | --- |
| `desc` | Short action suitable for both running and completed work. c2j supplies the actual status. |
| `surface` | Default to expandable `activity`. Choose `thread` for a material event such as starting an agreed child job. Unannotated plumbing stays in the trace. |
| `role` | Optional context such as owner or reviewer. Runtime evidence supplies the actor kind, cell and actual identity. A recipe cannot impersonate a human. |
| `body` | Optional short public text evaluated from the completed activity's explicitly selected result. Omit it when the action and status suffice. |

Use a named, deliberately public output for the example above. Today's
internal reviewer response may contain private details. Never default to
publishing prompts, review notes, logs, environment variables or the whole
result. Surface is a display preference. Access checks still apply.
Use the existing document mechanism for attachments.

Let the recipe decide how to summarize. A child launch can use a factual
template backed by the returned job ID. An owner can explain a judgment in
an existing turn. Only add a separate summarization step when several results
really need synthesis. Rendering a page should never run an agent.

## What the reader should see

| Source | Example | Placement |
| --- | --- | --- |
| You | Start the agreed Client work. | Existing submitted message |
| C2 | Started the Client job. | Thread with a link to the child |
| Server owner | We need the Server package to finish the split. I recommend starting it now while Client work proceeds. | Existing proposal review with the agreed plan |
| Independent reviewer | A test supplies a callback the shipped command never installs. | Expandable activity if explicitly shared |
| Cortex owner | The new check keeps listing disabled in normal use. I recommend following the same convention as the other admin operations. | Next decision or result |

These illustrate two jobs. A launch is evidence of dispatch only. The
reviewer's concern remains a recommendation until someone acts on it.
Automatic instructions belong to C2. Only a recorded human action can be
shown as coming from the person.

## Implementation order

**One Cortex change can ship independently.** The current
[review contract](REVIEW_V2.md) already carries `request.sender_cell`,
the selected direction's `recipient_cell` and the submitter's receipt.
In a local browser test the UI proposal in a root job carried
`sender_cell: ui`, yet the header said “root”. Cortex uses the job cell
for both [pending](https://github.com/colony-2/cortex/blob/b95c677c8af113b54b8cbed0f2b63ef1772f73a8/web/app/src/components/JobConversation.tsx#L654-L659)
and [past](https://github.com/colony-2/cortex/blob/b95c677c8af113b54b8cbed0f2b63ef1772f73a8/web/app/src/components/JobConversation.tsx#L118-L132)
requests. Show the recorded speaker when present and use the job cell as
the fallback. Preserve human receipt identity on replies.

For automated activity, work in dependency order.

1. **c2j** should expose descriptions from the pinned recipe on existing
   story occurrences, including descriptions on calls to shared recipes.
   The [history snapshot](https://github.com/colony-2/c2j/blob/1fcfaae8cbe9437e130f0b3b21564c389aea88be/pkg/input/history_merges.go#L36-L54)
   already orders inputs and merges. Add optional `activities` beside
   `merges` and reference them from `events` by entry ID. Keep the existing
   ordering and snapshot rules. Include the invocation, cell, attempt,
   status and related child, review or result references. Separate logical
   revisits from retries of one occurrence. Avoid new chapters or writes
   for display. Check whether the existing records suffice before asking
   JobDB for changes.
2. **Recipes** should pilot the presentation fields on child dispatch,
   independent review and the decision to stop retrying. Check successful,
   failed, retried and withdrawn work. Keep an old-job fixture. A missing
   description or unavailable summary must leave execution and replay intact.
3. **Cortex** should render the generic entries, group routine activity
   between messages and link through to details. Update an existing row on
   retry. Retain the current review and result cards without duplicating
   them. Always surface an outstanding action or terminal failure. Fall back
   to today's view for unannotated jobs. No recipe names or node paths
   should be needed to decide what an activity means.
