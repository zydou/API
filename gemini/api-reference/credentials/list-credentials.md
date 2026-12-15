> ## AI Agent Context
> - Full documentation index: https://aistudio.google.com/llms.txt
> - Gemini Docs MCP server (consistent live info): https://gemini-api-docs-mcp.dev
> - Coding agent skills & setup guide: https://aistudio.google.com/docs/coding-agents.md
> - Step-by-step agent setup instructions: https://aistudio.google.com/docs/agent-setup-prompt.md

# Listing credentials

> **Note:**
> 
> This API is in Beta. Endpoints are under `/v1beta/`.

`GET` `https://generativelanguage.googleapis.com/v1beta/credentials`

Lists credentials.

## Parameters {#parameters .hide-from-toc}

**page_size**: `integer`

Optional. Maximum number of credentials to return.

**page_token**: `string`

Optional. Pagination token.

**Example request** {.example-heading}

REST

```sh
curl -X GET "https://generativelanguage.googleapis.com/v1beta/credentials" \
  -H "x-goog-api-key: $GEMINI_API_KEY"
```

## Response {#response .hide-from-toc}

**credentials**: [`Credential`](/api-reference/credentials/list-credentials#Resource:Credential) `array`

**next_page_token**: `string`

**Example response** {.example-heading}

```json
{
  "credentials": [
    {
      "id": "string",
      "type": "bearer_token",
      "status": "active",
      "create_time": "string",
      "update_time": "string"
    }
  ],
  "next_page_token": "string"
}
```

## Resources {#resources .hide-from-toc}

### Credential {#Resource:Credential .hide-from-toc}

Server-managed credential resource stored in Secret Manager.

**Properties:**

**id**: required `string`

Output only. Identifier. Unique identifier for the credential.

**type**: required `string enum`

Output only. The type of credential.

Possible values:

- `bearer_token`: Static token injected as header. No refresh logic.
- `oauth2`: Auto-refresh expired access tokens using stored refresh token.
- `environment_variable`: Environment variable injected into sandbox container.

**status**: `string enum`

Output only. Current status of the credential.

Possible values:

- `active`: The credential is active and valid for use.
- `revoked`: The credential has been revoked and is no longer valid.

**create_time**: `string`

Output only. The timestamp when the credential was created.

**update_time**: `string`

Output only. The timestamp when the credential was last updated.

