> ## AI Agent Context
> - Full documentation index: https://aistudio.google.com/llms.txt
> - Gemini Docs MCP server (consistent live info): https://gemini-api-docs-mcp.dev
> - Coding agent skills & setup guide: https://aistudio.google.com/docs/coding-agents.md
> - Step-by-step agent setup instructions: https://aistudio.google.com/docs/agent-setup-prompt.md

# Getting an upload operation

`GET` `https://generativelanguage.googleapis.com/v1beta/fileSearchStores/{fileSearchStoresId}/upload/operations/{operationsId}`

Gets the latest state of a long-running operation. Clients can use this
method to poll the operation result at intervals as recommended by the API
service.

## Parameters {#parameters .hide-from-toc}

**fileSearchStoresId**: required `string`

The file search store ID. Forms the resource name `fileSearchStores/{fileSearchStoresId}`.

**operationsId**: required `string`

The operation ID.

**Example request** {.example-heading}

REST

```sh
curl -X GET "https://generativelanguage.googleapis.com/v1beta/fileSearchStores/$FILE_SEARCH_STORE_ID/upload/operations/$OPERATION_ID" \
  -H "x-goog-api-key: $GEMINI_API_KEY"
```

## Response {#response .hide-from-toc}

**error**: `Status`

The error result of the operation in case of failure or cancellation.

**code**: `integer`

The status code, which should be an enum value of google.rpc.Code.

**message**: `string`

A developer-facing error message, which should be in English. Any user-facing error message should be localized and sent in the google.rpc.Status.details field, or localized by the client.

**details**: `object array`

A list of messages that carry the error details. There is a common set of message types for APIs to use.

**response**: `object`

The normal, successful response of the operation. If the original method returns no data on success, such as `Delete`, the response is `google.protobuf.Empty`. If the original method is standard `Get`/`Create`/`Update`, the response should be the resource. For other methods, the response should have the type `XxxResponse`, where `Xxx` is the original method name. For example, if the original method name is `TakeSnapshot()`, the inferred response type is `TakeSnapshotResponse`.

**name**: `string`

The server-assigned name, which is only unique within the same service that originally returns it. If you use the default HTTP mapping, the `name` should be a resource name ending with `operations/{unique_id}`.

**metadata**: `object`

Service-specific metadata associated with the operation. It typically contains progress information and common metadata such as create time. Some services might not provide such metadata. Any method that returns a long-running operation should document the metadata type, if any.

**done**: `boolean`

If the value is `false`, it means the operation is still in progress. If `true`, the operation is completed, and either `error` or `response` is available.

**Example response** {.example-heading}

```json
{
  "error": {
    "code": 0,
    "message": "string",
    "details": [
      {}
    ]
  },
  "response": {},
  "name": "string",
  "metadata": {},
  "done": true
}
```

