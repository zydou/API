> ## AI Agent Context
> - Full documentation index: https://aistudio.google.com/llms.txt
> - Gemini Docs MCP server (consistent live info): https://gemini-api-docs-mcp.dev
> - Coding agent skills & setup guide: https://aistudio.google.com/docs/coding-agents.md
> - Step-by-step agent setup instructions: https://aistudio.google.com/docs/agent-setup-prompt.md

# Live Music API - WebSockets API reference

{% callout type="caution" %}
  The Live Music API (`BidiGenerateMusic` endpoint) and its only model,
  [`lyria-realtime-exp`](/docs/models/lyria-realtime-exp), are
  [deprecated](/docs/deprecations#lyria-preview-models) and will shut down on
  December 15, 2026. Starting on that date, Live Music API sessions will fail with
  WebSocket close errors. The API won't automatically reroute requests.

  Remove or disable Live Music API and Google GenAI SDK `live.music.connect` calls
  before December 15, 2026. There is no drop-in real-time streaming replacement.

  For non-real-time music generation, use the
  [`lyria-3.5`](/docs/models/lyria-3.5) or
  [`lyria-3-clip-preview`](/docs/models/lyria-3-clip-preview) models. See
  [Generate music with Lyria 3.5](/docs/music-generation).

{% /callout %}

Lyria RealTime music generation uses a persistent, bidirectional,
low-latency streaming connection using
[WebSockets](https://en.wikipedia.org/wiki/WebSocket). In this section,
you'll find additional details regarding the WebSockets API.

## Methods  {% id="methods" %}

{% table %}
  * Method
  * Endpoint

  ---

  * [Starting a Live Music session](/api-reference/live-music/bidi-generate-music)
  *     {% mark class="http-wss" %}{% icon name="sync_alt" /%}`WSS`{% /mark %} `/ws/google.ai.generativelanguage.v1beta.GenerativeService.BidiGenerateMusic`

    Opens a WebSocket session that streams music generated in real time from your prompts and playback controls.

{% /table %}

## Data Models  {% id="data-models" %}

### AudioChunk  {% id="AudioChunk" %}

Representation of an audio chunk.

**Properties:**

{% section class="api-ref-property-list" %}
  {% details %}
  {% summary %}
  **content**: `Union type`

  {% /summary %}

  Union field `content` can be only one of the following:

  **data**: `string`

  Raw bytes of the audio chunk.

  {% /details %}

  {% hr /%}

  **mimeType**: `string`

  The MIME type of the content of the audio chunk, such as "audio/wav".

  {% hr /%}

  **sourceMetadata**: [`SourceMetadata`](/api-reference/live-music#SourceMetadata)

  Output only. Prompts and config used for generating this audio chunk.

{% /section %}

### BidiGenerateMusicClientContent  {% id="BidiGenerateMusicClientContent" %}

User input to start or steer the music.

**Properties:**

{% section class="api-ref-property-list" %}
  **weightedPrompts**: {% mark %}required{% /mark %} [`WeightedPrompt`](/api-reference/live-music#WeightedPrompt) `array`

  Weighted prompts as the model input.

{% /section %}

### BidiGenerateMusicClientMessage  {% id="BidiGenerateMusicClientMessage" %}

Messages sent by the client in the BidiGenerateMusic call.

**Properties:**

{% section class="api-ref-property-list" %}
  {% details %}
  {% summary %}
  **messageType**: `Union type`

  {% /summary %}

  Union field `messageType` can be only one of the following:

  **setup**: [`BidiGenerateMusicSetup`](/api-reference/live-music#BidiGenerateMusicSetup)

  Optional. Session configuration sent in the first and only first client message.

  **clientContent**: [`BidiGenerateMusicClientContent`](/api-reference/live-music#BidiGenerateMusicClientContent)

  Optional. Weighted prompts and music generation configs as the input of music generation.

  **musicGenerationConfig**: [`BidiGenerateMusicGenerationConfig`](/api-reference/live-music#BidiGenerateMusicGenerationConfig)

  Optional. Configuration for music generation.

  {% details %}
  {% summary %}
  **playbackControl**: [`BidiGenerateMusicPlaybackControl`](/api-reference/live-music#BidiGenerateMusicPlaybackControl)

  Optional. Playback control signal for the music generation.

  {% /summary %}

  Possible values:

  - `PLAYBACK_CONTROL_UNSPECIFIED`: This value is unused.
  - `PLAY`: Start generating the music.
  - `PAUSE`: Hold the music generation. Use PLAY to resume from the current position.
  - `STOP`: Stop the music generation and reset the context (prompts retained). Use PLAY to restart the music generation.
  - `RESET_CONTEXT`: Reset the context (prompts retained) without stopping the music generation.

  {% /details %}

  {% /details %}

{% /section %}

### BidiGenerateMusicFilteredPrompt  {% id="BidiGenerateMusicFilteredPrompt" %}

Filtered prompt with reason.

**Properties:**

{% section class="api-ref-property-list" %}
  {% details %}
  {% summary %}
  **prompt**: `Union type`

  The prompt that was filtered.

  {% /summary %}

  Union field `prompt` can be only one of the following:

  **text**: `string`

  Optional. Text prompt.

  {% /details %}

  {% hr /%}

  **filteredReason**: `string`

  Output only. The reason why the prompt was filtered.

{% /section %}

### BidiGenerateMusicGenerationConfig  {% id="BidiGenerateMusicGenerationConfig" %}

Configuration for music generation.

**Properties:**

{% section class="api-ref-property-list" %}
  **temperature**: `number`

  Optional. Controls the variance in audio generation. Higher values produce higher variance. Range is [0.0, 3.0]. Default is 1.1.

  {% hr /%}

  **topK**: `integer`

  Optional. Controls how the model selects tokens for output. Samples the topK tokens with the highest probabilities. Range is [1, 1000]. Default is 40.

  {% hr /%}

  **seed**: `integer`

  Optional. Seeds audio generation. If not set, the request uses a randomly generated seed.

  {% hr /%}

  **guidance**: `number`

  Optional. Controls how closely the model follows prompts. Higher guidance follows more closely, but will make transitions more abrupt. Range is [0.0, 6.0]. Default is 4.0.

  {% hr /%}

  **bpm**: `integer`

  Optional. Beats per minute. Range is [60, 200].

  {% hr /%}

  **density**: `number`

  Optional. Density of sounds. Range is [0.0, 1.0].

  {% hr /%}

  **brightness**: `number`

  Optional. Higher value produces brighter audio. Range is [0.0, 1.0].

  {% hr /%}

  {% details %}
  {% summary %}
  **scale**: `string enum`

  Optional. Scale of the generated music.

  {% /summary %}

  Possible values:

  - `SCALE_UNSPECIFIED`: Default value. This value is unused.
  - `C_MAJOR_A_MINOR`: C major or A minor
  - `D_FLAT_MAJOR_B_FLAT_MINOR`: D flat major or B flat minor
  - `D_MAJOR_B_MINOR`: D major or B minor
  - `E_FLAT_MAJOR_C_MINOR`: E flat major or C minor
  - `E_MAJOR_D_FLAT_MINOR`: E major or D flat minor
  - `F_MAJOR_D_MINOR`: F major or D minor
  - `G_FLAT_MAJOR_E_FLAT_MINOR`: G flat major or E flat minor
  - `G_MAJOR_E_MINOR`: G major or E minor
  - `A_FLAT_MAJOR_F_MINOR`: A flat major or F minor
  - `A_MAJOR_G_FLAT_MINOR`: A major or G flat minor
  - `B_FLAT_MAJOR_G_MINOR`: B flat major or G minor
  - `B_MAJOR_A_FLAT_MINOR`: B major or A flat minor

  {% /details %}

  {% hr /%}

  **muteBass**: `boolean`

  Optional. The audio output should not contain bass.

  {% hr /%}

  **muteDrums**: `boolean`

  Optional. The audio output should not contain drums.

  {% hr /%}

  **onlyBassAndDrums**: `boolean`

  Optional. The audio output should only contain bass and drums.

  {% hr /%}

  {% details %}
  {% summary %}
  **musicGenerationMode**: `string enum`

  Optional. The mode of music generation. Default is QUALITY.

  {% /summary %}

  Possible values:

  - `MUSIC_GENERATION_MODE_UNSPECIFIED`: This value is unused.
  - `QUALITY`: This mode steers text prompts to regions of latent space with higher quality music.
  - `DIVERSITY`: This mode steers text prompts to regions of latent space with a larger diversity of music.
  - `VOCALIZATION`: This mode steers text prompts to regions of latent space more likely to generate vocal music.

  {% /details %}

{% /section %}

### BidiGenerateMusicPlaybackControl  {% id="BidiGenerateMusicPlaybackControl" %}

**Possible values:**

- `PLAYBACK_CONTROL_UNSPECIFIED`: This value is unused.
- `PLAY`: Start generating the music.
- `PAUSE`: Hold the music generation. Use PLAY to resume from the current position.
- `STOP`: Stop the music generation and reset the context (prompts retained). Use PLAY to restart the music generation.
- `RESET_CONTEXT`: Reset the context (prompts retained) without stopping the music generation.

### BidiGenerateMusicServerContent  {% id="BidiGenerateMusicServerContent" %}

Incremental server update generated by the model in response to client
messages.

Content is generated as quickly as possible, and not in real time. Clients
may choose to buffer and play it out in real time.

**Properties:**

{% section class="api-ref-property-list" %}
  **audioChunks**: [`AudioChunk`](/api-reference/live-music#AudioChunk) `array`

  Output only. Audio chunks that the model has generated.

{% /section %}

### BidiGenerateMusicServerMessage  {% id="BidiGenerateMusicServerMessage" %}

Response message for the BidiGenerateMusic call.

**Properties:**

{% section class="api-ref-property-list" %}
  {% details %}
  {% summary %}
  **messageType**: `Union type`

  The type of the message.

  {% /summary %}

  Union field `messageType` can be only one of the following:

  **setupComplete**: [`BidiGenerateMusicSetupComplete`](/api-reference/live-music#BidiGenerateMusicSetupComplete)

  Output only. Sent in response to a [`BidiGenerateMusicSetup`](/api-reference/live-music#BidiGenerateMusicSetup) message from the client when setup is complete.

  **serverContent**: [`BidiGenerateMusicServerContent`](/api-reference/live-music#BidiGenerateMusicServerContent)

  Output only. Content generated by the model in response to client messages.

  **filteredPrompt**: [`BidiGenerateMusicFilteredPrompt`](/api-reference/live-music#BidiGenerateMusicFilteredPrompt)

  Output only. Filtered prompt with reason.

  **warning**: `string`

  Output only. The warning message from the server. Warnings won't terminate the stream.

  {% /details %}

{% /section %}

### BidiGenerateMusicSetup  {% id="BidiGenerateMusicSetup" %}

Message to be sent in the first (and only in the first)
[`BidiGenerateMusicClientMessage`](/api-reference/live-music#BidiGenerateMusicClientMessage).

Clients should wait for a [`BidiGenerateMusicSetupComplete`](/api-reference/live-music#BidiGenerateMusicSetupComplete) message before
sending any additional messages.

**Properties:**

{% section class="api-ref-property-list" %}
  **model**: {% mark %}required{% /mark %} `string`

  The model's resource name. This serves as an ID for the model to use. Format: `models/{model}`

{% /section %}

### BidiGenerateMusicSetupComplete  {% id="BidiGenerateMusicSetupComplete" %}

Sent in response to a [`BidiGenerateMusicSetup`](/api-reference/live-music#BidiGenerateMusicSetup) message from the client.

### SourceMetadata  {% id="SourceMetadata" %}

Metadata about the input source used for generating this audio chunk.

**Properties:**

{% section class="api-ref-property-list" %}
  **clientContent**: [`BidiGenerateMusicClientContent`](/api-reference/live-music#BidiGenerateMusicClientContent)

  Weighted prompts for generating this audio chunk.

  {% hr /%}

  **musicGenerationConfig**: [`BidiGenerateMusicGenerationConfig`](/api-reference/live-music#BidiGenerateMusicGenerationConfig)

  Music generation config for generating this audio chunk.

{% /section %}

### WeightedPrompt  {% id="WeightedPrompt" %}

Weighted prompt as the model input.

**Properties:**

{% section class="api-ref-property-list" %}
  {% details %}
  {% summary %}
  **prompt**: `Union type`

  {% /summary %}

  Union field `prompt` can be only one of the following:

  **text**: `string`

  Text prompt.

  {% /details %}

  {% hr /%}

  **weight**: {% mark %}required{% /mark %} `number`

  Weight of the prompt. The weight is used to control the relative importance of the prompt. Higher weights are more important than lower weights. Weights of all weighted_prompts in this BidiGenerateMusicClientContent must not be all 0. Weights of all weighted_prompts in this BidiGenerateMusicClientContent message will be normalized.

{% /section %}

## More information on types  {% id="more-info" %}

For more information on the types used by the API, see the
[Python SDK](https://github.com/googleapis/python-genai/blob/main/google/genai/types.py).

