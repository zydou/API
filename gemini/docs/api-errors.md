> ## AI Agent Context
> - Full documentation index: https://aistudio.google.com/llms.txt
> - Gemini Docs MCP server (consistent live info): https://gemini-api-docs-mcp.dev
> - Coding agent skills & setup guide: https://aistudio.google.com/docs/coding-agents.md
> - Step-by-step agent setup instructions: https://aistudio.google.com/docs/agent-setup-prompt.md

# API errors

This page provides a reference for all Interactions API error codes, describes the
error response format, and explains how the API delivers errors for different request types.

## Standard API error codes {#api-error-codes}

These general request-level error codes correspond to standard HTTP status codes.
Use the `code` field in your application logic to handle errors programmatically.

| Code | HTTP Status | Description | Recommended action |
| :--- | :--- | :--- | :--- |
| `invalid_request` | 400 Bad Request | The request payload is malformed or contains invalid parameters. | Check your request syntax and parameters against the [API reference](/api-reference/interactions-api). |
| `failed_precondition` | 400 Bad Request | The request cannot be processed because a prerequisite is not met (for example, disabled billing). | Verify project billing status or account prerequisites. |
| `out_of_range` | 416 Requested Range Not Satisfiable | Request parameter is outside the valid range. | Check parameter values and limits. |
| `parameter_unknown` | 400 Bad Request | The request contains an unknown parameter. | Remove the unrecognized parameter and retry. |
| `authentication` | 401 Unauthorized | The API key is missing, invalid, or expired. | Verify your [API key](/docs/api-key). |
| `payment_required` | 402 Payment Required | Your Prepay credit balance is depleted. | [Add credits](/docs/billing#buy-credits) to your billing account, or turn on [auto-reload](/docs/billing#auto-reload). Don't retry: the request won't succeed until credits are added. |
| `permission_denied` | 403 Forbidden | Your API key lacks permission for this resource, or your project is restricted or requires verification or billing changes. | Check your API key permissions, [verification status](/docs/verification), and billing status. See [Project restricted or unavailable](/docs/troubleshooting#project-unavailable). |
| `not_found` | 404 Not Found | The requested resource was not found. | Verify the resource path and parameters. |
| `model_not_found` | 404 Not Found | The specified model was not found. | Verify the model name or fall back to a different model. |
| `already_exists` | 409 Conflict | The entity you attempted to create already exists. | Check if the resource already exists before re-creating. |
| `aborted` | 409 Conflict | The operation was aborted due to a conflict, concurrency check failure, or Live API session termination (such as the 120-second client inactivity timeout). | For REST calls, retry at a higher application level. For Live API sessions, see [Live API WebSocket close codes](/docs/api-errors#live-api-websocket-close-codes). |
| `rate_limit_exceeded` | 429 Too Many Requests | You have exceeded the per-minute or per-second request or token limit. | Wait and retry with exponential backoff. |
| `quota_exceeded` | 429 Too Many Requests | You have exceeded your daily quota. | Wait until the quota resets or request a quota increase. |
| `too_many_requests` | 429 Too Many Requests | You have made too many requests in a short period of time. | Wait and retry with exponential backoff. |
| `cancelled` | 499 Client Closed Request | The client cancelled the request before it completed. | No action needed. This usually means the client disconnected. |
| `api_error` | 500 Internal Server Error | An unexpected error occurred on the server. | Retry the request. If it persists, contact support. |
| `unimplemented` | 501 Not Implemented | The operation or feature is not implemented or supported. | Check API capabilities or switch to a supported feature. |
| `service_unavailable` | 503 Service Unavailable | The service is temporarily overloaded or down. | Wait and retry with exponential backoff. |
| `deadline_exceeded` | 504 Gateway Timeout | The request didn't finish within the deadline. | Remove or increase client deadline setting to use the server default. |

> **Note:**
> 
> Any error code not listed above falls back to the `snake_case` version of the HTTP status.

## Generation blocked codes {#generation-blocked-codes}

These error codes indicate that policy, safety, or content restrictions blocked the model's output. When you receive one of these codes, modify your input and retry.

| Code | Description |
| :--- | :--- |
| `safety` | Safety violations (harmful content) blocked the request. |
| `recitation` | Copyright or recitation restrictions blocked the request. |
| `language` | An unsupported language blocked the request. |
| `prohibited_content` | Prohibited content guidelines blocked the request. |
| `spii` | Sensitive Personally Identifiable Information restrictions blocked the request. |
| `blocklist` | Prohibited terms on a blocklist blocked the request. |
| `image_safety` | Safety violations blocked image generation. |
| `image_prohibited_content` | Prohibited content guidelines blocked image generation. |
| `image_recitation` | Copyright or recitation restrictions blocked image generation. |
| `image_other` | Unspecified reasons blocked image generation. |
| `content_blocked` | An unspecified policy reason blocked the request. |

## Generation error codes {#generation-error-codes}

These error codes indicate a structural issue with the model's generated output (such as a malformed function call or an undeclared tool call).

| Code | Description |
| :--- | :--- |
| `malformed_function_call` | The model produced a function call that could not be parsed. |
| `malformed_tool_call` | The model produced a tool call that could not be parsed. |
| `unexpected_tool_call` | The model called a tool that was not declared in the request. |
| `no_image` | The model was unable to generate an image. |
| `too_many_tool_calls` | The model generated more tool calls than allowed. |
| `missing_thought_signature` | The response is missing a required thought signature. |

## Error response format {#error-schema}

All errors from the Interactions API return an `error` object containing a `code` and `message`. For example, passing an unsupported tool type returns:

```json
{
  "error": {
    "code": "invalid_request",
    "message": "The value 'invalid_tool_type_xyz' is not supported for 'type' at 'tools[0]'. Supported values: 'function', 'code_execution', 'mcp_server', 'filesystem', 'google_maps', 'google_search', 'bash', 'computer_use', 'file_search', 'url_context'."
  }
}
```

| Field | Type | Description |
| :--- | :--- | :--- |
| `code` | string | A machine-readable error code in `snake_case`. |
| `message` | string | A human-readable description of what went wrong. |

## How errors are delivered {#error-delivery}

The API delivers errors differently depending on whether you make a standard HTTP request or a streaming (SSE) request.

### Standard HTTP requests {#http-errors}

For standard (non-streaming) requests, the API sets the HTTP response status code (such as `400 Bad Request`, `401 Unauthorized`, or `429 Too Many Requests`) and returns an `error` object in the JSON response body:

```json
{
  "error": {
    "code": "invalid_request",
    "message": "The value 'invalid_tool_type_xyz' is not supported for 'type' at 'tools[0]'."
  }
}
```

### Streaming (SSE) requests {#sse-errors}

For streaming requests (`stream: true`), the API sends error events over the Server-Sent Events (SSE) stream with `event_type` set to `"error"`. The `error` field contains the same `code` and `message` structure:

```json
{
  "event_type": "error",
  "error": {
    "code": "not_found",
    "message": "Failed to get completed interaction: Result not found."
  }
}
```

For the full SSE event schema, see the [Interactions API Reference](/api-reference/interactions-api).

### Live Interactions API (WebRTC and WebSocket) {#live-interactions-errors}

On the [Live Interactions API](/docs/live-api/live-interactions) (`gemini-live-1` and `gemini-live-duplex-1`), protocol and runtime errors arrive as JSON `error` events over the WebSocket or the WebRTC `"events"` DataChannel. Before planned server restarts, the server emits `interaction.requires_reconnection` before closing cleanly with WebSocket code `1000`. On `gemini-live-1`, idle connections suspend the underlying model stream automatically and resume on new client input (retaining detached state up to 1 hour). On `gemini-live-duplex-1`, idle or detached sessions terminate after the 60-second `session_idle_timeout`, so direct WebSocket clients must keep streaming continuous zero-PCM `input.audio.append` chunks (see [Direct WebSocket requirements](/docs/live-api/duplex#websocket-keepalive)).

## Live API WebSocket close codes {#live-api-websocket-close-codes}

The [Live API](/docs/live-api) (`BidiGenerateContent` / `BidiGenerateContentConstrained`) communicates over persistent WebSockets and maps backend HTTP/gRPC statuses to standard RFC 6455 WebSocket close codes. Always handle `onclose` and `onerror` callbacks (or `APIError` exceptions in Python) and inspect both the close `code` and `reason`.

| WebSocket Close Code | Name | Mapped HTTP / gRPC Statuses | Common Live API causes | Recommended action |
| :--- | :--- | :--- | :--- | :--- |
| `1000` | Normal Closure | `200 OK`, `499 CANCELLED` | Normal client-initiated close (`session.close()`, `websocket.close(1000)`) or clean server stream completion. | No error. Open a new session when needed. |
| `1006` | Abnormal Closure | Transport disconnect (no close frame) | Network interruption, intermediate proxy disconnect, or abrupt TCP close without a WebSocket close handshake. | Reconnect with exponential backoff. Pass the latest resumption token if [session resumption](/docs/live-api/session-management#session-resumption) is enabled. |
| `1007` | Invalid Frame Payload Data | `400 INVALID_ARGUMENT`, `400 FAILED_PRECONDITION` | Malformed JSON or unsupported setup/runtime parameter (for example, invalid BCP-47 `targetLanguageCode`, unsupported voice ID, or text input sent to an audio-only model like `gemini-4-live-translate`). | Fix the setup payload or input modality before reconnecting. Do not retry the same invalid request. |
| `1008` | Policy Violation | `401 UNAUTHENTICATED`, `403 PERMISSION_DENIED`, `404 NOT_FOUND`, `409 ABORTED`, `409 ALREADY_EXISTS`, `412 Precondition Failed`, `501 UNIMPLEMENTED` | **Client inactivity timeout** (120 seconds; `"Session closed due to client inactivity."`, `409 ABORTED`), unheeded `GoAway` past drain deadline on models such as `gemini-4-live-translate` and `gemini-3.1-flash-live-preview` (`409 ABORTED`), invalid/expired API key or ephemeral token, unsupported model/region, or duplicate concurrent session on the same resumption handle (`409 ALREADY_EXISTS`). | Inspect the close `reason`. For inactivity timeouts, close sessions during pauses and reconnect on demand ([inactivity timeout guide](/docs/live-api/session-management#inactivity-timeout)). For auth/config errors, verify credentials and model access. |
| `1011` | Internal Error | `429 RESOURCE_EXHAUSTED`, `500 INTERNAL`, `503 UNAVAILABLE`, `504 DEADLINE_EXCEEDED` | Session exceeded maximum duration or unheeded `GoAway` past drain deadline on models such as `gemini-live-1` and `gemini-4-live` (`504 DEADLINE_EXCEEDED`), rate/quota limit exceeded, or transient server error. | Wait and reconnect with exponential backoff; verify [rate limits](/docs/rate-limits) and handle [`GoAway`](/docs/live-api/session-management#goaway-message) notices before max session duration. |

### Live API `409` (`ABORTED` and `ALREADY_EXISTS`) conditions {#live-api-409-aborted}

In API logs and telemetry for Live API sessions, HTTP `409` (delivered over WebSockets as close code `1008`) occurs in these main scenarios:

* **Client inactivity timeout (120 seconds; `409 ABORTED`):** No post-setup client messages (or active model output after client input) arrived within the 120-second timeout window. Closes immediately with `1008` (`"Session closed due to client inactivity."`) and **no `GoAway` message**. Protocol-level WebSocket Ping/Pong frames do not reset this timer. See [Client inactivity timeout](/docs/live-api/session-management#inactivity-timeout).
* **Session deadline after `GoAway` (`409 ABORTED` / `504 DEADLINE_EXCEEDED`):** Remaining connected past the `timeLeft` drain window signaled in a [`GoAway`](/docs/live-api/session-management#goaway-message) message closes with `409 ABORTED` (WebSocket `1008`) on models such as `gemini-4-live-translate` and `gemini-3.1-flash-live-preview`, or `504 DEADLINE_EXCEEDED` (WebSocket `1011`) on models such as `gemini-live-1` and `gemini-4-live`.
* **Concurrent session conflict (`409 ALREADY_EXISTS`):** A second connection attempted to attach to an already active session resumption handle on conversational Live models.

## What's next {#whats-next}

* [API troubleshooting](/docs/troubleshooting): Resolve common issues and error scenarios.
* [Rate limits](/docs/rate-limits): Learn about request limits and quota handling.

