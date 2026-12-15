> ## AI Agent Context
> - Full documentation index: https://aistudio.google.com/llms.txt
> - Gemini Docs MCP server (consistent live info): https://gemini-api-docs-mcp.dev
> - Coding agent skills & setup guide: https://aistudio.google.com/docs/coding-agents.md
> - Step-by-step agent setup instructions: https://aistudio.google.com/docs/agent-setup-prompt.md

# Listing webhooks

> **Note:**
> 
> You are viewing the beta version of the Webhooks API. Endpoints are under `/v1beta/`. The stable [v1 version](/api-reference/webhooks/list-webhooks?api-version=v1) is also available.

`GET` `https://generativelanguage.googleapis.com/v1beta/webhooks`

Lists all Webhooks.

## Parameters {#parameters .hide-from-toc}

**page_size**: `integer`

Optional. The maximum number of webhooks to return. The service may return fewer than this value. If unspecified, at most 50 webhooks will be returned. The maximum value is 1000.

**page_token**: `string`

Optional. A page token, received from a previous call to list webhooks. Provide this to retrieve the subsequent page.

**Example request** {.example-heading}

REST

```sh
curl -X GET "https://generativelanguage.googleapis.com/v1beta/webhooks" \
  -H "x-goog-api-key: $GEMINI_API_KEY"
```

## Response {#response .hide-from-toc}

**webhooks**: [`Webhook`](/api-reference/webhooks/list-webhooks#Resource:Webhook) `array`

The webhooks.

**next_page_token**: `string`

A token, which can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages.

**Example response** {.example-heading}

```json
{
  "webhooks": [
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
  ],
  "next_page_token": "string"
}
```

## Resources {#resources .hide-from-toc}

### Webhook {#Resource:Webhook .hide-from-toc}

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

