> ## AI Agent Context
> - Full documentation index: https://aistudio.google.com/llms.txt
> - Gemini Docs MCP server (consistent live info): https://gemini-api-docs-mcp.dev
> - Coding agent skills & setup guide: https://aistudio.google.com/docs/coding-agents.md
> - Step-by-step agent setup instructions: https://aistudio.google.com/docs/agent-setup-prompt.md

# Introducing the Gemini API CLI

Google AI Studio — Get a Gemini API key to start using the Gemini API CLI in your terminal. — [Get API key](/apikey)

Resources & related guides

[GitHub repository](https://github.com/google-gemini/gemini-api-cli) — google-gemini/gemini-api-cli

[Installation guide](https://github.com/google-gemini/gemini-api-cli#installation) — macOS, Linux, Windows & Go

[Gemini API skills for coding agents](/learn/gemini-api-skills) — Agent skills & workflows

[Managed Agents in the Gemini API](/learn/managed-agents-updated-harness-files-credentials) — Agent harness, Files API & credentials

[Gemini API documentation](/docs) — Models, media & Interactions API

Today we're releasing the experimental preview of the [Gemini API CLI](https://github.com/google-gemini/gemini-api-cli) (`gemini-api`), a zero-dependency binary that brings Google's latest reasoning models, media generation, multimodal analysis, and [Managed Agents](/learn/managed-agents-updated-harness-files-credentials) into your terminal and coding agents.

Install the `gemini-api` CLI on macOS and Linux (`bash`), Windows (`powershell`), or from source (`go`):

**Install the gemini-api CLI**

Bash

```bash
# Install on macOS and Linux
curl -fsSL https://raw.githubusercontent.com/google-gemini/gemini-api-cli/main/scripts/install.sh | bash
```

PowerShell

```powershell
# Install on Windows
iwr -useb https://raw.githubusercontent.com/google-gemini/gemini-api-cli/main/scripts/install.ps1 | iex
```

Go

```bash
# Install with Go
go install github.com/google-gemini/gemini-api-cli/cmd/gemini-api@latest
```

See the [installation instructions on GitHub](https://github.com/google-gemini/gemini-api-cli#installation) for version pinning and manual binary downloads.

## Expanding the Gemini developer stack {#expanding-the-gemini-developer-stack}

Applications and AI agents talk to models differently. Production services need typed client libraries. Humans in the shell and autonomous agent loops need a stateless, self-describing CLI with predictable inputs and clean outputs.

Without a dedicated CLI, agents guess model IDs, write throwaway SDK scripts, and dump raw base64 payloads into their context windows.

The Gemini developer stack has 3 layers:

* **[Gemini API](/docs):** The multimodal foundation for reasoning (Gemini 3.8 Flash), media generation (Gemini Nano Banana 2.1, [Gemini Omni 1.1 Flash](/docs/video), Lyria 3.5, [Gemini 3.8 Flash TTS](/learn/gemini-3-8-flash-tts-developer-guide)), and [Managed Agents](/learn/managed-agents-updated-harness-files-credentials) ([Deep Research](/learn/deep-research-developer-guide), Antigravity).
* **[Google Gen AI SDKs](/docs/libraries):** Client libraries in Python, TypeScript, Go, and Java for production applications and backend services.
* **[Gemini API CLI](https://github.com/google-gemini/gemini-api-cli) (`gemini-api`):** A stateless, zero-dependency binary for macOS, Linux, and Windows that gives developers and shell-capable agents direct access to the API.

![Architecture diagram of the Gemini developer stack showing the Gemini API foundation supporting Google Gen AI SDKs (Python, TypeScript, Go, Java) and the Gemini API CLI](https://www.gstatic.com/cloud-cms/5e625f9351d93a3634174d7ceac3a43c.webp)

## Choose the right layer for your workflow {#choose-the-right-layer-for-your-workflow}

Use the gemini-api CLI for shell pipelines and coding agents, the Gen AI SDKs for application backends, or the REST and Interactions API specs directly.

[Gemini API CLI](https://github.com/google-gemini/gemini-api-cli) — New · CLI — Stateless, zero-dependency CLI binary for terminal exploration, multimodal asset generation, and coding agent execution rails.

[Google Gen AI SDKs](/docs/libraries) — Client libraries — Typed client libraries in Python, TypeScript, Go, and Java for embedding Gemini into production services.

[Gemini API & Managed Agents](/docs) — Foundation — Unified multimodal endpoints for Gemini 3.8 Flash, Nano Banana 2.1, Omni 1.1 Flash, Lyria 3.5, and Deep Research.

## From your terminal to agents {#from-your-terminal-to-agents}

Run intent-based commands with the `gemini-api` CLI to test prompts, generate media, analyze documents or YouTube videos, and transcribe audio. Media commands write files straight to disk and print only the file path to stdout, so they drop cleanly into shell pipelines.

### 1. Explore models and generate visual assets {#explore-models-and-generate-visual-assets}

Start by exploring commands and models interactively, or generating images and video clips directly to `./assets/`:

```bash
# Explore commands interactively or list available models
gemini-api explore
gemini-api models

# Generate images and video directly to disk (prints only the file path to stdout)
gemini-api image "Isometric icon of a distributed database" --out ./assets/
gemini-api video "A slow camera move through a sunlit workshop" --out ./assets/
```

**Images and video created from the shell**

Real outputs written to disk by the gemini-api image and gemini-api video CLI commands above.

[Isometric distributed database icon](https://github.com/google-gemini/gemini-api-cli) — Written to ./assets/ — gemini-api image — Generated with a single CLI command and written directly to ./assets/ with only the file path printed to stdout. — ![Isometric icon of a distributed database generated by the gemini-api CLI](https://www.gstatic.com/cloud-cms/e8b2e8d86474b325b61b37ae69c4453a.jpg)

[Sunlit workshop camera move](https://github.com/google-gemini/gemini-api-cli) — MP4 output — gemini-api video — Video clip generated from the terminal without manual polling scripts or base64 decoding. — ![Sunlit workshop video frame generated by the gemini-api CLI](https://www.gstatic.com/cloud-cms/36b8babdefd2791f875dcc12401e1994.webp)

### 2. Synthesize multi-speaker speech and music {#synthesize-multi-speaker-speech-and-music}

Synthesize multi-speaker dialogue with Gemini 3.8 Flash TTS and generate instrumental background tracks with Lyria 3.5:

```bash
# Generate multi-speaker speech and background music to disk
gemini-api tts "Alice: Deployment succeeded! Bob: Let's ship it." \
  --multi-speaker "Alice=Kore,Bob=Puck"
gemini-api music "Lo-fi ambient background track for a focus app" --out ./assets/
```

Listen to multi-speaker TTS, music, and transcription audio samples

[Multi-speaker TTS](https://www.gstatic.com/cloud-cms/6e34690ce77d8d503f1b6d27a53f1dc9.wav)

[Lyria focus track](https://www.gstatic.com/cloud-cms/609ff48aa20f3b472a7bed29921a8a6b.wav)

[Earnings call audio](https://www.gstatic.com/cloud-cms/05372404e6dde2e5db67bdb36cec3d80.wav)

### 3. Analyze documents and transcribe audio to SRT {#analyze-documents-and-transcribe-audio-to-srt}

Pass local PDFs, images, or audio files with `-i` to summarize documents or transcribe audio into timestamped SRT subtitles:

```bash
# Analyze documents and transcribe audio to SRT
gemini-api analyze -i architecture.pdf "Summarize the key bottlenecks"
gemini-api transcribe -i earnings_call.mp3 --format srt --out earnings_call.srt

# Generated earnings_call.srt:
# 1
# 00:00:03,000 --> 00:00:07,000
# Speaker 1: Welcome to the third quarter earnings call.
#
# 2
# 00:00:16,000 --> 00:00:20,000
# Speaker 1: Revenue grew 20% year-over-year.
```

### 4. Launch and poll background Managed Agents {#launch-and-poll-background-managed-agents}

Delegate multi-step research or coding tasks to background [Managed Agents](/learn/managed-agents-updated-harness-files-credentials) such as [Deep Research](/learn/deep-research-developer-guide), capture the interaction ID with `--jq`, and poll for structured results:

```bash
# Start a background Deep Research run and capture its interaction ID
INTERACTION_ID=$(gemini-api agent run "Research battery recycling approaches and cite sources" \
  --agent deep-research-preview-04-2026 \
  --background \
  --stream=false \
  --jq '.id')

# Check progress or retrieve structured JSON output
gemini-api agent status "$INTERACTION_ID" --stream=false --output-format json
```

### Inside Google Antigravity {#inside-google-antigravity}

Native integration with [Google Antigravity](https://antigravity.google/) is coming soon, and you can already use the `gemini-api` CLI inside Antigravity today. Antigravity calls the `gemini-api` CLI directly and works with the returned file path or interaction ID. Here's how to try it:

1. **Install and authenticate:** Install the `gemini-api` CLI (or ask Antigravity to install it for you) and set your [`GEMINI_API_KEY`](/apikey).
2. **Prompt Antigravity:** Ask Antigravity to use the `gemini-api` CLI to generate images, video, audio, or music, analyze documents, or run background agents.

In Antigravity 2.0, we asked Gemini to use the `gemini-api` CLI to generate a hero video for this release. It ran `gemini-api video` in the workspace to create the clip:

![In Antigravity 2.0, Gemini runs the gemini-api CLI directly in the workspace to generate a launch clip](https://www.gstatic.com/cloud-cms/98075d518f5576a9f77c2107c7bf276b.png)

### Inside any coding or autonomous agent {#inside-any-coding-or-autonomous-agent}

The `gemini-api` CLI works with any coding agent that has shell access, including Claude Code, Codex, OpenClaw, Hermes, Cursor, or your own custom loop.

Every command in the `gemini-api` CLI is self-describing offline. Agents can inspect commands and flags via `--help` or `--usage` (machine-readable KDL), check request schemas with `--schema`, validate calls without network access via `--dry-run`, and parse clean `--output-format json` or compact `toon` output with inline `--jq` filtering.

Configure your API key in your environment, your OS keychain, or `~/.config/gemini-api/config.yaml`, or run `gemini-api configure` for an interactive setup UI:

**Configure your Gemini API key**

```bash
# Export in your environment or save to your OS keychain
export GEMINI_API_KEY="your-api-key"
gemini-api configure --api-key "your-api-key"

# Or launch the interactive CLI configuration UI
gemini-api configure
```

Then tell your agent to use the `gemini-api` CLI in your prompt (or add it to `AGENTS.md`) when you need media generation, file analysis, or background Managed Agents:

```prompt
Build the landing page. Use the gemini-api CLI to generate an image of "Minimalist hero illustration of a cloud server" in ./public/hero.jpg and a welcome voiceover saying "Welcome to the new developer portal." in ./public/intro.wav.
```

## Getting started and early feedback {#getting-started-and-early-feedback}

This v0.4.x release of the `gemini-api` CLI is an experimental preview evolving alongside the [Gemini Interactions API](/docs/interactions). We're actively shaping the CLI command surface and want your feedback.

### Get up and running with the gemini-api CLI in 4 steps {#get-up-and-running-with-the-gemini-api-cli-in-4-steps}

1. **Install the gemini-api CLI binary**

   Run the automated installer for macOS/Linux or Windows PowerShell, or install from source with `go install`.

2. **Authenticate with your Gemini API key**

   Export `GEMINI_API_KEY` in your shell environment or save it to your OS keychain with `gemini-api configure`.

3. **Verify your CLI setup offline**

   Run `gemini-api whoami` to verify credentials and `gemini-api generate "Hello from my agent" --dry-run` to validate requests without network calls.

4. **Explore CLI commands and schemas**

   Inspect available commands and models with `gemini-api explore`, `gemini-api models`, and `gemini-api image --schema`.


**Verify and explore the gemini-api CLI**

```bash
# Verify credentials and validate requests offline
gemini-api whoami
gemini-api generate "Hello from my agent" --dry-run

# Explore commands, models, and schemas
gemini-api --help
gemini-api explore
gemini-api models
gemini-api image --schema
```

> **Info:**
> 
> **Share your feedback on GitHub.** Check out the [Gemini API CLI repository](https://github.com/google-gemini/gemini-api-cli), try the `gemini-api` CLI in your terminal and agent workflows, and report issues or feature requests.
> 
> [Report issues on GitHub Issues →](https://github.com/google-gemini/gemini-api-cli/issues)

## Frequently asked questions {#faq}

**When should I use the gemini-api CLI instead of the Google Gen AI SDKs?**

Use the typed Google Gen AI SDKs (Python, TypeScript, Go, Java) when embedding Gemini into production application codebases and backend services. Use the `gemini-api` CLI for interactive terminal workflows, shell scripts, and autonomous coding agents where a stateless CLI binary avoids throwaway scripts and raw base64 payloads.

**How does the gemini-api CLI prevent context window bloat in coding agents?**

In the `gemini-api` CLI, media generation commands (`image`, `tts`, `music`, `video`) write binary files directly to disk and print only the output file path to stdout. Agents can also pass `--output-format json`, compact `toon` output, or inline `--jq` filters to extract only the fields they need.

**Which coding agents work with the Gemini API CLI?**

Any agent with shell access can use the `gemini-api` CLI out of the box, including Google Antigravity, Claude Code, Codex, OpenClaw, Hermes, Cursor, or custom agent loops. Everything an agent needs is self-describing offline via `--help`, `--usage` (KDL), `--schema`, and `--dry-run`.

**How do I configure authentication for the gemini-api CLI?**

Set `GEMINI_API_KEY` in your environment, run `gemini-api configure --api-key "your-api-key"` to store it in your OS keychain or `~/.config/gemini-api/config.yaml`, or run `gemini-api configure` for an interactive CLI configuration prompt.

Try the Gemini API CLI in your terminal and agents — Install the experimental v0.4.x preview on macOS, Linux, or Windows and share your feedback on GitHub. — [Explore on GitHub](https://github.com/google-gemini/gemini-api-cli)

