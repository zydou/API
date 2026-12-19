> ## AI Agent Context
> - Full documentation index: https://aistudio.google.com/llms.txt
> - Gemini Docs MCP server (consistent live info): https://gemini-api-docs-mcp.dev
> - Coding agent skills & setup guide: https://aistudio.google.com/docs/coding-agents.md
> - Step-by-step agent setup instructions: https://aistudio.google.com/docs/agent-setup-prompt.md

# Gemini 3.5 Transcribe: Developer Guide

Get started

[Transcription](/docs/transcribe) — Structured speech-to-text from audio files

[Live API](/docs/live-api/live-transcribe) — Real-time streaming transcription

[AI Studio Live Playground](/live?model=gemini-3.5-transcribe-live) — Try the model

Start building — Get an API key in Google AI Studio. — [Get API Key](/apikey)

**Gemini 3.5 Transcribe** is our dedicated state-of-the-art speech-to-text model suite engineered for high accuracy, low latency, and robust multilingual speech understanding.

Whether you’re building real-time live captioning, conversational voice agents, intelligent meeting summaries, or podcast archives, Gemini 3.5 Transcribe provides developers with a powerful, versatile speech recognition engine available for:

* **Real-time streaming with `gemini-3.5-transcribe-live`:** Connect over WebSockets or the Google Gen AI SDK via the [Live API](/docs/live-api/live-transcribe) for continuous, sub-second latency speech-to-text.
* **Audio file transcription with `gemini-3.5-transcribe`:** Transcribe audio recordings up to 1 hour long via the [Audio Transcription API](/docs/transcribe) with speaker diarization and word-level timestamps.

You can try Gemini 3.5 Transcribe today in [Google AI Studio](/) and start building with our quickstart resources.

[Gemini 3.5 Transcribe Developer Overview](https://www.youtube.com/watch?v=PWPsZssgfDo)

## State-of-the-art accuracy and performance {#state-of-the-art-accuracy-and-performance}

Gemini 3.5 Transcribe represents a major leap forward in speech recognition performance over previous generation models like Chirp:

* **Benchmark accuracy:** On Artificial Analysis’s Speech-to-Text benchmark, Gemini 3.5 Transcribe achieves a **3.6% average Word Error Rate (WER)**, placing it tied for second globally and just 0.2% behind the top spot.
* **Multilingual excellence:** On the comprehensive [FLEURS multilingual benchmark](https://deepmind.google/models/gemini-audio/ai-transcription/#performance), the model achieves a **5.50% WER in streaming mode** and **5.04% WER in batch file mode**.
* **Noisy & domain-specific speech:** Delivers minimal WER on challenging conversational speech, noisy phone calls, overlapping audio, and alphanumeric sequences such as order IDs, phone numbers, and email addresses.

## Key capabilities {#key-capabilities}

Gemini 3.5 Transcribe brings advanced features designed to enhance speech recognition accuracy and usability across applications.

### Global language coverage with automatic code-switching {#global-language-coverage-with-automatic-code-switching}

Gemini 3.5 Transcribe automatically detects speech across **85+ languages and dialects** without requiring manual configuration. The model seamlessly navigates intra-sentence and inter-sentential code-switching, adapting on the fly when speakers shift between languages mid-sentence.

### Custom vocabulary biasing {#custom-vocabulary-biasing}

Steer speech recognition toward domain-specific terms, uncommon jargon, company names, or proper nouns by passing a `custom_vocabulary` list of up to 1,000 terms in your request. This ensures high precision for technical conversations, healthcare terminology, and brand names.

### Speaker diarization and timestamps {#speaker-diarization-and-timestamps}

For prerecorded audio files, Gemini 3.5 Transcribe can distinguish between distinct voices in the recording, tagging each segment with speaker labels (such as `spk_1` and `spk_2`). It also provides millisecond-precise start and end time offsets for every recognized word, making it effortless to generate synchronized subtitles, navigable audio players, and speaker-attributed transcripts.

### Smart transcription for clean, readable text {#smart-transcription-for-clean-readable-text}

Gemini 3.5 Transcribe introduces **smart transcription mode** (`mode: {"type": "smart"}`), going beyond literal verbatim speech recognition to deliver polished, reader-ready transcripts:

* **Disfluency removal:** Filters out conversational filler words (“um”, “uh”, “ like”, “you know”), stuttering, and false starts.
* **Inline self-corrections:** Naturally resolves spoken changes of mind (e.g., “*Let's meet on Tuesday, actually no, Wednesday at 2*” becomes “*Let's meet on Wednesday at 2:00 PM*”).
* **Structured formatting:** Automatically formats spoken lists into numbered items or bullet points, formats dates and currencies, and applies proper punctuation and sentence casing.

![A comparison table showing spoken audio versus Smart Transcription Mode output. Row one: spoken hesitation 'Um, so for the meeting, I think we should, uh, invite Alice and, wait no, Bob and Carol' cleans up to 'For the meeting, I think we should invite Bob and Carol.' Row two: continuous speech 'First item review budget second item finalize timeline third item send recap' is converted into a formatted, numbered list with three items.](https://www.gstatic.com/cloud-cms/1d203933583d0eddbcbe2d6803cdf5b8.png)

> **Info:**
> 
> Smart transcription is integrated in AI Studio Build, so you can vibe code apps just by speaking.
> 
> [Try it](/apps)

## Powering voice experiences across Google {#powering-voice-experiences-across-google}

Gemini 3.5 Transcribe is already powering advanced voice capabilities across Google’s ecosystem, including Gboard on Android and Gemini App on macOS, and is coming soon to Chrome browsers. In Google Antigravity, it leverages screen context and editor state to achieve pinpoint transcription accuracy across filenames, terminal commands, and active code documents.

## Start building with the Gemini API {#start-building-with-the-gemini-api}

Upload an audio recording and transcribe it with speaker diarization, word timestamps, and custom vocabulary.

```python
from google import genai

client = genai.Client()

audio_file = client.files.upload(file="path/to/sample.mp3")

interaction = client.interactions.create(
    model="gemini-3.5-transcribe",
    input=[
        {
            "type": "audio",
            "uri": audio_file.uri,
            "mime_type": audio_file.mime_type,
        }
    ],
    generation_config={
        "transcription_config": {
        "mode": "smart",
        }
    },
)

print(interaction.output_text)
```

## Real-time live streaming transcription {#real-time-live-streaming-transcription}

Stream microphone audio over a low-latency bidirectional WebSocket connection using `gemini-3.5-transcribe-live`.

```python
import asyncio
from google import genai
from google.genai import types

client = genai.Client()
model = "gemini-3.5-transcribe-live"

config = types.LiveConnectConfig(
    response_modalities=["TEXT"],
    input_audio_transcription=types.AudioTranscriptionConfig(
        language_codes=[],  # Automatic language detection across 85+ languages
        mode="SMART",        # Smart transcription mode with disfluency removal
    ),
)

async def main():
    async with client.aio.live.connect(model=model, config=config) as session:
        print("Connected to Live Transcription")

        # Receive streaming interim hypotheses and final transcripts
        async for response in session.receive():
            server_content = response.server_content
            if not server_content:
                continue

            # Real-time interim preview for live captions
            if server_content.interim_input_transcription:
                print(f"\n[Interim] {server_content.interim_input_transcription.text}", end="", flush=True)

            # Finalized transcript
            if server_content.input_transcription:
                print(f"\n[Final] {server_content.input_transcription.text}")

if __name__ == "__main__":
    asyncio.run(main())
```

## Enterprise availability {#enterprise-availability}

Gemini 3.5 Transcribe is also available for enterprise customers via the [Gemini Enterprise Agent Platform](https://console.cloud.google.com/agent-platform/studio/multimodal-live?model=gemini-3.5-transcribe-live-preview) and coming soon to [Gemini Enterprise for Customer Experience](https://cloud.google.com/gemini-enterprise-cx).

## Explore developer resources {#explore-developer-resources}

* **Google AI Studio:** Try the model in the [AI Studio Live Playground](/live?model=gemini-3.5-transcribe-live).
* **Cookbook:** Explore the [Gemini 3.5 Transcribe quickstart notebook](https://colab.research.google.com/drive/1py8z3YscD9SaYBshBW7k6y6V6TbcB8PF?usp=sharing) for end-to-end recipes.
* **Documentation:** Review the [Audio Transcription Guide](/docs/transcribe) and [Live Transcription Guide](/docs/live-api/live-transcribe).
* **Model card:** Learn more on the [Gemini 3.5 Transcribe Model Overview](/docs/models/gemini-3.5-transcribe).

Ready to build with Gemini 3.5 Transcribe? — Get an API key in Google AI Studio — [Get API Key](/apikey)

