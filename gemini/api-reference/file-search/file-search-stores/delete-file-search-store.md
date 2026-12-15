> ## AI Agent Context
> - Full documentation index: https://aistudio.google.com/llms.txt
> - Gemini Docs MCP server (consistent live info): https://gemini-api-docs-mcp.dev
> - Coding agent skills & setup guide: https://aistudio.google.com/docs/coding-agents.md
> - Step-by-step agent setup instructions: https://aistudio.google.com/docs/agent-setup-prompt.md

# Deleting a file search store

`DELETE` `https://generativelanguage.googleapis.com/v1beta/fileSearchStores/{fileSearchStore}`

Deletes a [`FileSearchStore`](/api-reference/file-search/file-search-stores#Resource:FileSearchStore).

## Parameters {#parameters .hide-from-toc}

**fileSearchStore**: required `string`

The file search store ID. Forms the resource name `fileSearchStores/{fileSearchStore}`.

**force**: `boolean`

Optional. If set to true, any `Document`s and objects related to this [`FileSearchStore`](/api-reference/file-search/file-search-stores#Resource:FileSearchStore) will also be deleted. If false (the default), a `FAILED_PRECONDITION` error will be returned if [`FileSearchStore`](/api-reference/file-search/file-search-stores#Resource:FileSearchStore) contains any `Document`s.

**Example request** {.example-heading}

REST

```sh
curl -X DELETE "https://generativelanguage.googleapis.com/v1beta/fileSearchStores/$FILE_SEARCH_STORE_ID" \
  -H "x-goog-api-key: $GEMINI_API_KEY"
```

## Response {#response .hide-from-toc}

