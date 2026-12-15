> ## AI Agent Context
> - Full documentation index: https://aistudio.google.com/llms.txt
> - Gemini Docs MCP server (consistent live info): https://gemini-api-docs-mcp.dev
> - Coding agent skills & setup guide: https://aistudio.google.com/docs/coding-agents.md
> - Step-by-step agent setup instructions: https://aistudio.google.com/docs/agent-setup-prompt.md

# Deleting a batch

`DELETE` `https://generativelanguage.googleapis.com/v1beta/batches/{generateContentBatch}`

Deletes a long-running operation. This method indicates that the client is
no longer interested in the operation result. It does not cancel the
operation. If the server doesn't support this method, it returns
`google.rpc.Code.UNIMPLEMENTED`.

## Parameters {#parameters .hide-from-toc}

**generateContentBatch**: required `string`

The batch ID. Forms the resource name `batches/{generateContentBatch}`.

**Example request** {.example-heading}

REST

```sh
curl -X DELETE "https://generativelanguage.googleapis.com/v1beta/batches/$BATCH_ID" \
  -H "x-goog-api-key: $GEMINI_API_KEY"
```

## Response {#response .hide-from-toc}

