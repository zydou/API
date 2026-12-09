> ## AI Agent Context
> - Full documentation index: https://aistudio.google.com/llms.txt
> - Gemini Docs MCP server (consistent live info): https://gemini-api-docs-mcp.dev
> - Coding agent skills & setup guide: https://aistudio.google.com/docs/coding-agents.md
> - Step-by-step agent setup instructions: https://aistudio.google.com/docs/agent-setup-prompt.md

# Lyria RealTime experimental

{% callout type="caution" %}
  Lyria RealTime (`lyria-realtime-exp`) is
  [deprecated](/docs/deprecations#lyria-preview-models) and will shut down on
  December 15, 2026. Starting on that date, it will no longer be available in the
  Gemini API or Google AI Studio. API requests won't automatically reroute. Live
  Music sessions will fail with WebSocket close errors, and REST calls to
  `lyria-realtime-exp` will return HTTP `4xx` errors.

  The [Live Music API](/api-reference/live-music) (`BidiGenerateMusic` endpoint)
  supports only the `lyria-realtime-exp` model. Real-time streaming music
  generation will end, and the Google GenAI SDK `live.music.connect` methods will
  no longer work on the same date.

  Remove or disable calls to `lyria-realtime-exp` before December 15, 2026. For
  non-real-time music generation, use the [`lyria-3.5`](/docs/models/lyria-3.5) or
  [`lyria-3-clip-preview`](/docs/models/lyria-3-clip-preview) models. See
  [Generate music with Lyria 3.5](/docs/music-generation).

{% /callout %}

Lyria RealTime (`lyria-realtime-exp`) is a deprecated experimental model for
real-time streaming music generation. The model will shut down on December 15,
2026. It streams 48 kHz stereo PCM audio over WebSockets with weighted prompt
steering. It generates instrumental audio by default and supports an optional
`VOCALIZATION` generation mode.

## Documentation  {% id="documentation" %}

The
[Real-time music generation using Lyria RealTime](/docs/realtime-music-generation)
guide remains available for reference before shutdown on December 15, 2026.
For non-real-time music generation alternatives using the
[`lyria-3.5`](/docs/models/lyria-3.5) and
[`lyria-3-clip-preview`](/docs/models/lyria-3-clip-preview) models, see
[Generate music with Lyria 3.5](/docs/music-generation).

## lyria-realtime-exp  {% id="lyria-realtime-exp" %}

{% table variant="model" %}
  * Property
  * Description

  ---

  *     {% section class="model-property" %}
  {% icon name="id_card" /%}Model code

    {% /section %}

  * **Gemini API**
    `lyria-realtime-exp`

  ---

  *     {% section class="model-property" %}
  {% icon name="save" /%}Supported data types

    {% /section %}

  * **Input**
    Text (Weighted prompts)
    **Output**
    Audio (Raw 16-bit PCM)

  ---

  *     {% section class="model-property" %}
  {% icon name="token_auto" /%}Streaming limits

    {% /section %}

  * **Sample rate**
    48kHz (Stereo)
    **Control latency**
    Maximum 2 seconds

  ---

  *     {% section class="model-property" %}
  {% icon name="123" /%}Versions

    {% /section %}

  * Read the [model version patterns](/docs/models#model-versions) for more details.
    Deprecated (Experimental): `lyria-realtime-exp` (shuts down on December 15, 2026, with no automatic rerouting)

  ---

  *     {% section class="model-property" %}
  {% icon name="calendar_month" /%}Latest update

    {% /section %}

  * May 2025
{% /table %}

