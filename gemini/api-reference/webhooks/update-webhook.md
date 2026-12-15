> ## AI Agent Context
> - Full documentation index: https://aistudio.google.com/llms.txt
> - Gemini Docs MCP server (consistent live info): https://gemini-api-docs-mcp.dev
> - Coding agent skills & setup guide: https://aistudio.google.com/docs/coding-agents.md
> - Step-by-step agent setup instructions: https://aistudio.google.com/docs/agent-setup-prompt.md

# Updating a webhook

> **Note:**
> 
> You are viewing the beta version of the Webhooks API. Endpoints are under `/v1beta/`. The stable [v1 version](/api-reference/webhooks/update-webhook?api-version=v1) is also available.

`PATCH` `https://generativelanguage.googleapis.com/v1beta/webhooks/{id}`

Updates an existing Webhook.

## Parameters {#parameters .hide-from-toc}

**id**: required `string`

The ID of the webhook to update.

## Request Body {#request-body .hide-from-toc}

**webhook**: required `WebhookUpdate`

The webhook to update.

**name**: `string`

Optional. The user-provided name of the webhook.

**uri**: `string`

Optional. The URI to which webhook events will be sent.

**subscribed_events**: `string array`

Optional. The events that the webhook is subscribed to. Available events:

- batch.succeeded
- batch.expired
- batch.failed
- interaction.requires_action
- interaction.completed
- interaction.failed
- video.generated

**state**: `string enum`

Optional. The state of the webhook.

Possible values:

- `enabled`: The webhook is enabled.
- `disabled`: The webhook is disabled by the user.
- `disabled_due_to_failed_deliveries`: The webhook is disabled due to failed deliveries.

**id**: required `string`

The ID of the webhook to update.

**update_mask**: `string`

Optional. The list of fields to update.

**Example request** {.example-heading}

REST

```sh
curl -X PATCH "https://generativelanguage.googleapis.com/v1beta/webhooks/$WEBHOOK_ID" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
  "webhook": {
    "name": "string"
  },
  "id": "string"
}'
```

## Response {#response .hide-from-toc}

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

**Example response** {.example-heading}

```json
{
  "uri": "string",
  "subscribed_events": [
    "string"
  ],
  "name": "string",
  "create_time": "string",
  "update_time": "string",
  "signing_secrets": [
    {
      "truncated_secret": "string",
      "expire_time": "string"
    }
  ],
  "state": "enabled",
  "new_signing_secret": "string",
  "id": "string"
}
```

