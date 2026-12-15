> ## AI Agent Context
> - Full documentation index: https://aistudio.google.com/llms.txt
> - Gemini Docs MCP server (consistent live info): https://gemini-api-docs-mcp.dev
> - Coding agent skills & setup guide: https://aistudio.google.com/docs/coding-agents.md
> - Step-by-step agent setup instructions: https://aistudio.google.com/docs/agent-setup-prompt.md

# Gemini Credentials API

> **Note:**
> 
> This API is in Beta. Endpoints are under `/v1beta/`.

The Credentials API allows you to create, retrieve, update, list, and delete server-managed credentials (such as API keys, OAuth2 tokens, HTTP Bearer tokens, and environment variables) to authenticate tool calls and MCP servers.

## Methods {#methods}

<table>
<thead>
<tr>
<th>

Method

</th>
<th>

HTTP request

</th>
</tr>
</thead>
<tbody>
<tr>
<th>

[Creating a credential](/api-reference/credentials/create-credential)

</th>
<th>

`POST` `/v1beta/credentials`

Creates a new credential.

</th>
</tr>
<tr>
<td>

[Listing credentials](/api-reference/credentials/list-credentials)

</td>
<td>

`GET` `/v1beta/credentials`

Lists credentials.

</td>
</tr>
<tr>
<td>

[Getting a credential](/api-reference/credentials/get-credential)

</td>
<td>

`GET` `/v1beta/credentials/{id}`

Gets a credential by ID.

</td>
</tr>
<tr>
<td>

[Updating a credential](/api-reference/credentials/update-credential)

</td>
<td>

`PATCH` `/v1beta/credentials/{id}`

Updates a credential.

</td>
</tr>
<tr>
<td>

[Deleting a credential](/api-reference/credentials/delete-credential)

</td>
<td>

`DELETE` `/v1beta/credentials/{id}`

Deletes a credential.

</td>
</tr>
</tbody>
</table>

## Resources {#resources}

### Credential {#Resource:Credential}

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

