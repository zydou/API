> ## AI Agent Context
> - Full documentation index: https://aistudio.google.com/llms.txt
> - Gemini Docs MCP server (consistent live info): https://gemini-api-docs-mcp.dev
> - Coding agent skills & setup guide: https://aistudio.google.com/docs/coding-agents.md
> - Step-by-step agent setup instructions: https://aistudio.google.com/docs/agent-setup-prompt.md

# Audio understanding beyond transcription with Gemini

Try Gemini Neon — Test audio prompts in Google AI Studio Playground or inspect questions in the Decisions Playground. — [Open AI Studio](/prompts/new_chat?model=gemini-4-neon)

### Models {#models}

* `gemini-4-neon`

* `gemini-decision-2`


Related guides

[Audio understanding docs](/docs/audio) — Supported formats, token rates, and clipping offsets

[Decisions API documentation](/docs/decisions-api) — Calibrated yes/no, choice, and score questions over media

[What's new in Gemini Neon](/docs/whats-new-gemini-4-neon) — Thinking levels, unified 1M context, and long decode

[Getting started with the Decisions API](/learn/getting-started-with-gemini-decisions-api) — Multimodal routing, QA, and confidence thresholds

Most audio pipelines start by converting sound into text and throwing the raw audio away. That strips out the signals that often matter most: laughter, applause, sighs, background sirens, overlapping speech, and vocal delivery.

Gemini models process audio natively at about 32 tokens per second (1,920 tokens per minute), so you can inspect acoustic events and vocal delivery directly without a separate transcription pipeline. This guide shows how to pair two APIs for non-speech audio workflows:

* **[Gemini Neon (`gemini-4-neon`)](/docs/models/gemini-4-neon)** via the Interactions API for timestamped acoustic event extraction, structured JSON reports, and deep reasoning over long recordings.
* **[Gemini Decision 2 (`gemini-decision-2`)](/docs/models/gemini-decision-2)** via the [Decisions API](/docs/decisions-api) for fast, calibrated yes/no gates, multi-class routing, and rubric scoring over audio with zero output tokens.

## Quickstart: detect non-speech events with Gemini Neon {#quickstart}

Pass an audio file through the [Files API](/docs/files) and request a JSON schema that captures non-speech events alongside timestamps and acoustic context. This example detects audience reactions (such as laughter and applause) and background cues in a live recording.

Python

```python
from google import genai

client = genai.Client()

uploaded_file = client.files.upload(file="comedy_set.mp3")

event_schema = {
    "type": "object",
    "properties": {
        "acoustic_environment": {"type": "string"},
        "events": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "start_time": {"type": "string"},
                    "end_time": {"type": "string"},
                    "category": {
                        "type": "string",
                        "enum": [
                            "laughter",
                            "applause",
                            "groan_or_gasp",
                            "background_noise",
                            "silence_pause",
                        ],
                    },
                    "intensity": {
                        "type": "string",
                        "enum": ["low", "medium", "high"],
                    },
                    "trigger_context": {"type": "string"},
                },
                "required": ["start_time", "end_time", "category", "intensity"],
            },
        },
    },
    "required": ["acoustic_environment", "events"],
}

interaction = client.interactions.create(
    model="gemini-4-neon",
    input=[
        {
            "type": "audio",
            "uri": uploaded_file.uri,
            "mime_type": uploaded_file.mime_type,
        },
        {
            "type": "text",
            "text": (
                "Log every distinct audience reaction and non-speech acoustic event "
                "using MM:SS timestamps. Note the preceding line or sound that triggered it."
            ),
        },
    ],
    generation_config={"thinking_level": "medium"},
    response_format={
        "type": "text",
        "mime_type": "application/json",
        "schema": event_schema,
    },
)

print(interaction.output_text)
```

JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const ai = new GoogleGenAI({});

const uploadedFile = await ai.files.upload({
  file: "comedy_set.mp3",
  config: { mimeType: "audio/mp3" },
});

const eventSchema = {
  type: "object",
  properties: {
    acoustic_environment: { type: "string" },
    events: {
      type: "array",
      items: {
        type: "object",
        properties: {
          start_time: { type: "string" },
          end_time: { type: "string" },
          category: {
            type: "string",
            enum: [
              "laughter",
              "applause",
              "groan_or_gasp",
              "background_noise",
              "silence_pause",
            ],
          },
          intensity: { type: "string", enum: ["low", "medium", "high"] },
          trigger_context: { type: "string" },
        },
        required: ["start_time", "end_time", "category", "intensity"],
      },
    },
  },
  required: ["acoustic_environment", "events"],
};

const interaction = await ai.interactions.create({
  model: "gemini-4-neon",
  input: [
    {
      type: "audio",
      uri: uploadedFile.uri,
      mime_type: uploadedFile.mimeType,
    },
    {
      type: "text",
      text: "Log every distinct audience reaction and non-speech acoustic event using MM:SS timestamps. Note the preceding line or sound that triggered it.",
    },
  ],
  generation_config: { thinking_level: "medium" },
  response_format: {
    type: "text",
    mime_type: "application/json",
    schema: eventSchema,
  },
});

console.log(JSON.parse(interaction.output_text || "{}"));
```

REST

```bash
curl -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemini-4-neon",
    "input": [
      {
        "type": "audio",
        "uri": "YOUR_FILE_URI",
        "mime_type": "audio/mp3"
      },
      {
        "type": "text",
        "text": "Log every distinct audience reaction and non-speech acoustic event using MM:SS timestamps. Note the preceding line or sound that triggered it."
      }
    ],
    "generation_config": { "thinking_level": "medium" },
    "response_format": {
      "type": "text",
      "mime_type": "application/json",
      "schema": {
        "type": "object",
        "properties": {
          "acoustic_environment": { "type": "string" },
          "events": {
            "type": "array",
            "items": {
              "type": "object",
              "properties": {
                "start_time": { "type": "string" },
                "end_time": { "type": "string" },
                "category": {
                  "type": "string",
                  "enum": ["laughter", "applause", "groan_or_gasp", "background_noise", "silence_pause"]
                },
                "intensity": { "type": "string", "enum": ["low", "medium", "high"] },
                "trigger_context": { "type": "string" }
              },
              "required": ["start_time", "end_time", "category", "intensity"]
            }
          }
        },
        "required": ["acoustic_environment", "events"]
      }
    }
  }'
```

## Choosing between Gemini Neon and the Decisions API {#choosing-api}

Both models accept the same audio formats and content block schema, but they solve different problems in an audio pipeline.

<table>
<thead>
<tr>
<th>

Need

</th>
<th>

Gemini Neon (`gemini-4-neon`)

</th>
<th>

Decisions API (`gemini-decision-2`)

</th>
</tr>
</thead>
<tbody>
<tr>
<th>

Primary output

</th>
<th>

Open-ended analysis, timestamped event logs, and custom JSON schemas

</th>
<th>

Calibrated probabilities (`noul`, `choice`, `score`) with 0 output tokens

</th>
</tr>
<tr>
<td>

Context window

</td>
<td>

1,048,576 tokens (unified input, thinking, and output; up to about 8.8 hours of audio before text, thinking, and output tokens)

</td>
<td>

262,144 input tokens (up to 1,000 parallel questions per call)

</td>
</tr>
<tr>
<td>

Best audio tasks

</td>
<td>

Timestamped acoustic timelines, soundscape descriptions, multi-event correlation, and acoustic QA reports

</td>
<td>

Recording triage, vocal delivery rubrics, acoustic anomaly gates, and routing audio clips to queues

</td>
</tr>
<tr>
<td>

Reasoning control

</td>
<td>

Configurable `thinking_level` (`low`, `medium`, `high`, `xhigh`; start at `low`, `medium`, or `high`)

</td>
<td>

Single prefill forward pass for low latency with shared audio input billed once

</td>
</tr>
</tbody>
</table>

## Triage and score raw audio with the Decisions API {#decisions-audio}

When your code needs to branch on audio signals rather than read a summary, generating and parsing text adds latency and output token cost. The [Decisions API](/docs/decisions-api#audio) evaluates yes/no (`noul`), single-select (`choice`), and rubric (`score`) questions directly over native audio input in one pass.

Every question runs in parallel against the same audio input without seeing the other questions. You pay for the audio input tokens once per request (plus text input tokens for each question), and output token usage stays 0.

### Multi-question acoustic triage example {#multi-question-triage}

This example evaluates a field interview recording across three observable acoustic and delivery dimensions at once: urgent alert sounds, background noise environment, and vocal volume.

Python

```python
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})

uploaded_file = client.files.upload(file="field_interview.wav")

result = client.decisions.create(
    model="gemini-decision-2",
    input=[
        {
            "type": "audio",
            "uri": uploaded_file.uri,
            "mime_type": uploaded_file.mime_type,
        },
    ],
    questions={
        "has_background_alarm_or_siren": {
            "type": "noul",
            "instructions": "Can you hear an alarm, siren, or urgent alert sound in the background?",
            "criteria": {
                "true_description": "A distinct siren, fire alarm, car horn, or safety alert is audible.",
                "false_description": "Normal room noise, speech, traffic hum, or silence only.",
            },
        },
        "environment": {
            "type": "choice",
            "instructions": "Which acoustic environment best describes where the speaker is recording from?",
            "criteria": {
                "quiet_indoor": "Clear voice in a quiet room or office with minimal echo.",
                "vehicle_or_road": "Engine rumble, road noise, or turn-signal clicks.",
                "crowded_public": "Multiple background voices, cafe chatter, or announcements.",
                "other": "Audio environment does not fit the categories above.",
            },
        },
        "vocal_volume": {
            "type": "score",
            "instructions": "Based on audible volume and projection (not the spoken words), how loud is the vocal delivery?",
            "criteria": [
                "Whispered or soft, low-volume speech.",
                "Steady conversational volume.",
                "Raised voice with elevated volume.",
                "Shouting or sustained loud projection.",
            ],
        },
    },
)

alarm = result.answers["has_background_alarm_or_siren"]
env = result.answers["environment"]
volume = result.answers["vocal_volume"]

print(f"Alarm P(yes)={alarm.noul:.2f} (conf={alarm.confidence:.2f})")
print(f"Environment={env.choice} (conf={env.confidence:.2f})")
print(f"Vocal volume={volume.score:.2f} (conf={volume.confidence:.2f})")
```

JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const ai = new GoogleGenAI({ apiVersion: "v1beta" });

const uploadedFile = await ai.files.upload({
  file: "field_interview.wav",
  config: { mimeType: "audio/wav" },
});

const result = await ai.decisions.create({
  model: "gemini-decision-2",
  input: [
    {
      type: "audio",
      uri: uploadedFile.uri,
      mime_type: uploadedFile.mimeType,
    },
  ],
  questions: {
    has_background_alarm_or_siren: {
      type: "noul",
      instructions: "Can you hear an alarm, siren, or urgent alert sound in the background?",
      criteria: {
        true_description: "A distinct siren, fire alarm, car horn, or safety alert is audible.",
        false_description: "Normal room noise, speech, traffic hum, or silence only.",
      },
    },
    environment: {
      type: "choice",
      instructions: "Which acoustic environment best describes where the speaker is recording from?",
      criteria: {
        quiet_indoor: "Clear voice in a quiet room or office with minimal echo.",
        vehicle_or_road: "Engine rumble, road noise, or turn-signal clicks.",
        crowded_public: "Multiple background voices, cafe chatter, or announcements.",
        other: "Audio environment does not fit the categories above.",
      },
    },
    vocal_volume: {
      type: "score",
      instructions: "Based on audible volume and projection (not the spoken words), how loud is the vocal delivery?",
      criteria: [
        "Whispered or soft, low-volume speech.",
        "Steady conversational volume.",
        "Raised voice with elevated volume.",
        "Shouting or sustained loud projection.",
      ],
    },
  },
});

console.log(result.answers);
```

REST

```bash
curl -X POST "https://generativelanguage.googleapis.com/v1beta/decisions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemini-decision-2",
    "input": [
      {
        "type": "audio",
        "uri": "YOUR_FILE_URI",
        "mime_type": "audio/wav"
      }
    ],
    "questions": {
      "has_background_alarm_or_siren": {
        "type": "noul",
        "instructions": "Can you hear an alarm, siren, or urgent alert sound in the background?",
        "criteria": {
          "true_description": "A distinct siren, fire alarm, car horn, or safety alert is audible.",
          "false_description": "Normal room noise, speech, traffic hum, or silence only."
        }
      },
      "environment": {
        "type": "choice",
        "instructions": "Which acoustic environment best describes where the speaker is recording from?",
        "criteria": {
          "quiet_indoor": "Clear voice in a quiet room or office with minimal echo.",
          "vehicle_or_road": "Engine rumble, road noise, or turn-signal clicks.",
          "crowded_public": "Multiple background voices, cafe chatter, or announcements.",
          "other": "Audio environment does not fit the categories above."
        }
      },
      "vocal_volume": {
        "type": "score",
        "instructions": "Based on audible volume and projection (not the spoken words), how loud is the vocal delivery?",
        "criteria": [
          "Whispered or soft, low-volume speech.",
          "Steady conversational volume.",
          "Raised voice with elevated volume.",
          "Shouting or sustained loud projection."
        ]
      }
    }
  }'
```

### Rolling live audio buffers {#rolling-audio-buffers}

Because each call returns calibrated answers in a single forward pass with zero output tokens, you can also run the Decisions API on a rolling live audio buffer. For example, capture audio at 16 kHz mono and send a rolling 3-second WAV window every second to check speech presence, language, speaker count, laughter, and acoustic events in one call.

## Inspect targeted segments with audio clipping {#clip-intervals}

Long recordings do not always need full-file analysis. On the Interactions API, pass `processing` offsets (`start_offset` and `end_offset` in seconds) on an `audio` block so Gemini Neon inspects only the window you care about and bills audio tokens only for that slice.

```python
from google import genai

client = genai.Client()

uploaded_file = client.files.upload(file="full_podcast.mp3")

interaction = client.interactions.create(
    model="gemini-4-neon",
    input=[
        {
            "type": "audio",
            "uri": uploaded_file.uri,
            "mime_type": uploaded_file.mime_type,
            "processing": {
                "type": "static",
                "start_offset": "180s",
                "end_offset": "270s",
            },
        },
        {
            "type": "text",
            "text": (
                "Analyze the speaker transitions and vocal delivery in this 90-second clip. "
                "Identify any overlapping speech, laughter, sighs, silences over 2 seconds, "
                "or abrupt audio cutoffs with timestamps."
            ),
        },
    ],
    generation_config={"thinking_level": "high"},
)

print(interaction.output_text)
```

## Combine both APIs in a two-stage audio pipeline {#two-stage-pipeline}

Running a frontier reasoning model over every audio clip in a high-volume stream wastes tokens when most clips are routine. Instead, use a two-stage pattern:

1. **Upload once with the Files API**

   Store the audio recording once and reuse its URI across both the Decisions API and the Interactions API.

2. **Gate and score with Gemini Decision 2**

   Run calibrated `noul`, `choice`, and `score` checks in a single forward pass with 0 output tokens.

3. **Escalate flagged audio to Gemini Neon**

   Send only the clips that cross your probability or confidence thresholds to `gemini-4-neon` for timestamped acoustic diagnosis and structured reporting.


```python
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})

uploaded_file = client.files.upload(file="episode_recording.wav")
audio_block = {
    "type": "audio",
    "uri": uploaded_file.uri,
    "mime_type": uploaded_file.mime_type,
}

# Stage 1: Fast, zero-output-token acoustic triage with Gemini Decision 2.
triage = client.decisions.create(
    model="gemini-decision-2",
    input=[audio_block],
    questions={
        "audio_disruption": {
            "type": "noul",
            "instructions": (
                "Does the recording contain abrupt audio cutoffs, dropouts, "
                "unexpected long silences, or background alarms and sirens?"
            ),
        },
        "review_priority": {
            "type": "score",
            "instructions": (
                "How much do overlapping speech, raised volume, and background "
                "noise disrupt this podcast or broadcast recording?"
            ),
            "criteria": [
                "Clean speaker turns, even volume, and minimal background noise.",
                "Brief speaker overlap or mild background noise.",
                "Repeated overlapping speech, raised voices, or distracting background noise.",
                "Sustained crosstalk, shouting, or heavy background noise that competes with speech.",
            ],
        },
    },
)

disruption = triage.answers["audio_disruption"]
review = triage.answers["review_priority"]

# Stage 2: Deep timestamped analysis with Gemini Neon only when flagged.
needs_deep_review = (
    disruption.noul >= 0.7
    or review.score >= 1.8  # 0-3 scale (0-indexed)
    or review.confidence < 0.65
)

if needs_deep_review:
    analysis = client.interactions.create(
        model="gemini-4-neon",
        input=[
            audio_block,
            {
                "type": "text",
                "text": (
                    "List each timestamp (MM:SS) where raised voices, overlapping speech, "
                    "distracting background noise, long silences, background alarms or "
                    "sirens, dropouts, or abrupt audio cutoffs occur. "
                    "Describe the observable acoustic cue and recommend an editing or "
                    "audio-engineering follow-up."
                ),
            },
        ],
        generation_config={"thinking_level": "high"},
    )
    print(analysis.output_text)
else:
    print("Passed acoustic QA; no deep review needed.")
```

## Best practices {#best-practices}

* **Evaluate on your own audio set:** Non-speech audio quality varies across microphones, compression codecs, and acoustic domains. Build a labeled test set of your recordings before shipping. Calibrate Decision 2 thresholds using the same question batch shape you plan to run in production. Questions never attend to each other, but adding or removing sibling questions can cause small numeric shifts from batch packing (see [Model calibration and migration](/docs/decisions-api#calibration-migration)). For Gemini Neon, start with `thinking_level` set to `low`, `medium`, or `high`. Reserve `xhigh` for cases where `high` falls short, because thinking tokens count toward `max_output_tokens` and can truncate output on long audio. Keep at least the 65,536-token default, and use `background` execution or continuation for [long decode](/docs/long-decode) past 65,536 tokens.
* **Name the acoustic cue in criteria:** When writing Decisions API questions, specify concrete audible signals (such as sighs, laughter, overlapping speech, abrupt cutoffs, or siren tones) rather than abstract labels.
* **Separate speech content from vocal delivery:** If you want the model to judge vocal delivery, volume, or background events independently of what was said, state that in your prompt or question instructions.
* **Pair low-confidence decisions with Neon or human review:** Use `answer.confidence` to catch ambiguous clips (for example, sarcastic laughter or muffled background sounds) instead of thresholding on `noul` or `score` alone.
* **Use clipping offsets for long recordings:** When analyzing multi-hour audio with Gemini Neon, slice targeted segments with `start_offset` and `end_offset` to keep latency and token usage bounded.

## Limitations {#limitations}

* **Audio resampling and mono mixing:** Gemini resamples audio to 16 kHz and merges multi-channel audio into a single mono channel. Tasks that depend on stereo spatial separation (left vs. right channel) or frequencies above 8 kHz are not supported.
* **Token and length limits:** Audio consumes about 32 tokens per second, with slightly higher overhead on multi-hour recordings. Gemini Neon's 1,048,576-token unified context window holds up to about 8.8 hours of audio before prompt text, thinking, and output tokens, while Gemini Decision 2 has a 262,144-token input limit (about 2.2 hours of audio before text instructions).
* **Subtle emotion and sarcasm:** Nuanced vocal emotion and sarcasm are less reliable than distinct acoustic events (such as laughter, sighs, whispers, alarms, or abrupt cutoffs). Route ambiguous or low-confidence clips to human review.
* **No dedicated audio-only resolution flag:** Unlike images, video, and PDFs, audio blocks do not accept a `resolution` parameter.
* **Decisions API scope:** The Decisions API runs on `v1beta` with `gemini-decision-2` and `gemini-decision-1` only. It does not support context caching, Batch API, or `gs://` URIs directly (use the Files API, HTTPS URLs up to 15 MB, or inline base64).

## What's next {#whats-next}

* Experiment with audio questions interactively in the [Decisions Playground](https://aistudio.google.com/apps/bundled/gemini-decisions-api-playground).
* Review supported MIME types and token counting in the [Audio understanding docs](/docs/audio).
* Compare thinking levels and long decode behavior in [What's new in Gemini Neon](/docs/whats-new-gemini-4-neon).
* Explore [Audio transcription with Gemini Transcribe 1](/docs/transcribe) (or [Live transcription](/docs/live-api/live-transcribe) for real-time streaming) if your primary goal is dedicated speech-to-text.

