> ## AI Agent Context
> - Full documentation index: https://aistudio.google.com/llms.txt
> - Gemini Docs MCP server (consistent live info): https://gemini-api-docs-mcp.dev
> - Coding agent skills & setup guide: https://aistudio.google.com/docs/coding-agents.md
> - Step-by-step agent setup instructions: https://aistudio.google.com/docs/agent-setup-prompt.md

# Deleting a document

`DELETE` `https://generativelanguage.googleapis.com/v1beta/fileSearchStores/{fileSearchStore}/documents/{document}`

Deletes a [`Document`](/api-reference/file-search/documents#Resource:Document).

## Parameters {#parameters .hide-from-toc}

**document**: required `string`

The document ID. Forms the resource name `fileSearchStores/{fileSearchStore}/documents/{document}`.

**fileSearchStore**: required `string`

The file search store ID. Forms the resource name `fileSearchStores/{fileSearchStore}`.

**force**: `boolean`

Optional. If set to true, any `Chunk`s and objects related to this [`Document`](/api-reference/file-search/documents#Resource:Document) will also be deleted. If false (the default), a `FAILED_PRECONDITION` error will be returned if [`Document`](/api-reference/file-search/documents#Resource:Document) contains any `Chunk`s.

**Example request** {.example-heading}

REST

```sh
curl -X DELETE "https://generativelanguage.googleapis.com/v1beta/fileSearchStores/$FILE_SEARCH_STORE_ID/documents/$DOCUMENT_ID" \
  -H "x-goog-api-key: $GEMINI_API_KEY"
```

## Response {#response .hide-from-toc}

