> ## AI Agent Context
> - Full documentation index: https://aistudio.google.com/llms.txt
> - Gemini Docs MCP server (consistent live info): https://gemini-api-docs-mcp.dev
> - Coding agent skills & setup guide: https://aistudio.google.com/docs/coding-agents.md
> - Step-by-step agent setup instructions: https://aistudio.google.com/docs/agent-setup-prompt.md

# Rotating a webhook signing secret

> **Note:**
> 
> You are viewing the beta version of the Webhooks API. Endpoints are under `/v1beta/`. The stable [v1 version](/api-reference/webhooks/rotate-signing-secret?api-version=v1) is also available.

`POST` `https://generativelanguage.googleapis.com/v1beta/webhooks/{id}:rotateSigningSecret`

Generates a new signing secret for a Webhook.

## Parameters {#parameters .hide-from-toc}

**id**: required `string`

The ID of the webhook for which to generate a signing secret.

**Example request** {.example-heading}

REST

```sh
curl -X POST "https://generativelanguage.googleapis.com/v1beta/webhooks/$WEBHOOK_ID:rotateSigningSecret" \
  -H "x-goog-api-key: $GEMINI_API_KEY"
```

## Response {#response .hide-from-toc}

**secret**: `string`

Output only. The newly generated signing secret.

**Example response** {.example-heading}

```json
{
  "secret": "string"
}
```

