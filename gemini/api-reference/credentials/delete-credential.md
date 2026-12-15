> ## AI Agent Context
> - Full documentation index: https://aistudio.google.com/llms.txt
> - Gemini Docs MCP server (consistent live info): https://gemini-api-docs-mcp.dev
> - Coding agent skills & setup guide: https://aistudio.google.com/docs/coding-agents.md
> - Step-by-step agent setup instructions: https://aistudio.google.com/docs/agent-setup-prompt.md

# Deleting a credential

> **Note:**
> 
> This API is in Beta. Endpoints are under `/v1beta/`.

`DELETE` `https://generativelanguage.googleapis.com/v1beta/credentials/{id}`

Deletes a credential.

## Parameters {#parameters .hide-from-toc}

**id**: required `string`

Resource ID segment making up resource `name`. It identifies the resource within its parent collection as described in https://google.aip.dev/122.

**Example request** {.example-heading}

REST

```sh
curl -X DELETE "https://generativelanguage.googleapis.com/v1beta/credentials/$CREDENTIAL_ID" \
  -H "x-goog-api-key: $GEMINI_API_KEY"
```

## Response {#response .hide-from-toc}

