> ## AI Agent Context
> - Full documentation index: https://aistudio.google.com/llms.txt
> - Gemini Docs MCP server (consistent live info): https://gemini-api-docs-mcp.dev
> - Coding agent skills & setup guide: https://aistudio.google.com/docs/coding-agents.md
> - Step-by-step agent setup instructions: https://aistudio.google.com/docs/agent-setup-prompt.md

# Deleting a trigger

> **Note:**
> 
> This API is in Beta. Endpoints are under `/v1beta/`.

`DELETE` `https://generativelanguage.googleapis.com/v1beta/triggers/{id}`

Deletes a trigger.

## Parameters {#parameters .hide-from-toc}

**id**: required `string`

Resource name of the trigger.

**Example request** {.example-heading}

REST

```sh
curl -X DELETE "https://generativelanguage.googleapis.com/v1beta/triggers/$TRIGGER_ID" \
  -H "x-goog-api-key: $GEMINI_API_KEY"
```

## Response {#response .hide-from-toc}

