> ## AI Agent Context
> - Full documentation index: https://aistudio.google.com/llms.txt
> - Gemini Docs MCP server (consistent live info): https://gemini-api-docs-mcp.dev
> - Coding agent skills & setup guide: https://aistudio.google.com/docs/coding-agents.md
> - Step-by-step agent setup instructions: https://aistudio.google.com/docs/agent-setup-prompt.md

# Updating a trigger

> **Note:**
> 
> This API is in Beta. Endpoints are under `/v1beta/`.

`PATCH` `https://generativelanguage.googleapis.com/v1beta/triggers/{id}`

Updates a trigger.

## Parameters {#parameters .hide-from-toc}

**id**: required `string`

Resource name of the trigger.

## Request Body {#request-body .hide-from-toc}

**trigger**: required `TriggerUpdate`

The trigger to update.

**status**: `string enum`

Optional. The status of the trigger.

Possible values:

- `active`: The trigger is active and will fire on schedule.
- `paused`: The trigger is paused and will not fire.
- `error`: The trigger has entered an error state due to consecutive failures.

**display_name**: `string`

Optional. The display name of the trigger.

**id**: required `string`

The ID of the trigger to update.

**update_mask**: `string`

Optional. The update mask applies to the resource.

**Example request** {.example-heading}

REST

```sh
curl -X PATCH "https://generativelanguage.googleapis.com/v1beta/triggers/$TRIGGER_ID" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
  "trigger": {
    "status": "active"
  },
  "id": "string"
}'
```

## Response {#response .hide-from-toc}

**schedule**: required `string`

The cron schedule on which the trigger should run. Standard cron format.

**time_zone**: required `string`

Time zone in which the schedule should be interpreted.

**interaction**: required `CreateAgentInteractionParams`

The interaction request template to be executed.

**agent**: required `AgentOption`

The name of the `Agent` used for generating the interaction.

Possible values:

- `deep-research-preview-04-2026`: Gemini Deep Research Agent
- `deep-research-max-preview-04-2026`: Gemini Deep Research Max Agent
- `antigravity-preview-05-2026`: Use the Antigravity managed agent to perform multi-step tasks that require reasoning, file operations, and tool use.
- `antigravity-preview-09-2026`: Use the Antigravity managed agent to perform multi-step tasks that require reasoning, file operations, and tool use.

**input**: required `Content` or `Content array` or `Step array` or `string`

The input for the interaction.

**agent_config**: `AntigravityAgentConfig` or `DeepResearchAgentConfig` or `DynamicAgentConfig`

Configuration parameters for the agent interaction.

**Possible Types:** {.api-ref-label}

**AntigravityAgentConfig**

Configuration for the Antigravity agent runtime. Provides server-side control over the agent's execution environment and tool configuration.

**type**: required `object`

Value: `antigravity`

**model**: `string`

The model to use for agent reasoning.

**max_total_tokens**: `string`

Max total tokens for the agent run.

**DeepResearchAgentConfig**

Configuration for the Deep Research agent.

**type**: required `object`

Value: `deep-research`

**thinking_summaries**: `ThinkingSummaries`

Whether to include thought summaries in the response.

Possible values:

- `auto`: Auto thinking summaries.
- `none`: No thinking summaries.

**visualization**: `string enum`

Whether to include visualizations in the response.

Possible values:

- `off`: Do not include visualizations.
- `auto`: Automatically include visualizations.

**collaborative_planning**: `boolean`

Enables human-in-the-loop planning for the Deep Research agent. If set to true, the Deep Research agent will provide a research plan in its response. The agent will then proceed only if the user confirms the plan in the next turn.

**DynamicAgentConfig**

Configuration for dynamic agents.

**type**: required `object`

Value: `dynamic`

**id**: `string`

Required. Output only. A unique identifier for the interaction completion.

**status**: `string enum`

Required. Output only. The status of the interaction.

Possible values:

- `in_progress`: The interaction is in progress.
- `requires_action`: The interaction requires action/input from the user.
- `completed`: The interaction is completed.
- `failed`: The interaction failed.
- `cancelled`: The interaction was cancelled.
- `incomplete`: The interaction is completed, but contains incomplete results (e.g. hitting max_tokens).
- `requires_continuation`: The interaction requires at least one more request for it to be completed. The next request should set the continuation_token to the one returned by this request.

**created**: `string`

Required. Output only. The time at which the response was created in ISO 8601 format (YYYY-MM-DDThh:mm:ssZ).

**updated**: `string`

Required. Output only. The time at which the response was last updated in ISO 8601 format (YYYY-MM-DDThh:mm:ssZ).

**system_instruction**: `string`

System instruction for the interaction.

**tools**: `Tool array`

A list of tool declarations the model may call during interaction.

**Possible Types:** {.api-ref-label}

**CodeExecution**

A tool that can be used by the model to execute code.

**type**: required `object`

Value: `code_execution`

**ComputerUse**

A tool that can be used by the model to interact with the computer.

**type**: required `object`

Value: `computer_use`

**environment**: `string enum`

The environment being operated.

Possible values:

- `browser`: Operates in a web browser.
- `mobile`: Operates in a mobile environment.
- `desktop`: Operates in a desktop environment.

**excluded_predefined_functions**: `string array`

The list of predefined functions that are excluded from the model call.

**enable_prompt_injection_detection**: `boolean`

Whether enable the prompt injection detection check on computer-use request.

**disabled_safety_policies**: `string enum array`

Optional. Disabled safety policies for computer use.

Possible values:

- `financial_transactions`: Safety policy for financial transactions.
- `sensitive_data_modification`: Safety policy for sensitive data modification.
- `communication_tool`: Safety policy for communication tools (e.g. Gmail, Chat, Meet).
- `account_creation`: Safety policy for account creation.
- `data_modification`: Safety policy for data modification.
- `user_consent_management`: Safety policy for user consent management.
- `legal_terms_and_agreements`: Safety policy for legal terms and agreements.

**FileSearch**

A tool that can be used by the model to search files.

**type**: required `object`

Value: `file_search`

**file_search_store_names**: `string array`

The file search store names to search.

**top_k**: `integer`

The number of semantic retrieval chunks to retrieve.

**metadata_filter**: `string`

Metadata filter to apply to the semantic retrieval documents and chunks.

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

**GoogleMaps**

A tool that can be used by the model to call Google Maps.

**type**: required `object`

Value: `google_maps`

**enable_widget**: `boolean`

Whether to return a widget context token in the tool call result of the response.

**latitude**: `number`

The latitude of the user's location.

**longitude**: `number`

The longitude of the user's location.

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

**ToolSearch**

A tool that allows the model to dynamically search for and load tools into the model’s context on demand. This allows clients to avoid loading all tool definitions up front and may help reduce overall token usage and cost.

**type**: required `object`

Value: `tool_search`

**name**: `string`

The name of the function. To be set only for client-side execution.

**description**: `string`

A description of the function. To be set only for client-side execution.

**parameters**: `object`

The JSON Schema for the function's parameters. To be set only for client-side execution.

**execution**: `string enum`

The execution mode of the tool search.

Possible values:

- `server`: Server-side execution mode. Default.
- `client`: Client-side execution mode.

**UrlContext**

A tool that can be used by the model to fetch URL context.

**type**: required `object`

Value: `url_context`

**response_format**: `ResponseFormat` or `ResponseFormat array`

Enforces that the generated response is a JSON object that complies with the JSON schema specified in this field.

**Possible Types:** {.api-ref-label}

**AudioResponseFormat**

Configuration for audio output format.

**type**: required `object`

Value: `audio`

**mime_type**: `string enum`

The MIME type of the audio output.

Possible values:

- `audio/mp3`: MP3 audio format.
- `audio/ogg_opus`: OGG Opus audio format.
- `audio/l16`: Raw PCM (L16) audio format.
- `audio/wav`: WAV audio format.
- `audio/alaw`: A-law audio format.
- `audio/mulaw`: Mu-law audio format.

**delivery**: `string enum`

The delivery mode for the audio output.

Possible values:

- `inline`: Audio data is returned inline in the response.
- `uri`: Audio data is returned as a URI.

**sample_rate**: `integer`

Sample rate in Hz.

**bit_rate**: `integer`

Bit rate in bits per second (bps). Only applicable for compressed formats (MP3, Opus).

**ImageResponseFormat**

Configuration for image output format.

**type**: required `object`

Value: `image`

**mime_type**: `string enum`

The MIME type of the image output.

Possible values:

- `image/jpeg`: JPEG image format.
- `image/png`: PNG image format.

**delivery**: `string enum`

The delivery mode for the image output.

Possible values:

- `inline`: Image data is returned inline in the response.
- `uri`: Image data is returned as a URI.

**aspect_ratio**: `string enum`

The aspect ratio for the image output.

Possible values:

- `1:1`: 1:1 aspect ratio.
- `2:3`: 2:3 aspect ratio.
- `3:2`: 3:2 aspect ratio.
- `3:4`: 3:4 aspect ratio.
- `4:3`: 4:3 aspect ratio.
- `4:5`: 4:5 aspect ratio.
- `5:4`: 5:4 aspect ratio.
- `9:16`: 9:16 aspect ratio.
- `16:9`: 16:9 aspect ratio.
- `21:9`: 21:9 aspect ratio.
- `1:8`: 1:8 aspect ratio.
- `8:1`: 8:1 aspect ratio.
- `1:4`: 1:4 aspect ratio.
- `4:1`: 4:1 aspect ratio.

**image_size**: `string enum`

The size of the image output.

Possible values:

- `512`: 512px image size.
- `1K`: 1K image size.
- `2K`: 2K image size.
- `4K`: 4K image size.
- `8K`: 8K image size.

**background**: `string enum`

Background transparency mode for the image output.

Possible values:

- `auto`: The model automatically decides whether the background is transparent or opaque based on the prompt. Supported when the output MIME type is `image/png`, `image/jpeg`, or unset (when unset, transparent images are returned as `image/png` and opaque images as `image/jpeg`).
- `transparent`: Generates an image with a transparent background. Supported when the output MIME type is `image/png` or unset (unset returns `image/png`); fails with `INVALID_ARGUMENT` when the output MIME type is `image/jpeg`.
- `opaque`: Generates an image with an opaque background.

**TextResponseFormat**

Configuration for text output format.

**type**: required `object`

Value: `text`

**mime_type**: `string enum`

The MIME type of the text output.

Possible values:

- `application/json`: JSON output format.
- `text/plain`: Plain text output format.

**schema**: `object`

The JSON schema that the output should conform to. Only applicable when mime_type is application/json. Supports a subset of JSON Schema. `minLength`, `maxLength`, `minProperties`, `maxProperties`, `uniqueItems`, `contains`, `minContains`, and `maxContains` are ignored and not enforced; validate these in your application. `minItems` and `maxItems` are enforced. Schemas that are too complex to enforce (for example, large `maxItems` on nested arrays) return a 400 INVALID_ARGUMENT error.

**VideoResponseFormat**

Configuration for video output format.

**type**: required `object`

Value: `video`

**delivery**: `string enum`

The delivery mode for the video output.

Possible values:

- `inline`: Video data is returned inline in the response.
- `uri`: Video data is returned as a URI.

**aspect_ratio**: `string enum`

The aspect ratio for the video output.

Possible values:

- `16:9`: 16:9 aspect ratio.
- `9:16`: 9:16 aspect ratio.

**duration**: `string`

The duration for the video output.

**resolution**: `string enum`

The video output resolution. Defaults to 720p.

Possible values:

- `360p`: 360p resolution.
- `720p`: 720p resolution.
- `1080p`: 1080p resolution.
- `4k`: 4K resolution.

**ResponseFormat array**

A list where each item is one of: `AudioResponseFormat`, `ImageResponseFormat`, `TextResponseFormat`, `VideoResponseFormat`.

**previous_interaction_id**: `string`

The ID of the previous interaction, if any.

**environment**: `EnvironmentConfig` or `string`

The environment configuration for the interaction. Can be an object specifying remote environment sources or a string referencing an existing environment ID.

**Possible Types:** {.api-ref-label}

**EnvironmentConfig**

Configuration for a custom environment.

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

**string**

A direct string value.

**environment_id**: `string`

Output only. The environment ID for the interaction. Only populated if environment config is set in the request.

**service_tier**: `ServiceTier`

The service tier for the interaction.

Possible values:

- `flex`: Flex service tier.
- `standard`: Standard service tier.
- `priority`: Priority service tier.

**webhook_config**: `WebhookConfig`

Optional. Webhook configuration for receiving notifications when the interaction completes.

**uris**: `string array`

Optional. If set, these webhook URIs will be used for webhook events instead of the registered webhooks.

**user_metadata**: `object`

Optional. The user metadata that will be returned on each event emission to the webhooks.

**safety_settings**: `SafetySetting array`

Safety settings for the interaction.

**type**: required `HarmCategory`

The type of harm category to be blocked.

Possible values:

- `hate_speech`: Content that promotes violence or incites hatred against individuals or groups based on certain attributes.
- `dangerous_content`: Content that promotes, facilitates, or enables dangerous activities.
- `harassment`: Abusive, threatening, or content intended to bully, torment, or ridicule.
- `sexually_explicit`: Content that contains sexually explicit material.
- `jailbreak`: Prompts designed to bypass safety filters.

**threshold**: required `string enum`

The threshold for blocking content. If the harm probability exceeds this threshold, the content will be blocked.

Possible values:

- `block_low_and_above`: Block content with a low harm probability or higher.
- `block_medium_and_above`: Block content with a medium harm probability or higher.
- `block_only_high`: Block content with a high harm probability.
- `off`: Turn off the safety filter entirely.

**method**: `string enum`

Optional. The method for blocking content. If not specified, the default behavior is to use the probability score.

Possible values:

- `severity`: The harm block method uses both probability and severity scores.
- `probability`: The harm block method uses the probability score.

**labels**: `object`

The labels with user-defined metadata for the request. Label keys and values can be no longer than 63 characters (Unicode codepoints) and can only contain lowercase letters, numeric characters, underscores, and dashes. International characters are allowed. Label values are optional. Label keys must start with a letter.

**continuation_token**: `string`

Opaque token to resume a long decode. Output: set when status is REQUIRES_CONTINUATION and decoding can be resumed. Input: pass the latest token back unchanged when creating the next interaction to continue decoding.

**stream**: `boolean`

Input only. Whether the interaction will be streamed.

**store**: `boolean`

Input only. Whether to store the response and request for later retrieval.

**background**: `boolean`

Input only. Whether to run the model interaction in the background.

**id**: required `string`

Output only. Identifier. The ID of the trigger.

**display_name**: `string`

Optional. The display name of the trigger.

**environment_id**: `string`

Optional. The environment ID for the trigger execution.

**max_consecutive_failures**: `integer`

Optional. The maximum number of consecutive failures allowed before the trigger is automatically paused (status becomes ERROR).

**execution_timeout_seconds**: `integer`

Optional. The execution timeout for the triggered interaction.

**consecutive_failure_count**: `integer`

Output only. The number of consecutive failures that have occurred since the last successful execution.

**create_time**: `string`

Output only. The time when the trigger was created.

**update_time**: `string`

Output only. The time when the trigger was last updated.

**last_run_time**: `string`

Output only. The time when the trigger was last run.

**next_run_time**: `string`

Output only. The time when the trigger is scheduled to run next.

**last_pause_time**: `string`

Output only. The time when the trigger was last paused.

**last_resume_time**: `string`

Output only. The time when the trigger was last resumed.

**previous_interaction_id**: `string`

Output only. The ID of the last interaction created by this trigger.

**status**: `string enum`

Output only. The current status of the trigger.

Possible values:

- `active`: The trigger is active and will fire on schedule.
- `paused`: The trigger is paused and will not fire.
- `error`: The trigger has entered an error state due to consecutive failures.

**Example response** {.example-heading}

```json
{
  "schedule": "string",
  "time_zone": "string",
  "interaction": {
    "agent": "deep-research-preview-04-2026",
    "input": {
      "type": "audio",
      "data": "string",
      "uri": "string",
      "channels": 0,
      "sample_rate": 0,
      "processing": {
        "type": "static",
        "start_offset": "string",
        "end_offset": "string"
      },
      "mime_type": "audio/wav"
    },
    "agent_config": {
      "type": "antigravity",
      "model": "string",
      "max_total_tokens": "string"
    },
    "id": "string",
    "status": "in_progress",
    "created": "string",
    "updated": "string",
    "system_instruction": "string",
    "tools": [
      {
        "type": "code_execution"
      }
    ],
    "response_format": {
      "type": "audio",
      "mime_type": "audio/mp3",
      "delivery": "inline",
      "sample_rate": 0,
      "bit_rate": 0
    },
    "previous_interaction_id": "string",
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
            "domain": "...",
            "transform": "...",
            "credential": "..."
          }
        ]
      },
      "environment_id": "string",
      "env": {},
      "mode": "on_demand",
      "custom_config": {}
    },
    "environment_id": "string",
    "service_tier": "flex",
    "webhook_config": {
      "uris": [
        "string"
      ],
      "user_metadata": {}
    },
    "safety_settings": [
      {
        "type": "hate_speech",
        "threshold": "block_low_and_above",
        "method": "severity"
      }
    ],
    "labels": {},
    "continuation_token": "string",
    "stream": true,
    "store": true,
    "background": true
  },
  "id": "string",
  "display_name": "string",
  "environment_id": "string",
  "max_consecutive_failures": 0,
  "execution_timeout_seconds": 0,
  "consecutive_failure_count": 0,
  "create_time": "string",
  "update_time": "string",
  "last_run_time": "string",
  "next_run_time": "string",
  "last_pause_time": "string",
  "last_resume_time": "string",
  "previous_interaction_id": "string",
  "status": "active"
}
```

