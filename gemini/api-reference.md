> ## AI Agent Context
> - Full documentation index: https://aistudio.google.com/llms.txt
> - Gemini Docs MCP server (consistent live info): https://gemini-api-docs-mcp.dev
> - Coding agent skills & setup guide: https://aistudio.google.com/docs/coding-agents.md
> - Step-by-step agent setup instructions: https://aistudio.google.com/docs/agent-setup-prompt.md

# Gemini API reference

The Gemini API provides unary REST, streaming, and real-time WebSocket endpoints
for Gemini models and managed agents. Start new projects with the
[Interactions API](/api-reference/interactions-api), or follow the
[Get started guide](/docs/get-started) to send your first request.

For client libraries and editor tooling, see
[SDK references](/api-reference#sdk-references),
[Gemini API libraries](/docs/libraries),
[Gemini API CLI](/docs/cli), or
[Coding agent setup](/docs/coding-agents).

> **Note:**
> 
> The latest Gemini API SDKs default to API version `v1`. Some features, such as
> the Live API and speech generation, are only available in `v1beta`. See
> [API versions](/api-reference/api-versions).

## Base URL and authentication {#authentication}

**To authenticate**, pass your [API key](/docs/api-key) in the `x-goog-api-key`
header (or set `GEMINI_API_KEY` when using an SDK).

**To call an endpoint**, send HTTPS requests to
`https://generativelanguage.googleapis.com/{version}/{endpoint}` using
[`v1beta` or `v1`](/api-reference/api-versions).

| Setting | Value |
| :--- | :--- |
| Base URL | `https://generativelanguage.googleapis.com` |
| WebSocket | `wss://generativelanguage.googleapis.com/ws/...` |
| Authentication | `x-goog-api-key: $GEMINI_API_KEY` |
| Versions | `v1beta` (new features and agents), `v1` (stable) |

[Get API key](https://aistudio.google.com/apikey)

REST

```bash
curl -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemini-4-hydrogen",
    "input": "Explain how TCP congestion control works in two sentences."
  }'
```

Agents

```bash
# Set up your coding agent with these tools

# Search live docs with the MCP server
npx add-mcp "https://gemini-api-docs-mcp.dev"

# Add skills for current SDK syntax and rules
npx skills add google-gemini/gemini-skills --skill gemini-api-dev

# In Antigravity, install both with one plugin
agy plugin install https://github.com/google-gemini/gemini-skills

# Fetch any reference page as clean Markdown
curl -H "Accept: text/markdown" \
  "https://aistudio.google.com/api-reference/interactions-api"
```

## API endpoints {#primary-endpoints}

Start with a core surface below, browse endpoints by category, or view every
REST operation on one page in [All methods](/api-reference/all-methods).

[Interactions API](/api-reference/interactions-api) — POST /v1beta/interactions — Default endpoint for text, multimodal prompts, thinking, tools, stateful turns, and agents.

[Live API](/api-reference/live) — WSS BidiGenerateContent — Low-latency WebSocket sessions for real-time voice and video.

[Agents and automation](/api-reference/agents) — POST /v1beta/agents — Configure reusable agents, provision sandboxes, schedule cron runs, and register webhooks.

[All REST methods](/api-reference/all-methods) — /api-reference/all-methods — Single-page index of every REST operation across all Gemini API services.

Core and real-time

<table>
<thead>
<tr>
<th>

API

</th>
<th>

Endpoint

</th>
<th>

Description

</th>
</tr>
</thead>
<tbody>
<tr>
<th>

[Interactions API](/api-reference/interactions-api)

</th>
<th>

`POST` `/v1beta/interactions`

</th>
<th>

Text, multimodal prompts, thinking, tools, stateful turns, background jobs, and SSE streaming.

</th>
</tr>
<tr>
<td>

[Decisions API](/api-reference/decisions)

</td>
<td>

`POST` `/v1beta/decisions`

</td>
<td>

Calibrated yes/no, choice, and rubric score evaluations over text and multimodal inputs with zero output tokens.

</td>
</tr>
<tr>
<td>

[Live API](/api-reference/live)

</td>
<td>

`WSS` `BidiGenerateContent`

</td>
<td>

Low-latency WebSocket session for bidirectional voice, video, and tool calling.

</td>
</tr>
<tr>
<td>

[Models API](/api-reference/models)

</td>
<td>

`GET` `/v1beta/models`

</td>
<td>

List models, inspect token limits, or run media predictions ([`predict`](/api-reference/models/predict), [`predictLongRunning`](/api-reference/models/predict-long-running)).

</td>
</tr>
</tbody>
</table>

Agents and automation

<table>
<thead>
<tr>
<th>

API

</th>
<th>

Endpoint

</th>
<th>

Description

</th>
</tr>
</thead>
<tbody>
<tr>
<th>

[Agents](/api-reference/agents)

</th>
<th>

`POST` `/v1beta/agents`

</th>
<th>

Create, retrieve, list, and delete reusable agent configurations.

</th>
</tr>
<tr>
<td>

[Environments](/api-reference/environments)

</td>
<td>

`POST` `/v1beta/environments`

</td>
<td>

Provision isolated remote sandboxes and manage workspace files for agent runs.

</td>
</tr>
<tr>
<td>

[Triggers](/api-reference/triggers)

</td>
<td>

`POST` `/v1beta/triggers`

</td>
<td>

Schedule recurring cron runs or invoke agent triggers on demand.

</td>
</tr>
<tr>
<td>

[Webhooks](/api-reference/webhooks)

</td>
<td>

`POST` `/v1beta/webhooks`

</td>
<td>

Register callback URLs and rotate signing secrets for background events.

</td>
</tr>
<tr>
<td>

[Credentials](/api-reference/credentials)

</td>
<td>

`POST` `/v1beta/credentials`

</td>
<td>

Store and manage external service credentials used by agents and tools.

</td>
</tr>
</tbody>
</table>

Data, audio, and scale

<table>
<thead>
<tr>
<th>

API

</th>
<th>

Endpoint

</th>
<th>

Description

</th>
</tr>
</thead>
<tbody>
<tr>
<th>

[Files API](/api-reference/files)

</th>
<th>

`POST` `/v1beta/files`

</th>
<th>

Upload and manage large audio, image, video, and document files for prompts.

</th>
</tr>
<tr>
<td>

[File Search](/api-reference/file-search/file-search-stores)

</td>
<td>

`POST` `/v1beta/fileSearchStores`

</td>
<td>

Chunk, index, and query [documents](/api-reference/file-search/documents) for managed retrieval grounding.

</td>
</tr>
<tr>
<td>

[Caching](/api-reference/caching)

</td>
<td>

`POST` `/v1beta/cachedContents`

</td>
<td>

Pin shared prompt context on supported models to reduce repeated input cost.

</td>
</tr>
<tr>
<td>

[Voices](/api-reference/voices)

</td>
<td>

`POST` `/v1beta/voices`

</td>
<td>

Create and manage custom prompted or replicated voices for text-to-speech.

</td>
</tr>
<tr>
<td>

[Batch API](/api-reference/batch-api)

</td>
<td>

`POST` `/v1beta/batches`

</td>
<td>

Submit asynchronous content generation and embedding jobs at lower cost.

</td>
</tr>
<tr>
<td>

[Embeddings](/api-reference/embeddings)

</td>
<td>

`POST` `/v1beta/models/{model}:embedContent`

</td>
<td>

Generate vector embeddings for semantic search, classification, and clustering.

</td>
</tr>
<tr>
<td>

[Tokens](/api-reference/tokens)

</td>
<td>

`POST` `/v1beta/models/{model}:countTokens`

</td>
<td>

Count input tokens before sending a request.

</td>
</tr>
</tbody>
</table>

Legacy (generateContent)

Start new projects on the [Interactions API](/api-reference/interactions-api) or
follow the [Migration guide](/docs/migrate-to-interactions). Existing
integrations remain supported on the endpoints below.

<table>
<thead>
<tr>
<th>

API

</th>
<th>

Endpoint

</th>
<th>

Description

</th>
</tr>
</thead>
<tbody>
<tr>
<th>

[`generateContent`](/api-reference/generate-content/generate-content)

</th>
<th>

`POST` `/v1beta/models/{model}:generateContent`

</th>
<th>

Unary text and multimodal generation for existing `generateContent` integrations.

</th>
</tr>
<tr>
<td>

[`streamGenerateContent`](/api-reference/generate-content/stream-generate-content)

</td>
<td>

`POST` `/v1beta/models/{model}:streamGenerateContent`

</td>
<td>

Server-sent event streaming for existing `generateContent` integrations.

</td>
</tr>
<tr>
<td>

[`createToken`](/api-reference/generate-content/create-token)

</td>
<td>

`POST` `/v1alpha/auth_tokens`

</td>
<td>

Provision short-lived ephemeral authentication tokens for client-side Live API sessions.

</td>
</tr>
</tbody>
</table>

## SDK references {#sdk-references}

Generated client, method, and type documentation for the official Google GenAI
SDKs.

[Python](https://googleapis.github.io/python-genai/) — pip install google-genai — Reference for the google-genai Python SDK, including sync and async clients.

[TypeScript and JavaScript](https://googleapis.github.io/js-genai/) — npm install @google/genai — Reference for the @google/genai SDK for Node.js and TypeScript.

[Go](https://pkg.go.dev/google.golang.org/genai) — go get google.golang.org/genai — Package reference for google.golang.org/genai on pkg.go.dev.

[Java](https://googleapis.github.io/java-genai/javadoc/) — com.google.genai:google-genai — Javadoc reference for the com.google.genai Java SDK.

[C# (.NET)](https://googleapis.github.io/dotnet-genai/) — dotnet add package Google.GenAI — Reference for the Google.GenAI .NET SDK.

[Installation and migration](/docs/libraries) — /docs/libraries — Install SDK packages, configure environment variables, or migrate from legacy libraries.

