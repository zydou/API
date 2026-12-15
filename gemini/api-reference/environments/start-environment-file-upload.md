> ## AI Agent Context
> - Full documentation index: https://aistudio.google.com/llms.txt
> - Gemini Docs MCP server (consistent live info): https://gemini-api-docs-mcp.dev
> - Coding agent skills & setup guide: https://aistudio.google.com/docs/coding-agents.md
> - Step-by-step agent setup instructions: https://aistudio.google.com/docs/agent-setup-prompt.md

# Uploading an environment file

> **Note:**
> 
> This API is in Beta. Endpoints are under `/v1beta/`.

`PUT` `https://generativelanguage.googleapis.com/upload/v1beta/environments/{environment}/files/{path}`

Starts a resumable upload session for a file in an environment workspace.
Upload the file bytes to the URL returned in the `X-Goog-Upload-URL`
response header, using the resumable upload protocol.

## Parameters {#parameters .hide-from-toc}

**X-Goog-Upload-Command**: required `string`

Command that starts the resumable upload session.

Default: `start`

**X-Goog-Upload-Header-Content-Length**: required `integer`

Total number of file bytes that will be uploaded to the session URL.

**X-Goog-Upload-Header-Content-Type**: required `string`

MIME type of the file that will be uploaded to the session URL.

**X-Goog-Upload-Protocol**: required `string`

Resumable upload protocol selector.

Default: `resumable`

**extract**: `boolean`

Optional. If true, treats the uploaded file as a tar/tar.gz archive and unpacks it into `path`.

**overwrite**: `boolean`

Optional. Whether to overwrite the destination file if it already exists.

**Example request** {.example-heading}

REST

```sh
curl -i -X PUT \
  'https://generativelanguage.googleapis.com/upload/v1beta/environments/env_abc123/files/main.py?overwrite=true' \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H 'X-Goog-Upload-Protocol: resumable' \
  -H 'X-Goog-Upload-Command: start' \
  -H "X-Goog-Upload-Header-Content-Length: $(wc -c < main.py)" \
  -H 'X-Goog-Upload-Header-Content-Type: text/x-python'
```

## Response {#response .hide-from-toc}

Empty response.

