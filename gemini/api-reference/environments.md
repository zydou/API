> ## AI Agent Context
> - Full documentation index: https://aistudio.google.com/llms.txt
> - Gemini Docs MCP server (consistent live info): https://gemini-api-docs-mcp.dev
> - Coding agent skills & setup guide: https://aistudio.google.com/docs/coding-agents.md
> - Step-by-step agent setup instructions: https://aistudio.google.com/docs/agent-setup-prompt.md

# Gemini Environments API

> **Note:**
> 
> This API is in Beta. Endpoints are under `/v1beta/`.

Environments provide isolated execution contexts for running agent code, tools, and services securely.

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

[Creating an environment](/api-reference/environments/create-environment)

</th>
<th>

`POST` `/v1beta/environments`

Creates an environment.

</th>
</tr>
<tr>
<td>

[Listing environments](/api-reference/environments/list-environments)

</td>
<td>

`GET` `/v1beta/environments`

Lists environments.

</td>
</tr>
<tr>
<td>

[Getting environment files](/api-reference/environments/get-environment-files)

</td>
<td>

`GET` `/v1beta/environments/{environment}/files/{path}`

Retrieves file metadata or directory contents from an environment's snapshot.

</td>
</tr>
<tr>
<td>

[Getting an environment](/api-reference/environments/get-environment)

</td>
<td>

`GET` `/v1beta/environments/{id}`

Gets an environment.

</td>
</tr>
<tr>
<td>

[Uploading an environment file](/api-reference/environments/start-environment-file-upload)

</td>
<td>

`PUT` `/upload/v1beta/environments/{environment}/files/{path}`

Starts a resumable upload session for a file in an environment workspace.

</td>
</tr>
<tr>
<td>

[Deleting an environment](/api-reference/environments/delete-environment)

</td>
<td>

`DELETE` `/v1beta/environments/{id}`

Deletes an environment.

</td>
</tr>
</tbody>
</table>

## Resources {#resources}

### Environment {#Resource:Environment}

An execution environment for an agent.

**Properties:**

**id**: required `string`

Output only. The ID of the environment.

**sources**: `Source array`

Sources to be mounted into the environment.

**type**: `string enum`

Possible values:

- `gcs`: A Cloud Storage bucket.
- `inline`: Inline content.
- `repository`: A generic repository. The protocol prefix in the source URL identifies the provider (e.g., github://, gcs://).

**source**: `string`

The source of the environment. For Cloud Storage, this is the Cloud Storage path. For GitHub, this is the GitHub path.

**target**: `string`

Where the source should appear in the environment.

**content**: `string`

The inline content if `type` is `INLINE`.

**encoding**: `string`

Optional encoding for inline content (e.g. `base64`).

**created**: `string`

Output only. The time at which the environment was created in ISO 8601 format (YYYY-MM-DDThh:mm:ssZ).

**updated**: `string`

Output only. The time at which the environment was last updated in ISO 8601 format (YYYY-MM-DDThh:mm:ssZ).

**last_accessed**: `string`

Output only. The time at which the environment was last accessed in ISO 8601 format (YYYY-MM-DDThh:mm:ssZ).

**status**: `string enum`

Output only. The status of the environment container.

Possible values:

- `active`: Output only. The status of the environment container.
- `expired`: Output only. The status of the environment container.

**network**: `EnvironmentNetworkEgressAllowlist` or `string enum`

Network configuration for the environment.

**Possible Types:** {.api-ref-label}

**EnvironmentNetworkEgressAllowlist**

Network egress configuration for the environment.

**allowlist**: `EgressRule array` or `string enum`

List of allowed domains and their configurations. Set to `"disabled"` to block all network egress.

**Possible Types:** {.api-ref-label}

**EgressRule array**

A single domain allowlist rule with optional header injection.

**domain**: required `string`

Domain to allow outbound requests to. Supports wildcards (e.g. '*.googleapis.com'). Use '*' to allow all domains.

**transform**: `object`

Headers to inject into requests matching this rule. Key: header name (e.g., "Authorization"). Value: header value (e.g., "Bearer your-token").

**credential**: `string`

Optional. Reference to a server-managed Credential resource by ID.

**string enum**

Possible values:

- `disabled`: All network egress is blocked.

**string enum**

Possible values:

- `disabled`: All network egress is blocked.

**file_count**: `string`

Output only. The number of files in the environment, output only.

**size_bytes**: `string`

Output only. The total size of the environment files in bytes, output only.

**mode**: `string enum`

Output only. The compute lifecycle mode for this environment.

Possible values:

- `on_demand`: Output only. The compute lifecycle mode for this environment.
- `self_hosted`: Output only. The compute lifecycle mode for this environment.

**custom_config**: `object`

Output only. Arbitrary customer-defined JSON configuration passed through to the self-hosted environment poller. Only populated for `self_hosted` environments when configured.

**environment_key**: `string`

Output only. Secret token generated upon environment creation for self_hosted environments. Used by the self-hosted sandbox daemon to authenticate polling and streaming requests. Only returned when the environment is created; omitted when getting or listing environments later.

