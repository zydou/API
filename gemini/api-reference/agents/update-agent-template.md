> ## AI Agent Context
> - Full documentation index: https://aistudio.google.com/llms.txt
> - Gemini Docs MCP server (consistent live info): https://gemini-api-docs-mcp.dev
> - Coding agent skills & setup guide: https://aistudio.google.com/docs/coding-agents.md
> - Step-by-step agent setup instructions: https://aistudio.google.com/docs/agent-setup-prompt.md

# Updating an agent template

> **Note:**
> 
> This API is in Beta. Endpoints are under `/v1beta/`.

`PATCH` `https://generativelanguage.googleapis.com/v1beta/agents/templates/{templatesId}`

Updates an existing AgentTemplate by creating a new immutable version.

## Parameters {#parameters .hide-from-toc}

**templatesId**: required `string`

The name of the agent template to update.

**update_mask**: `string`

Optional. The list of fields to update.

## Request Body {#request-body .hide-from-toc}

**id**: `string`

User-provided ID on create (e.g. "video-agent"); returned with version suffix (e.g. "video-agent@v1").

**base_agent**: `string`

The base agent to extend.

**system_instruction**: `string`

System instruction for the agent template.

**environment**: `EnvironmentConfig`

Environment definition for agents created from this template.

**type**: required `object`

Value: `remote`

**sources**: `Source array`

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

**environment_id**: `string`

Optional. The environment ID for the interaction. If specified, the request will update the existing environment instead of creating a new one; creation-only fields (`env` and `sources`) cannot be updated when resuming an existing environment.

**env**: `object` or `string`

Environment variables to set in the sandbox environment.

**Possible Types:** {.api-ref-label}

**string**

A direct string value.

**mode**: `string enum`

The compute lifecycle mode for this environment.

Possible values:

- `on_demand`: The compute lifecycle mode for this environment.
- `self_hosted`: The compute lifecycle mode for this environment.

**custom_config**: `object`

Optional. Arbitrary customer-defined JSON configuration passed through to the self-hosted environment poller. Only supported when `mode` is `SELF_HOSTED`.

**tools**: `AgentTool array`

The tools available to agents created from this template.

**Possible Types:** {.api-ref-label}

**CodeExecution**

A tool that can be used by the model to execute code.

**type**: required `object`

Value: `code_execution`

**Function**

A tool that can be used by the model.

**type**: required `object`

Value: `function`

**name**: `string`

The name of the function.

**description**: `string`

A description of the function.

**parameters**: `object`

The JSON Schema for the function's parameters. Supports a subset of JSON Schema. `minLength`, `maxLength`, `minProperties`, `maxProperties`, `uniqueItems`, `contains`, `minContains`, and `maxContains` are ignored and not enforced.

**defer_loading**: `boolean`

If true, the function's loading is deferred.

**short_description**: `string`

A brief description of the function, shown to the model as a short summary of functions with `defer_loading` set to true.

**GoogleSearch**

A tool that can be used by the model to search Google.

**type**: required `object`

Value: `google_search`

**search_types**: `string enum array`

The types of search grounding to enable.

Possible values:

- `web_search`: Setting this field enables web search. Only text results are returned.
- `image_search`: Setting this field enables image search. Image bytes are returned.

**McpServer**

A MCPServer is a server that can be called by the model to perform actions.

**type**: required `object`

Value: `mcp_server`

**name**: `string`

The name of the MCPServer.

**url**: `string`

The full URL for the MCPServer endpoint. Example: "https://api.example.com/mcp"

**headers**: `object`

Optional: Fields for authentication headers, timeouts, etc., if needed.

**allowed_tools**: `AllowedTools array`

The allowed tools.

**mode**: `string enum`

The mode of the tool choice.

Possible values:

- `auto`: Auto tool choice.
- `any`: Any tool choice.
- `none`: No tool choice.
- `validated`: Validated tool choice.

**tools**: `string array`

The names of the allowed tools.

**defer_loading**: `boolean`

If true, loading of tools on this MCP server is deferred.

**credential**: `string`

Optional reference to a server-managed Credential resource by ID.

**UrlContext**

A tool that can be used by the model to fetch URL context.

**type**: required `object`

Value: `url_context`

**description**: `string`

Template description for developers.

**agent_config**: `AntigravityAgentConfig`

Configuration parameters for the agent template.

**type**: required `object`

Value: `antigravity`

**model**: `string`

The model to use for agent reasoning.

**max_total_tokens**: `string`

Max total tokens for the agent run.

**from_agent**: `string`

Input only. ID of an existing agent to create the template from. The new template version snapshots the agent's configuration (`base_agent`, `agent_config`, `system_instruction`, `tools`) and its `.agents/` directory, but not `/workspace` or credentials. Only valid on create; returns NOT_FOUND if the agent does not exist.

**Example request** {.example-heading}

REST

```sh
curl -X PATCH "https://generativelanguage.googleapis.com/v1beta/agents/templates/$TEMPLATE_ID" \
  -H "x-goog-api-key: $GEMINI_API_KEY"
```

## Response {#response .hide-from-toc}

**id**: `string`

User-provided ID on create (e.g. "video-agent"); returned with version suffix (e.g. "video-agent@v1").

**base_agent**: `string`

The base agent to extend.

**system_instruction**: `string`

System instruction for the agent template.

**environment**: `EnvironmentConfig`

Environment definition for agents created from this template.

**type**: required `object`

Value: `remote`

**sources**: `Source array`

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

**environment_id**: `string`

Optional. The environment ID for the interaction. If specified, the request will update the existing environment instead of creating a new one; creation-only fields (`env` and `sources`) cannot be updated when resuming an existing environment.

**env**: `object` or `string`

Environment variables to set in the sandbox environment.

**Possible Types:** {.api-ref-label}

**string**

A direct string value.

**mode**: `string enum`

The compute lifecycle mode for this environment.

Possible values:

- `on_demand`: The compute lifecycle mode for this environment.
- `self_hosted`: The compute lifecycle mode for this environment.

**custom_config**: `object`

Optional. Arbitrary customer-defined JSON configuration passed through to the self-hosted environment poller. Only supported when `mode` is `SELF_HOSTED`.

**tools**: `AgentTool array`

The tools available to agents created from this template.

**Possible Types:** {.api-ref-label}

**CodeExecution**

A tool that can be used by the model to execute code.

**type**: required `object`

Value: `code_execution`

**Function**

A tool that can be used by the model.

**type**: required `object`

Value: `function`

**name**: `string`

The name of the function.

**description**: `string`

A description of the function.

**parameters**: `object`

The JSON Schema for the function's parameters. Supports a subset of JSON Schema. `minLength`, `maxLength`, `minProperties`, `maxProperties`, `uniqueItems`, `contains`, `minContains`, and `maxContains` are ignored and not enforced.

**defer_loading**: `boolean`

If true, the function's loading is deferred.

**short_description**: `string`

A brief description of the function, shown to the model as a short summary of functions with `defer_loading` set to true.

**GoogleSearch**

A tool that can be used by the model to search Google.

**type**: required `object`

Value: `google_search`

**search_types**: `string enum array`

The types of search grounding to enable.

Possible values:

- `web_search`: Setting this field enables web search. Only text results are returned.
- `image_search`: Setting this field enables image search. Image bytes are returned.

**McpServer**

A MCPServer is a server that can be called by the model to perform actions.

**type**: required `object`

Value: `mcp_server`

**name**: `string`

The name of the MCPServer.

**url**: `string`

The full URL for the MCPServer endpoint. Example: "https://api.example.com/mcp"

**headers**: `object`

Optional: Fields for authentication headers, timeouts, etc., if needed.

**allowed_tools**: `AllowedTools array`

The allowed tools.

**mode**: `string enum`

The mode of the tool choice.

Possible values:

- `auto`: Auto tool choice.
- `any`: Any tool choice.
- `none`: No tool choice.
- `validated`: Validated tool choice.

**tools**: `string array`

The names of the allowed tools.

**defer_loading**: `boolean`

If true, loading of tools on this MCP server is deferred.

**credential**: `string`

Optional reference to a server-managed Credential resource by ID.

**UrlContext**

A tool that can be used by the model to fetch URL context.

**type**: required `object`

Value: `url_context`

**description**: `string`

Template description for developers.

**create_time**: `string`

Output only. Timestamp when this template version was created.

**agent_config**: `AntigravityAgentConfig`

Configuration parameters for the agent template.

**type**: required `object`

Value: `antigravity`

**model**: `string`

The model to use for agent reasoning.

**max_total_tokens**: `string`

Max total tokens for the agent run.

**Example response** {.example-heading}

```json
{
  "id": "string",
  "base_agent": "string",
  "system_instruction": "string",
  "environment": {
    "type": "remote",
    "sources": [
      {
        "type": "gcs",
        "source": "string",
        "target": "string",
        "content": "string",
        "encoding": "string"
      }
    ],
    "network": {
      "allowlist": [
        {
          "domain": "string",
          "transform": {},
          "credential": "string"
        }
      ]
    },
    "environment_id": "string",
    "env": {},
    "mode": "on_demand",
    "custom_config": {}
  },
  "tools": [
    {
      "type": "code_execution"
    }
  ],
  "description": "string",
  "create_time": "string",
  "agent_config": {
    "type": "antigravity",
    "model": "string",
    "max_total_tokens": "string"
  },
  "from_agent": "string"
}
```

