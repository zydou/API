> ## AI Agent Context
> - Full documentation index: https://aistudio.google.com/llms.txt
> - Gemini Docs MCP server (consistent live info): https://gemini-api-docs-mcp.dev
> - Coding agent skills & setup guide: https://aistudio.google.com/docs/coding-agents.md

# Creating a voice

{% callout type="note" %}
  This API is in Beta. Endpoints are under `/v1beta/`.

{% /callout %}

{% mark class="http-post" %}{% icon name="north_east" /%}`POST`{% /mark %} `https://generativelanguage.googleapis.com/v1beta/voices`

Creates a custom voice from a natural-language prompt
(`VOICE_TYPE_PROMPTED`) or from reference and consent audio recordings
(`VOICE_TYPE_REPLICATED`).

{% two-column-layout %}
  {% left-column %}
## Request Body  {% class="hide-from-toc" id="request-body" %}

  {% section class="api-ref-property-list" %}
  **voice**: {% mark %}required{% /mark %} [`Voice`](/api-reference/voices/create-voice#Resource:Voice)

  The voice to create. `voice.model` is optional; if omitted, the service selects the default voice creation model. Output-only fields on [`Voice`](/api-reference/voices/create-voice#Resource:Voice) (`id`, `key`, `expire_time`, `usage`) are ignored if set.

  {% hr /%}

  **store**: `boolean`

  Optional. Whether the created voice is persisted and managed by Google.

  - When `true`, Google stores the voice and returns `Voice.id` (for example, `voice_abc123def456`), which can be managed via `GetVoice`, `ListVoices`, and `DeleteVoice` and referenced by ID in synthesis requests. Stored voices expire after 1 year of inactivity; using a stored voice in speech synthesis or as a `base_voice` in `CreateVoice` extends its `expire_time`. Projects are subject to a maximum active stored voice quota; exceeding the quota returns `RESOURCE_EXHAUSTED`.
  - When `false` (default), the voice is not stored by Google and `Voice.key` (for example, `voicekey_...`) is returned for client-side storage and synthesis. Optional discovery metadata fields on `voice` are not persisted or returned when `store` is `false`.
  - Required to be `true` when `voice.type` is `"prompted"` (otherwise fails with `INVALID_ARGUMENT`).

  {% /section %}

  {% /left-column %}

  {% right-column class="sticky" %}
  **Example request** {% class="example-heading" %}

  {% tabs %}
  {% tab label="REST" %}
  ```sh
  curl -X POST https://generativelanguage.googleapis.com/v1beta/voices \
    -H "x-goog-api-key: $GEMINI_API_KEY" \
    -H "Content-Type: application/json" \
    -d '{
      "store": true,
      "voice": {
        "type": "prompted",
        "display_name": "Warm Narrator",
        "language_code": "en-US",
        "prompted": {
          "input": "A warm, friendly narrator voice with a calm pace."
        }
      }
    }'
  ```

  {% /tab %}

  {% tab label="Python" %}
  ```python
  from google import genai
  
  client = genai.Client(http_options={"api_version": "v1beta"})
  voice = client.voices.create(
      store=True,
      voice={
          "type": "prompted",
          "display_name": "Warm Narrator",
          "language_code": "en-US",
          "prompted": {
              "input": "A warm, friendly narrator voice with a calm pace.",
          },
      },
  )
  print(voice.id)
  ```

  {% /tab %}

  {% tab label="JavaScript" %}
  ```javascript
  import {GoogleGenAI} from '@google/genai';
  
  const ai = new GoogleGenAI({apiVersion: 'v1beta'});
  const voice = await ai.voices.create({
    store: true,
    voice: {
      type: 'prompted',
      display_name: 'Warm Narrator',
      language_code: 'en-US',
      prompted: {
        input: 'A warm, friendly narrator voice with a calm pace.',
      },
    },
  });
  console.log(voice.id);
  ```

  {% /tab %}

  {% tab label="Go" %}
  ```go
  package main
  
  import (
      "context"
      "fmt"
      "log"
      "google.golang.org/genai"
      gaos_voices "google.golang.org/genai/interactions/models/voices"
      "google.golang.org/genai/interactions/models/operations"
  )
  
  func main() {
      ctx := context.Background()
      client, err := genai.NewClient(ctx, &genai.ClientConfig{
          HTTPOptions: genai.HTTPOptions{APIVersion: "v1beta"},
      })
      if err != nil {
          log.Fatal(err)
      }
  
      req := operations.CreateVoiceRequest{
          Body: gaos_voices.CreateVoiceRequest{
              Store: genai.Ptr(true),
              Voice: gaos_voices.VoiceInput{
                  Type:         gaos_voices.VoiceTypePrompted,
                  DisplayName:  genai.Ptr("Warm Narrator"),
                  LanguageCode: genai.Ptr("en-US"),
                  Prompted: &gaos_voices.PromptedVoice{
                      Input: "A warm, friendly narrator voice with a calm pace.",
                  },
              },
          },
      }
  
      res, err := client.Voices.Create(ctx, req)
      if err != nil {
          log.Fatal(err)
      }
  
      if res.Voice != nil && res.Voice.ID != nil {
          fmt.Println(*res.Voice.ID)
      }
  }
  ```

  {% /tab %}

  {% /tabs %}

  {% /right-column %}

{% /two-column-layout %}

## Response  {% class="hide-from-toc" id="response" %}

{% section class="api-ref-property-list" %}
  {% details %}
  {% summary %}
  **type**: {% mark %}required{% /mark %} `VoiceType`

  The type of the voice. In `CreateVoice`, must be `"replicated"` or `"prompted"`. In `ListVoices` responses, may also be `"prebuilt"`.

  {% /summary %}

  Possible values:

  - `replicated`: A custom voice replicated from a reference audio sample and speaker consent recording.
  - `prompted`: A custom voice generated from a natural-language text prompt (optionally editing or remixing a `base_voice`).
  - `prebuilt`: A built-in system voice from Google's voice catalog (e.g., `Puck`, `Charon`). Returned in responses; cannot be specified as the type in `CreateVoice`.

  {% /details %}

  {% hr /%}

  **id**: `string`

  Output only. The unique identifier of the voice.

  - For Google-managed custom voices (`store = true`), this is a generated ID with prefix `voice_` (for example, `voice_abc123def456`). Pass `voices/{id}` as the `name` in `GetVoice` and `DeleteVoice`, and pass `{id}` directly to `SpeechConfig.voice_config.voice` (or `SpeechConfig.voice`) during speech synthesis.
  - For prebuilt catalog voices (`"prebuilt"` returned by `ListVoices`), this is the speaker name (for example, `Puck` or `Charon`).
  - Unset when `CreateVoice` is called with `store = false`.

  {% hr /%}

  **model**: `string`

  Optional. The model used to design or replicate the voice. If omitted in `CreateVoice`, defaults to the latest supported voice design model. Returned in `CreateVoice`, `GetVoice`, and `ListVoices` responses for custom voices (`"prompted"` and `"replicated"`); unset for `"prebuilt"` voices. Created voices can be synthesized across any supported TTS synthesis model.

  {% hr /%}

  **key**: `string`

  Output only. The client-managed voice replication key (with prefix `voicekey_`). Returned only by `CreateVoice` when `type` is `"replicated"` and `store` is `false`. Pass this key to `SpeechConfig.voice_config.voice` (or `SpeechConfig.voice`) during speech synthesis.

  {% hr /%}

  **expire_time**: `string`

  Output only. The timestamp at which a custom stored voice (`store = true`) or replicated voice key (`store = false`) expires. For custom stored voices (`store = true`), this expiration time is extended when the voice is used for speech synthesis or as a `base_voice` in `CreateVoice`. Unset for prebuilt catalog voices (`"prebuilt"`), which do not expire.

  {% hr /%}

  **display_name**: `string`

  Optional. User-provided display name for a stored voice (`store = true`), or the catalog name for a prebuilt voice.

  {% hr /%}

  {% details %}
  {% summary %}
  **prompted**: `PromptedVoice`

  Parameters for prompted voice generation. Required in `CreateVoice` when `type` is `"prompted"`. Returned in `CreateVoice`, `GetVoice`, and `ListVoices` responses for prompted voices.

  {% /summary %}

  **input**: {% mark %}required{% /mark %} `string`

  The natural-language prompt describing the desired voice, e.g. "A deep, booming male voice of a massive evil ogre in his middle years."

  **base_voice**: `string`

  Optional. The name or ID of an existing base voice to edit or remix. Use the voice name for prebuilt voices (e.g., `Puck`) or the voice ID for previously created voices (e.g., `voice_abc123`). This can be any prompted or replicated voice that the user has access to. When present, `input` describes relative alterations to make to the base voice.

  {% /details %}

  {% hr /%}

  **language_code**: `string`

  Optional. Primary BCP-47 language tag (e.g. "en-US", "fr-FR").

  {% hr /%}

  **region_code**: `string`

  Optional. ISO 3166-1 alpha-2 or UN M.49 geographic region code (e.g. "US", "GB", "001").

  {% hr /%}

  **accent**: `string`

  Optional. Regional accent descriptor (e.g. "American", "British").

  {% hr /%}

  **persona**: `string`

  Optional. Intended persona or character archetype (e.g. "Warm, Friendly", "Narrator").

  {% hr /%}

  **context**: `string`

  Optional. Optimal usage context or domain (e.g. "Conversational", "Audiobook", "News").

  {% hr /%}

  **gender**: `string`

  Optional. Perceived voice gender presentation (e.g. "female", "male", "neutral").

  {% hr /%}

  {% details %}
  {% summary %}
  **pitch**: `Pitch`

  Optional. Voice pitch classification.

  {% /summary %}

  Possible values:

  - `low`: Lower pitch voice.
  - `medium`: Medium pitch voice.
  - `high`: Higher pitch voice.

  {% /details %}

  {% hr /%}

  **description**: `string`

  Optional. Descriptive summary of vocal timbre, personality, and tone.

  {% hr /%}

  {% details %}
  {% summary %}
  **usage**: `Usage`

  Output only. Token usage statistics for the voice creation request. Populated only in the response of `CreateVoice` when `type` is `"prompted"`; unset for `"replicated"` and in `GetVoice` and `ListVoices` responses.

  {% /summary %}

  **total_input_tokens**: `integer`

  Number of tokens in the prompt (context).

  **initial_input_tokens**: `integer`

  Number of input tokens used in the first turn of this interaction.

  {% details %}
  {% summary %}
  **input_tokens_by_modality**: `ModalityTokens array`

  A breakdown of input token usage by modality.

  {% /summary %}

  {% details %}
  {% summary %}
  **modality**: `ResponseModality`

  The modality associated with the token count.

  {% /summary %}

  Possible values:

  - `text`: Indicates the model should return text.
  - `image`: Indicates the model should return images.
  - `audio`: Indicates the model should return audio.
  - `video`: Indicates the model should return video.
  - `document`: Indicates the model should return documents.

  {% /details %}

  **tokens**: `integer`

  Number of tokens for the modality.

  {% /details %}

  **total_cached_tokens**: `integer`

  Number of tokens in the cached part of the prompt (the cached content).

  {% details %}
  {% summary %}
  **cached_tokens_by_modality**: `ModalityTokens array`

  A breakdown of cached token usage by modality.

  {% /summary %}

  {% details %}
  {% summary %}
  **modality**: `ResponseModality`

  The modality associated with the token count.

  {% /summary %}

  Possible values:

  - `text`: Indicates the model should return text.
  - `image`: Indicates the model should return images.
  - `audio`: Indicates the model should return audio.
  - `video`: Indicates the model should return video.
  - `document`: Indicates the model should return documents.

  {% /details %}

  **tokens**: `integer`

  Number of tokens for the modality.

  {% /details %}

  **total_output_tokens**: `integer`

  Total number of tokens across all the generated responses.

  {% details %}
  {% summary %}
  **output_tokens_by_modality**: `ModalityTokens array`

  A breakdown of output token usage by modality.

  {% /summary %}

  {% details %}
  {% summary %}
  **modality**: `ResponseModality`

  The modality associated with the token count.

  {% /summary %}

  Possible values:

  - `text`: Indicates the model should return text.
  - `image`: Indicates the model should return images.
  - `audio`: Indicates the model should return audio.
  - `video`: Indicates the model should return video.
  - `document`: Indicates the model should return documents.

  {% /details %}

  **tokens**: `integer`

  Number of tokens for the modality.

  {% /details %}

  **total_tool_use_tokens**: `integer`

  Number of tokens present in tool-use prompt(s).

  {% details %}
  {% summary %}
  **tool_use_tokens_by_modality**: `ModalityTokens array`

  A breakdown of tool-use token usage by modality.

  {% /summary %}

  {% details %}
  {% summary %}
  **modality**: `ResponseModality`

  The modality associated with the token count.

  {% /summary %}

  Possible values:

  - `text`: Indicates the model should return text.
  - `image`: Indicates the model should return images.
  - `audio`: Indicates the model should return audio.
  - `video`: Indicates the model should return video.
  - `document`: Indicates the model should return documents.

  {% /details %}

  **tokens**: `integer`

  Number of tokens for the modality.

  {% /details %}

  **total_thought_tokens**: `integer`

  Number of tokens of thoughts for thinking models.

  **total_tokens**: `integer`

  Total token count for the interaction request (prompt + responses + other internal tokens).

  {% details %}
  {% summary %}
  **grounding_tool_count**: `GroundingToolCount array`

  Grounding tool count.

  {% /summary %}

  {% details %}
  {% summary %}
  **type**: `string enum`

  The grounding tool type associated with the count.

  {% /summary %}

  Possible values:

  - `google_search`: Grounding with Google Web Search and Image Search, & Web Grounding for Enterprise.
  - `google_maps`: Grounding with Google Maps.

  {% /details %}

  **count**: `integer`

  The number of grounding tool counts.

  {% /details %}

  {% /details %}

  {% hr /%}

  {% details %}
  {% summary %}
  **sample_audio**: `AudioData`

  Output only. Sample audio (synthesizer prompt audio) generated for a prompted voice. Populated only in `CreateVoice` and `GetVoice` responses when `type` is `"prompted"`; unset in `ListVoices` responses and for `"replicated"` or `"prebuilt"` voices.

  {% /summary %}

  **mime_type**: {% mark %}required{% /mark %} `string`

  The IANA MIME type of the audio data (for example, `audio/wav` or `audio/mpeg`).

  **data**: {% mark %}required{% /mark %} `string`

  The raw audio bytes.

  {% /details %}

{% /section %}

## Resources  {% class="hide-from-toc" id="resources" %}

### Voice  {% class="hide-from-toc" id="Resource:Voice" %}

A voice resource representing either a custom voice (created via
`CreateVoice`) or a prebuilt system voice (returned by `ListVoices`).

**Properties:**

{% section class="api-ref-property-list" %}
  {% details %}
  {% summary %}
  **type**: {% mark %}required{% /mark %} `VoiceType`

  The type of the voice. In `CreateVoice`, must be `"replicated"` or `"prompted"`. In `ListVoices` responses, may also be `"prebuilt"`.

  {% /summary %}

  Possible values:

  - `replicated`: A custom voice replicated from a reference audio sample and speaker consent recording.
  - `prompted`: A custom voice generated from a natural-language text prompt (optionally editing or remixing a `base_voice`).
  - `prebuilt`: A built-in system voice from Google's voice catalog (e.g., `Puck`, `Charon`). Returned in responses; cannot be specified as the type in `CreateVoice`.

  {% /details %}

  {% hr /%}

  **id**: `string`

  Output only. The unique identifier of the voice.

  - For Google-managed custom voices (`store = true`), this is a generated ID with prefix `voice_` (for example, `voice_abc123def456`). Pass `voices/{id}` as the `name` in `GetVoice` and `DeleteVoice`, and pass `{id}` directly to `SpeechConfig.voice_config.voice` (or `SpeechConfig.voice`) during speech synthesis.
  - For prebuilt catalog voices (`"prebuilt"` returned by `ListVoices`), this is the speaker name (for example, `Puck` or `Charon`).
  - Unset when `CreateVoice` is called with `store = false`.

  {% hr /%}

  **model**: `string`

  Optional. The model used to design or replicate the voice. If omitted in `CreateVoice`, defaults to the latest supported voice design model. Returned in `CreateVoice`, `GetVoice`, and `ListVoices` responses for custom voices (`"prompted"` and `"replicated"`); unset for `"prebuilt"` voices. Created voices can be synthesized across any supported TTS synthesis model.

  {% hr /%}

  **key**: `string`

  Output only. The client-managed voice replication key (with prefix `voicekey_`). Returned only by `CreateVoice` when `type` is `"replicated"` and `store` is `false`. Pass this key to `SpeechConfig.voice_config.voice` (or `SpeechConfig.voice`) during speech synthesis.

  {% hr /%}

  {% details %}
  {% summary %}
  **replicated**: `ReplicatedVoice`

  Input only. Parameters for replicated voice generation. Required on input when `type` is `"replicated"`. Not returned in responses.

  {% /summary %}

  {% details %}
  {% summary %}
  **source_audio**: {% mark %}required{% /mark %} `AudioData`

  The reference audio sample of the speaker's voice to replicate. Must be an unmodified recording of an adult human voice.

  {% /summary %}

  **mime_type**: {% mark %}required{% /mark %} `string`

  The IANA MIME type of the audio data (for example, `audio/wav` or `audio/mpeg`).

  **data**: {% mark %}required{% /mark %} `string`

  The raw audio bytes.

  {% /details %}

  {% details %}
  {% summary %}
  **consent_audio**: {% mark %}required{% /mark %} `AudioData`

  Audio recording of the same speaker reading the required consent phrase, confirming authorization to replicate the voice.

  {% /summary %}

  **mime_type**: {% mark %}required{% /mark %} `string`

  The IANA MIME type of the audio data (for example, `audio/wav` or `audio/mpeg`).

  **data**: {% mark %}required{% /mark %} `string`

  The raw audio bytes.

  {% /details %}

  {% /details %}

  {% hr /%}

  **expire_time**: `string`

  Output only. The timestamp at which a custom stored voice (`store = true`) or replicated voice key (`store = false`) expires. For custom stored voices (`store = true`), this expiration time is extended when the voice is used for speech synthesis or as a `base_voice` in `CreateVoice`. Unset for prebuilt catalog voices (`"prebuilt"`), which do not expire.

  {% hr /%}

  **display_name**: `string`

  Optional. User-provided display name for a stored voice (`store = true`), or the catalog name for a prebuilt voice.

  {% hr /%}

  {% details %}
  {% summary %}
  **prompted**: `PromptedVoice`

  Parameters for prompted voice generation. Required in `CreateVoice` when `type` is `"prompted"`. Returned in `CreateVoice`, `GetVoice`, and `ListVoices` responses for prompted voices.

  {% /summary %}

  **input**: {% mark %}required{% /mark %} `string`

  The natural-language prompt describing the desired voice, e.g. "A deep, booming male voice of a massive evil ogre in his middle years."

  **base_voice**: `string`

  Optional. The name or ID of an existing base voice to edit or remix. Use the voice name for prebuilt voices (e.g., `Puck`) or the voice ID for previously created voices (e.g., `voice_abc123`). This can be any prompted or replicated voice that the user has access to. When present, `input` describes relative alterations to make to the base voice.

  {% /details %}

  {% hr /%}

  **language_code**: `string`

  Optional. Primary BCP-47 language tag (e.g. "en-US", "fr-FR").

  {% hr /%}

  **region_code**: `string`

  Optional. ISO 3166-1 alpha-2 or UN M.49 geographic region code (e.g. "US", "GB", "001").

  {% hr /%}

  **accent**: `string`

  Optional. Regional accent descriptor (e.g. "American", "British").

  {% hr /%}

  **persona**: `string`

  Optional. Intended persona or character archetype (e.g. "Warm, Friendly", "Narrator").

  {% hr /%}

  **context**: `string`

  Optional. Optimal usage context or domain (e.g. "Conversational", "Audiobook", "News").

  {% hr /%}

  **gender**: `string`

  Optional. Perceived voice gender presentation (e.g. "female", "male", "neutral").

  {% hr /%}

  {% details %}
  {% summary %}
  **pitch**: `Pitch`

  Optional. Voice pitch classification.

  {% /summary %}

  Possible values:

  - `low`: Lower pitch voice.
  - `medium`: Medium pitch voice.
  - `high`: Higher pitch voice.

  {% /details %}

  {% hr /%}

  **description**: `string`

  Optional. Descriptive summary of vocal timbre, personality, and tone.

  {% hr /%}

  {% details %}
  {% summary %}
  **usage**: `Usage`

  Output only. Token usage statistics for the voice creation request. Populated only in the response of `CreateVoice` when `type` is `"prompted"`; unset for `"replicated"` and in `GetVoice` and `ListVoices` responses.

  {% /summary %}

  **total_input_tokens**: `integer`

  Number of tokens in the prompt (context).

  **initial_input_tokens**: `integer`

  Number of input tokens used in the first turn of this interaction.

  {% details %}
  {% summary %}
  **input_tokens_by_modality**: `ModalityTokens array`

  A breakdown of input token usage by modality.

  {% /summary %}

  {% details %}
  {% summary %}
  **modality**: `ResponseModality`

  The modality associated with the token count.

  {% /summary %}

  Possible values:

  - `text`: Indicates the model should return text.
  - `image`: Indicates the model should return images.
  - `audio`: Indicates the model should return audio.
  - `video`: Indicates the model should return video.
  - `document`: Indicates the model should return documents.

  {% /details %}

  **tokens**: `integer`

  Number of tokens for the modality.

  {% /details %}

  **total_cached_tokens**: `integer`

  Number of tokens in the cached part of the prompt (the cached content).

  {% details %}
  {% summary %}
  **cached_tokens_by_modality**: `ModalityTokens array`

  A breakdown of cached token usage by modality.

  {% /summary %}

  {% details %}
  {% summary %}
  **modality**: `ResponseModality`

  The modality associated with the token count.

  {% /summary %}

  Possible values:

  - `text`: Indicates the model should return text.
  - `image`: Indicates the model should return images.
  - `audio`: Indicates the model should return audio.
  - `video`: Indicates the model should return video.
  - `document`: Indicates the model should return documents.

  {% /details %}

  **tokens**: `integer`

  Number of tokens for the modality.

  {% /details %}

  **total_output_tokens**: `integer`

  Total number of tokens across all the generated responses.

  {% details %}
  {% summary %}
  **output_tokens_by_modality**: `ModalityTokens array`

  A breakdown of output token usage by modality.

  {% /summary %}

  {% details %}
  {% summary %}
  **modality**: `ResponseModality`

  The modality associated with the token count.

  {% /summary %}

  Possible values:

  - `text`: Indicates the model should return text.
  - `image`: Indicates the model should return images.
  - `audio`: Indicates the model should return audio.
  - `video`: Indicates the model should return video.
  - `document`: Indicates the model should return documents.

  {% /details %}

  **tokens**: `integer`

  Number of tokens for the modality.

  {% /details %}

  **total_tool_use_tokens**: `integer`

  Number of tokens present in tool-use prompt(s).

  {% details %}
  {% summary %}
  **tool_use_tokens_by_modality**: `ModalityTokens array`

  A breakdown of tool-use token usage by modality.

  {% /summary %}

  {% details %}
  {% summary %}
  **modality**: `ResponseModality`

  The modality associated with the token count.

  {% /summary %}

  Possible values:

  - `text`: Indicates the model should return text.
  - `image`: Indicates the model should return images.
  - `audio`: Indicates the model should return audio.
  - `video`: Indicates the model should return video.
  - `document`: Indicates the model should return documents.

  {% /details %}

  **tokens**: `integer`

  Number of tokens for the modality.

  {% /details %}

  **total_thought_tokens**: `integer`

  Number of tokens of thoughts for thinking models.

  **total_tokens**: `integer`

  Total token count for the interaction request (prompt + responses + other internal tokens).

  {% details %}
  {% summary %}
  **grounding_tool_count**: `GroundingToolCount array`

  Grounding tool count.

  {% /summary %}

  {% details %}
  {% summary %}
  **type**: `string enum`

  The grounding tool type associated with the count.

  {% /summary %}

  Possible values:

  - `google_search`: Grounding with Google Web Search and Image Search, & Web Grounding for Enterprise.
  - `google_maps`: Grounding with Google Maps.

  {% /details %}

  **count**: `integer`

  The number of grounding tool counts.

  {% /details %}

  {% /details %}

  {% hr /%}

  {% details %}
  {% summary %}
  **sample_audio**: `AudioData`

  Output only. Sample audio (synthesizer prompt audio) generated for a prompted voice. Populated only in `CreateVoice` and `GetVoice` responses when `type` is `"prompted"`; unset in `ListVoices` responses and for `"replicated"` or `"prebuilt"` voices.

  {% /summary %}

  **mime_type**: {% mark %}required{% /mark %} `string`

  The IANA MIME type of the audio data (for example, `audio/wav` or `audio/mpeg`).

  **data**: {% mark %}required{% /mark %} `string`

  The raw audio bytes.

  {% /details %}

{% /section %}

