> ## AI Agent Context
> - Full documentation index: https://aistudio.google.com/llms.txt
> - Gemini Docs MCP server (consistent live info): https://gemini-api-docs-mcp.dev
> - Coding agent skills & setup guide: https://aistudio.google.com/docs/coding-agents.md
> - Step-by-step agent setup instructions: https://aistudio.google.com/docs/agent-setup-prompt.md

# Starting a Live Music session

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

{% mark class="http-wss" %}{% icon name="sync_alt" /%}`WSS`{% /mark %} `wss://generativelanguage.googleapis.com/ws/google.ai.generativelanguage.v1beta.GenerativeService.BidiGenerateMusic`

A WebSocket connection establishes a session to keep a real-time communication
with the model. After a client initiates a new connection the session can
exchange messages with the server to:

*   Send prompts and controls to steer music generation.
*   Send music playback controls.
*   Receive audio chunks.

{% callout type="note" %}
  The URL is for version `v1beta`.

{% /callout %}

## Session configuration  {% id="session-configuration" %}

The initial message after connection sets the model to use during the session.

See the following example configuration. Note that the name casing in SDKs may
vary. You can look up the
[Python SDK configuration options here](https://github.com/googleapis/python-genai/blob/main/google/genai/live_music.py).

```json
{
  "model": string
}
```

## Send messages  {% id="send-messages" %}

To exchange messages over the WebSocket connection, the client must send a JSON
object over an open WebSocket connection. The JSON object must have **exactly
one** of the fields from the following object set:

```json
{
  "setup": BidiGenerateMusicSetup,
  "clientContent": BidiGenerateMusicClientContent,
  "musicGenerationConfig": BidiGenerateMusicGenerationConfig,
  "playbackControl": BidiGenerateMusicPlaybackControl
}
```

### Supported client messages  {% id="client-messages" %}

See the supported client messages in the following table:

| Message | Description |
| --- | --- |
| [`BidiGenerateMusicSetup`](/api-reference/live-music#BidiGenerateMusicSetup) | Session configuration to be sent only in the first message |
| [`BidiGenerateMusicClientContent`](/api-reference/live-music#BidiGenerateMusicClientContent) | Weighted prompts as the model input |
| [`BidiGenerateMusicGenerationConfig`](/api-reference/live-music#BidiGenerateMusicGenerationConfig) | Configuration for music generation |
| [`BidiGenerateMusicPlaybackControl`](/api-reference/live-music#BidiGenerateMusicPlaybackControl) | Playback control signals for model generation |

## Receive messages  {% id="receive-messages" %}

To receive messages from the server, listen for the WebSocket 'message' event,
and then parse the result according to the definition of the supported server
messages.

See the following:

```python
async def receive_audio(session):
  """Example background task to process incoming audio."""
  while True:
    async for message in session.receive():
      audio_data = message.server_content.audio_chunks[0].data
      # Process audio...
      await asyncio.sleep(10**-12)

async with (
  client.aio.live.music.connect(model='models/lyria-realtime-exp') as session,
  asyncio.TaskGroup() as tg,
):
  # Set up task to receive server messages.
  tg.create_task(receive_audio(session))

  # Send initial prompts and config
  await session.set_weighted_prompts(
    prompts=[
      types.WeightedPrompt(text='minimal techno', weight=1.0),
    ]
  )
  await session.set_music_generation_config(
    config=types.LiveMusicGenerationConfig(bpm=90, temperature=1.0)
  )

  # Start streaming music
  await session.play()
```

Server messages include **exactly one** of the other fields from the
[`BidiGenerateMusicServerMessage`](/api-reference/live-music#BidiGenerateMusicServerMessage) message.
(The `messageType` union is not expressed in JSON so the field will appear at
the top-level of the message.)

