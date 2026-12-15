> ## AI Agent Context
> - Full documentation index: https://aistudio.google.com/llms.txt
> - Gemini Docs MCP server (consistent live info): https://gemini-api-docs-mcp.dev
> - Coding agent skills & setup guide: https://aistudio.google.com/docs/coding-agents.md
> - Step-by-step agent setup instructions: https://aistudio.google.com/docs/agent-setup-prompt.md

# Gemini Webhooks API

> **Note:**
> 
> You are viewing the beta version of the Webhooks API. Endpoints are under `/v1beta/`. The stable [v1 version](/api-reference/webhooks?api-version=v1) is also available.

Webhooks allow the Gemini API to push real-time notifications to your server when asynchronous or Long-Running Operations (LROs) complete. This replaces the need to poll the API for status updates, reducing latency and overhead.

## Methods {#methods}

<table>
<thead>
<tr>
<th>

Method

</th>
<th>

HTTP request

</th>
</tr>
</thead>
<tbody>
<tr>
<th>

[Creating a webhook](/api-reference/webhooks/create-webhook)

</th>
<th>

`POST` `/v1beta/webhooks`

Creates a new Webhook.

</th>
</tr>
<tr>
<td>

[Pinging a webhook](/api-reference/webhooks/ping-webhook)

</td>
<td>

`POST` `/v1beta/webhooks/{id}:ping`

Sends a ping event to a Webhook.

</td>
</tr>
<tr>
<td>

[Rotating a webhook signing secret](/api-reference/webhooks/rotate-signing-secret)

</td>
<td>

`POST` `/v1beta/webhooks/{id}:rotateSigningSecret`

Generates a new signing secret for a Webhook.

</td>
</tr>
<tr>
<td>

[Listing webhooks](/api-reference/webhooks/list-webhooks)

</td>
<td>

`GET` `/v1beta/webhooks`

Lists all Webhooks.

</td>
</tr>
<tr>
<td>

[Getting a webhook](/api-reference/webhooks/get-webhook)

</td>
<td>

`GET` `/v1beta/webhooks/{id}`

Gets a specific Webhook.

</td>
</tr>
<tr>
<td>

[Updating a webhook](/api-reference/webhooks/update-webhook)

</td>
<td>

`PATCH` `/v1beta/webhooks/{id}`

Updates an existing Webhook.

</td>
</tr>
<tr>
<td>

[Deleting a webhook](/api-reference/webhooks/delete-webhook)

</td>
<td>

`DELETE` `/v1beta/webhooks/{id}`

Deletes a Webhook.

</td>
</tr>
</tbody>
</table>

## Resources {#resources}

### Webhook {#Resource:Webhook}

A Webhook resource.

**Properties:**

**uri**: required `string`

The URI to which webhook events will be sent.

**subscribed_events**: required `string array`

The events that the webhook is subscribed to. Available events:

- batch.succeeded
- batch.expired
- batch.failed
- interaction.requires_action
- interaction.completed
- interaction.failed
- video.generated

**name**: `string`

Optional. The user-provided name of the webhook.

**create_time**: `string`

Output only. The timestamp when the webhook was created.

**update_time**: `string`

Output only. The timestamp when the webhook was last updated.

**signing_secrets**: `SigningSecret array`

Output only. The signing secrets associated with this webhook.

**truncated_secret**: `string`

Output only. The truncated version of the signing secret.

**expire_time**: `string`

Output only. The expiration date of the signing secret.

**state**: `string enum`

Output only. The state of the webhook.

Possible values:

- `enabled`: The webhook is enabled.
- `disabled`: The webhook is disabled by the user.
- `disabled_due_to_failed_deliveries`: The webhook is disabled due to failed deliveries.

**new_signing_secret**: `string`

Output only. The new signing secret for the webhook. Only populated on create.

**id**: `string`

Output only. The ID of the webhook.

