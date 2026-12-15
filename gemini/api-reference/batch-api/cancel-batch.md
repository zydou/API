> ## AI Agent Context
> - Full documentation index: https://aistudio.google.com/llms.txt
> - Gemini Docs MCP server (consistent live info): https://gemini-api-docs-mcp.dev
> - Coding agent skills & setup guide: https://aistudio.google.com/docs/coding-agents.md
> - Step-by-step agent setup instructions: https://aistudio.google.com/docs/agent-setup-prompt.md

# Cancelling a batch

`POST` `https://generativelanguage.googleapis.com/v1beta/batches/{generateContentBatch}:cancel`

Starts asynchronous cancellation on a long-running operation. The server
makes a best effort to cancel the operation, but success is not
guaranteed. If the server doesn't support this method, it returns
`google.rpc.Code.UNIMPLEMENTED`. Clients can use
Operations.GetOperation or
other methods to check whether the cancellation succeeded or whether the
operation completed despite cancellation. On successful cancellation,
the operation is not deleted; instead, it becomes an operation with
an Operation.error value with a google.rpc.Status.code of `1`,
corresponding to `Code.CANCELLED`.

## Parameters {#parameters .hide-from-toc}

**generateContentBatch**: required `string`

The batch ID. Forms the resource name `batches/{generateContentBatch}`.

**Example request** {.example-heading}

REST

```sh
curl -X POST "https://generativelanguage.googleapis.com/v1beta/batches/$BATCH_ID:cancel" \
  -H "x-goog-api-key: $GEMINI_API_KEY"
```

## Response {#response .hide-from-toc}

