> ## AI Agent Context
> - Full documentation index: https://aistudio.google.com/llms.txt
> - Gemini Docs MCP server (consistent live info): https://gemini-api-docs-mcp.dev
> - Coding agent skills & setup guide: https://aistudio.google.com/docs/coding-agents.md
> - Step-by-step agent setup instructions: https://aistudio.google.com/docs/agent-setup-prompt.md

# Get Started with OpenClaw and Gemini

Get a Gemini API Key — Grab a free key from Google AI Studio to start building. — [Get API Key](/apikey)

Related Guides

[Gemini Models Overview](/docs/models) — Compare speed, reasoning, and context sizes across Gemini models

[Grounding with Google Search](/docs/grounding?mode=search) — Connect models to live web search with citations

[OpenClaw Google Provider Docs](https://docs.openclaw.ai/providers/google) — Official OpenClaw integration guide for Google AI

[Gemini Live API Guide](/docs/live) — Bidirectional real-time voice streaming

[Function Calling with Gemini](/docs/function-calling) — Build custom tools and structured API integrations

[OpenClaw](https://openclaw.ai/) is an open-source personal AI assistant ([OpenClaw 2.0](https://openclaw.ai/blog/openclaw-2-accidentally)) engineered to run locally on your devices, integrate with your everyday messaging channels, and execute real-world tasks. By pairing OpenClaw with the Google Gemini API, you get an ideal foundation for agentic computing: high token throughput ([+300 token/sec](https://artificialanalysis.ai/#speed)), massive context windows, and zero-configuration Google Search grounding. Whether you interact through the browser Control UI or connect your Claw to Telegram, Discord, WhatsApp, or Slack, OpenClaw operates under your rules with persistent cross-session memory, full filesystem access, browser automation, and sandboxed shell execution. Learn more in the [OpenClaw documentation](https://docs.openclaw.ai) and explore the [Gemini API documentation](/docs).

## What OpenClaw Can Do {#what-openclaw-can-do}

Chat From Anywhere — Talk to your assistant from the browser Control UI, Telegram, Discord, WhatsApp, or Slack without changing backends.

Native Web Search Grounding — Gemini automatically searches Google and returns inline citations whenever fresh context is needed. No extra search keys required.

Integrated Local Tooling — Equipped with browser automation, local terminal execution, and direct filesystem access to run workflows for you.

Persistent Memory — Keeps memory across conversations so it knows your preferences, projects, and working style.

Get a Gemini API Key — Grab a free key from Google AI Studio to start building. — [Get API Key](/apikey)

## 1. Install OpenClaw 2.0 {#1-install-openclaw-2-0}

Install OpenClaw globally using npm. For release details, see the [OpenClaw v2026.8.1 release notes](https://docs.openclaw.ai/releases/2026.8.1).

```bash
npm install -g openclaw@2026.8.1

# Verify installation
openclaw --version
# Output: OpenClaw 2026.8.1 (ea80657)
```

## 2. Configure Gemini authentication {#2-configure-gemini-authentication}

Get a free API key from [Google AI Studio](/apikey). You can read the [Gemini API Quickstart](/docs/quickstart) for details on authentication and rate limits.

Export your key in your terminal and run onboarding to save it into OpenClaw's local profile store:

```bash
export GEMINI_API_KEY="your-gemini-api-key-here"

openclaw onboard --non-interactive --accept-risk --skip-health \
  --mode local \
  --auth-choice gemini-api-key \
  --gemini-api-key "$GEMINI_API_KEY"
```

> **Info:**
> 
> **No Extra Search Key Needed:** You can safely ignore any onboarding suggestion about configuring Brave search keys. Gemini handles search natively via [Google Search grounding](/docs/grounding?mode=search). See the [OpenClaw search tool documentation](https://docs.openclaw.ai/tools/gemini-search) for details.
> 
> [View Gemini models.](/docs/models)

## 3. Select your Gemini model {#3-select-your-gemini-model}

OpenClaw is model-agnostic across Google's Gemini lineup. You can set any model from the [Gemini models guide](/docs/models) depending on what you need, such as Flash for fast interactive turns or Pro for deep multi-step coding.

Set [**Gemini 3.8 Flash**](/docs/models/gemini-3.8-flash) as your default agent model, then inspect your provider setup:

```bash
# Set Gemini 3.8 Flash as default agent model
openclaw models set google/gemini-3.8-flash

# Verify model discovery and authentication status
openclaw models list --provider google
```

> **Info:**
> 
> **Model Agnostic:** OpenClaw supports all Gemini models. Switch models anytime with `openclaw models set <model-name>`. If OpenClaw warns that the model is not in the local catalog, you can safely ignore it. OpenClaw resolves and validates the model against Google AI Studio upon your first turn.

## 4. Test inference via CLI {#4-test-inference-via-cli}

Run a standalone agent turn directly in your terminal to verify that authentication and model inference work:

```bash
openclaw agent --local --agent main --message "Hello! What model are you running?"
```

**Output**

```none
I am currently running on google/gemini-3.8-flash.
What would you like to call me?
```

![OpenClaw CLI setup running Gemini in terminal](https://www.gstatic.com/cloud-cms/844907bd58c4e555a74696c4c4a8c380.webp)

## 5. Start the gateway & launch Control UI {#5-start-the-gateway-launch-control-ui}

Set the gateway to local mode and start it. Then open the browser Control UI dashboard at `http://127.0.0.1:18789/` authenticated with your local session token:

```bash
# Set gateway to local mode and start it
openclaw config set gateway.mode local
openclaw gateway run

# Open the dashboard in your browser
openclaw dashboard
```

![OpenClaw Control UI connected to Gemini](https://www.gstatic.com/cloud-cms/52072f79186fdb69b7c380d46f3f0de9.png)

## Google Search Grounding (enabled by default) {#google-search-grounding-enabled-by-default}

Google Search grounding is enabled by default when `GEMINI_API_KEY` is present. You do not need extra configuration or search keys. In chat sessions, Gemini autonomously runs web searches with citations whenever fresh context is needed. For details, see the [OpenClaw search tool documentation](https://docs.openclaw.ai/tools/gemini-search) and Google's [Search Grounding guide](/docs/grounding?mode=search).

Test search grounding directly from your terminal:

```bash
openclaw capability web search --query "Latest gemini models"
```

![Google Search grounding with citations in OpenClaw Control UI](https://www.gstatic.com/cloud-cms/817ff603f82ee5873ff344a59461af9b.webp)

## Using other Gemini capabilities {#using-other-gemini-capabilities}

OpenClaw also connects to Google's specialized multimodal models. You can configure dedicated models for image, video, and audio tasks:

* **[Image Generation](https://docs.openclaw.ai/tools/image-generation):** Set Google's image model with `openclaw models set-image google/gemini-3.1-flash-image` (see [Gemini Vision documentation](/docs/image-understanding)).
* **[Video Generation](https://docs.openclaw.ai/tools/video-generation):** Generate 4–8s videos with `google/veo-3.1-fast-generate-preview`.
* **[Music Generation](https://docs.openclaw.ai/tools/music-generation):** Prompt-driven music via `google/lyria-3-clip-preview`.
* **[Text-to-Speech](https://docs.openclaw.ai/providers/google#text-to-speech):** Gemini batch TTS with style prompting (`gemini-3.1-flash-tts-preview`).
* **[Realtime Voice](https://docs.openclaw.ai/providers/google#realtime-voice):** Low-latency bidirectional voice streams using the [Gemini Live API](/docs/live) (`gemini-3.1-flash-live-preview`).

For the latest model variants, context lengths, and quotas, consult the official [Gemini models guide](/docs/models) and the [OpenClaw Google documentation](https://docs.openclaw.ai/providers/google).

## Connecting chat channels {#connecting-chat-channels}

Connect your Gemini assistant to your messaging apps using CLI commands. Review the [OpenClaw channels documentation](https://docs.openclaw.ai/channels) for setup steps on each platform:

```bash
# Browse all supported channels
openclaw channels list --all

# Interactive setup wizard
openclaw channels add

# Add Telegram bot
openclaw channels add --channel telegram --token "<BOT_TOKEN>"

# Add WhatsApp via QR code terminal login
openclaw channels login --channel whatsapp

# Add Discord bot
openclaw channels add --channel discord --token "<BOT_TOKEN>"

# Verify channel status
openclaw channels status --probe
```

## Frequently Asked Questions {#faq}

**Which Gemini models can you use with OpenClaw?**

OpenClaw works with any model supported by the Gemini API. You can run Gemini Flash models for fast interactive agent loops, Gemini Pro models for complex reasoning and large codebases, or the Gemini Live API for real-time voice streaming. Check the Gemini models guide for the latest model variants, capabilities, and context sizes. You can switch your active model at any time with openclaw models set MODEL_NAME.

**Do you need a separate API key for web search grounding?**

No. When you set GEMINI_API_KEY, OpenClaw uses Gemini's native Google Search grounding. Searches run through the Gemini API with citations included, so you do not need third-party search keys like Brave or Bing.

**Where does OpenClaw store memory and credentials?**

OpenClaw runs locally on your machine. Credentials, conversation history, tool settings, and memory profiles stay in your local profile directory. You control which tools are enabled and how permissions run.

**Can you run OpenClaw on a headless server?**

Yes. Run openclaw gateway install && openclaw gateway start to register OpenClaw as a persistent background daemon. You can then connect Telegram, Discord, or WhatsApp to chat with your assistant without keeping a terminal window open.

Start Building with OpenClaw and Gemini — Get a free API key from Google AI Studio, install OpenClaw, and launch your assistant in under a minute. — [Get Gemini API Key](/apikey)

