> ## AI Agent Context
> - Full documentation index: https://aistudio.google.com/llms.txt
> - Gemini Docs MCP server (consistent live info): https://gemini-api-docs-mcp.dev
> - Coding agent skills & setup guide: https://aistudio.google.com/docs/coding-agents.md
> - Step-by-step agent setup instructions: https://aistudio.google.com/docs/agent-setup-prompt.md

# Summarize YouTube videos with AI in Google AI Studio

[Summarize a video](/prompts/new_chat)

### Key steps {#key-steps}

* **Paste a link**: Drop a public YouTube URL into a new chat.
* **Ask for a summary**: Say how long and for whom.
* **Dig in by timestamp**: Ask about any moment using MM:SS.

Deep-dive guides

[Agentic video understanding](/docs/video-understanding#agentic-video-understanding) — Zoom into key frames with up to 88% fewer tokens

[Video understanding docs](/docs/video-understanding) — Clipping offsets, FPS controls, and Files API

## Understand what's on screen, not just what's said {#understand-what-s-on-screen-not-just-what-s-said}

Caption-only tools miss everything that is not spoken aloud. Because Gemini inspects video frames alongside the audio track, it can read presentation slides, inspect code in terminal walkthroughs, and explain diagrams shown on screen.

For long lectures, keynotes, and webinars, Gemini supports [agentic video understanding](/docs/video-understanding#agentic-video-understanding). Instead of decoding every frame at high resolution upfront, the model scans the timeline first and dynamically zooms into high-resolution frames only around relevant moments, cutting token usage by up to 88%.

## What you can extract from any public video {#what-you-can-extract-from-any-public-video}

Summaries are just the start. Ask for structured outputs tailored to your workflow, from timestamped chapter breakdowns to study guides and actionable code snippets.

Summarize lectures and talks — Turn hour-long talks or recorded lectures into concise takeaways, executive briefings, or study notes.

Query moments by timestamp — Ask about specific MM:SS moments to inspect on-screen details, or request approximate chapter markers for a quick overview.

Inspect on-screen slides and code — Read slide presentations, whiteboard sketches, terminal commands, and charts shown on screen.

Ask follow-up questions — Continue the chat to clarify technical points, extract quotes, or probe deeper into any section.

## Summarize in Google AI Studio Playground {#summarize-in-google-ai-studio-playground}

1. **Open a new chat**

   Go to [Google AI Studio Playground](/prompts/new_chat), sign in, and start a new chat.

2. **Add the YouTube video**

   Paste the YouTube link into the prompt box, or select YouTube Video from the add menu. For long talks or lectures, click the video card to toggle [Agentic video understanding](/docs/video-understanding#agentic-video-understanding) on - this enables Gemini to dynamically scan the video and focus high-resolution processing only on relevant moments, cutting token usage by up to 88% compared to standard static processing.

3. **Ask for the summary you want**

   Be specific about length, format, and who it's for. The more detail you give, the more useful the answer.

4. > **Prompt tip**
   > 
   > Ask for key takeaways and chapter milestones.

5. ```prompt
   Summarize this video in 3 to 5 key takeaways, followed by a high-level chapter outline of major topics with approximate timestamps. Highlight any key code, diagrams, or conclusions shown on screen.
   ```

6. **Ask follow-up questions in the chat**

   Treat the video like an ongoing conversation. You can ask Gemini to expand on technical points, explain diagrams shown on screen, or dig into specific moments using `MM:SS` timestamps (such as `04:15`).


## Summarize with the Gemini API {#summarize-with-the-gemini-api}

Pass public YouTube URLs directly as file data in your API request alongside your prompt. You only need a Gemini API key stored in your environment. Install the Google GenAI SDK using `pip install google-genai` or `npm install @google/genai`.

**Summarize a YouTube URL with the Gemini API**

Python

```python
from google import genai

client = genai.Client()

interaction = client.interactions.create(
    model="gemini-3.8-flash",
    input=[
        {"type": "text", "text": "Summarize the key takeaways and provide high-level chapter milestones with approximate timestamps."},
        {
            "type": "video",
            "uri": "https://www.youtube.com/watch?v=OyimE74UMF8"
        }
    ]
)

print(interaction.output_text)
```

JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const ai = new GoogleGenAI({});

const interaction = await ai.interactions.create({
  model: "gemini-3.8-flash",
  input: [
    { type: "text", text: "Summarize the key takeaways and provide high-level chapter milestones with approximate timestamps." },
    {
      type: "video",
      uri: "https://www.youtube.com/watch?v=OyimE74UMF8",
    }
  ],
});

console.log(interaction.output_text);
```

cURL

```bash
curl -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemini-3.8-flash",
    "input": [
      {"type": "text", "text": "Summarize the key takeaways and provide high-level chapter milestones with approximate timestamps."},
      {
        "type": "video",
        "uri": "https://www.youtube.com/watch?v=OyimE74UMF8"
      }
    ]
  }' 2> /dev/null
```

## Video limits to know {#video-limits-to-know}

Key boundaries for YouTube URLs in AI Studio and the Gemini API.

Public videos only — Public URLs only. For unlisted or private videos, upload raw files directly.

8-hour daily free cap — Free tier includes 8 hours of video per day. Paid tiers remove this cap.

Up to 10 videos at once — Pass up to 10 YouTube URLs in one prompt to contrast multiple videos.

Up to 3 hours per video — Supports up to 3 hours per video. Agentic mode cuts token usage by 88%.

## Frequently asked questions {#faq}

**Can Gemini summarize a YouTube video directly from a link without downloading it?**

Yes. Paste any public YouTube link directly into Google AI Studio or pass it to the Gemini API. Gemini processes visual frames and the audio track natively on Google's backend, you do not need to download video files, extract MP3s, or copy transcripts manually.

**Can Gemini summarize private or unlisted videos?**

No. Gemini only processes public YouTube videos. Because private and unlisted videos require creator authentication and restricted permissions, they cannot be accessed through a YouTube URL. For private or unlisted recordings, upload the video file directly into Google AI Studio or through the Files API.

**Why does the player say 'Playback on other websites has been disabled by the video owner'?**

This notice only affects the inline browser player preview in Google AI Studio when a creator turns off third-party embedding on YouTube. It does not stop Gemini from analyzing the video. Gemini processes public videos on Google's backend, so the model still inspects visual frames, listens to the audio track, and answers your questions even if the video won't play inside the browser widget.

**What does turning Agentic video understanding on or off do?**

Static mode (off) samples the entire video uniformly at 1 frame per second. This is best for short clips under two minutes where every second matters. [Agentic mode](/docs/video-understanding#agentic-video-understanding) (on) enables Gemini to act as an agent with video tools: it reviews the timeline and transcript first, then selectively zooms into high-resolution frames only around relevant moments. For talks and lectures, agentic mode reduces token usage by up to 88% and speeds up responses.

**How long can a YouTube video be when summarizing with Gemini?**

You can process videos up to roughly 3 hours long at low resolution or about 1 hour at default settings. Projects on the free-of-cost tier can process up to 8 hours of YouTube video per day without billing.

**Can I summarize more than one YouTube video at once?**

Yes. You can pass up to 10 public YouTube URLs in a single prompt or API call. This lets you synthesize insights across an entire playlist, contrast different speaker perspectives, or compare competing presentations side by side.

Summarize your first video — Paste a YouTube link into Google AI Studio and see what Gemini finds. — [Try it in AI Studio](/prompts/new_chat)

