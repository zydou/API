> ## AI Agent Context
> - Full documentation index: https://aistudio.google.com/llms.txt
> - Gemini Docs MCP server (consistent live info): https://gemini-api-docs-mcp.dev
> - Coding agent skills & setup guide: https://aistudio.google.com/docs/coding-agents.md
> - Step-by-step agent setup instructions: https://aistudio.google.com/docs/agent-setup-prompt.md

# Updating a credential

> **Note:**
> 
> This API is in Beta. Endpoints are under `/v1beta/`.

`PATCH` `https://generativelanguage.googleapis.com/v1beta/credentials/{id}`

Updates a credential.

## Parameters {#parameters .hide-from-toc}

**id**: required `string`

Resource ID segment making up resource `name`. It identifies the resource within its parent collection as described in https://google.aip.dev/122.

**update_mask**: `string`

Optional. The list of fields to update.

## Request Body {#request-body .hide-from-toc}

The request body structure depends on the interaction mode:

**EnvironmentVariableUpdateConfig**

Configuration for updating environment variable credentials.

**type**: required `object`

Value: `environment_variable`

**value**: `string`

Optional. Input only. Secret value of the environment variable. Write-only; never returned in responses.

**trusted_domains**: `string array`

Optional. List of domains allowed to receive this environment variable value in HTTP requests.

**injection_location**: `InjectionLocation` or `InjectionLocation array`

Optional. Locations where the environment variable can be injected in outgoing HTTP requests. Accepts either a single location (e.g. "header") or an array of locations.

**Possible Types:** {.api-ref-label}

**InjectionLocation**

Possible values:

- `header`: Injected into HTTP request headers.
- `query`: Injected into HTTP URL query parameters.
- `body`: Injected into HTTP request body.

**InjectionLocation array**

Possible values:

- `header`: Injected into HTTP request headers.
- `query`: Injected into HTTP URL query parameters.
- `body`: Injected into HTTP request body.

**HttpBearerUpdateConfig**

Configuration for updating HTTP Bearer token credentials.

**type**: required `object`

Value: `bearer_token`

**token**: `string`

Optional. Input only. The static bearer token. Write-only; never returned in responses.

**header_name**: `string`

Optional. Header name to inject the token into. Defaults to 'Authorization'.

**prefix**: `string`

Optional. Prefix to prepend to the token. Defaults to 'Bearer'. Set to '' for no prefix.

**OAuth2UpdateConfig**

Configuration for updating OAuth2 credentials.

**type**: required `object`

Value: `oauth2`

**client_id**: `string`

Optional. OAuth2 client ID.

**client_secret**: `string`

Optional. Input only. OAuth2 client secret. Write-only; never returned in responses.

**refresh_token**: `string`

Optional. Input only. OAuth2 refresh token. Write-only; never returned in responses.

**token_url**: `string`

Optional. OAuth2 token endpoint URL for refreshing access tokens.

**scopes**: `string array`

Optional. List of OAuth2 scopes.

**Example request** {.example-heading}

REST

```sh
curl -X PATCH "https://generativelanguage.googleapis.com/v1beta/credentials/$CREDENTIAL_ID" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
  "type": "environment_variable"
}'
```

## Response {#response .hide-from-toc}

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

**Example response** {.example-heading}

```json
{
  "id": "string",
  "type": "bearer_token",
  "status": "active",
  "create_time": "string",
  "update_time": "string"
}
```

