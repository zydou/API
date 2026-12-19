> ## AI Agent Context
> - Full documentation index: https://aistudio.google.com/llms.txt
> - Gemini Docs MCP server (consistent live info): https://gemini-api-docs-mcp.dev
> - Coding agent skills & setup guide: https://aistudio.google.com/docs/coding-agents.md
> - Step-by-step agent setup instructions: https://aistudio.google.com/docs/agent-setup-prompt.md

# Using Gemini API skills with coding agents

Get a Gemini API Key — Grab a starter key from Google AI Studio to start building. — [Get API Key](/apikey)

Related guides

[Gemini API skills repository](https://github.com/google-gemini/gemini-skills) — Official google-gemini/gemini-skills bundles

[Interactions API guide](/docs/interactions-overview) — Unified client.interactions.create workflows

[Custom agents guide](/docs/custom-agents#customize-inline) — Configure remote environments and inline skills

Language models have fixed training cutoffs, so coding agents often suggest deprecated packages or legacy API methods. Installing Gemini API skills provides your coding agent with accurate rules and code patterns for the current `google-genai` Python SDK and `@google/genai` TypeScript SDK.

This guide walks through how agent skills work, how to set up the official Gemini API skills, and how to use them across common developer workflows.

## What is a skill and how it works {#what-is-a-skill-and-how-it-works}

A skill is a folder of markdown files, reference documents, and scripts anchored by a required `SKILL.md` manifest. Gemini API skills follow the open [Agent Skills specification](https://agentskills.io/), which works across editors and command-line agents such as Antigravity, Claude Code, Cursor, and Codex.

### Skill directory structure

```none
my-skill/
├── SKILL.md          # Required: metadata + instructions
├── scripts/          # Optional: executable code
├── references/       # Optional: documentation
└── assets/           # Optional: templates, resources
```

When you use a skill in your development environment, the coding agent processes the bundle in three stages:

1. **Startup discovery**: The agent reads only the YAML frontmatter (`name` and `description`) from each installed `SKILL.md` file and adds the short descriptions to its system context.
2. **On-demand activation**: When your prompt matches a skill description, the agent loads the full `SKILL.md` file into its context window to read the SDK rules and code templates.
3. **Resource execution**: When a task requires detailed parameters or media processing, the instructions in `SKILL.md` direct the agent to read local guides in `references/`, run helper scripts in `scripts/`, or fetch live documentation pages from `aistudio.google.com/docs`.

### Skills compared to system prompts and tools

Skills are one of several options you can use to give your agent additional context, alongside system prompts (e.g. `AGENTS.md`) and function-calling tools. Each option has a specific use case and affects the context window differently. For example, an `AGENTS.md` file is included on every conversation turn, so putting a large SDK reference into `AGENTS.md` consumes context tokens on every turn even when you edit unrelated frontend or database code.

**Context options**

* **System prompts (e.g. `AGENTS.md`)**: Included on every conversation turn. Best for global repository rules, coding style conventions, and project architecture overview.
* **Skills (`SKILL.md` bundles)**: Loaded on demand when relevant to the prompt. Best for domain-specific SDK patterns, API migration guides, multi-step workflows, and local helper scripts.
* **Tools (Function calling)**: Loaded on demand during execution. Best for fetching live external data, querying databases, or triggering external side effects.

Packaging Gemini API instructions as modular skills keeps your global system prompt small and loads SDK guidance only when you work on Gemini features.

## Anatomy of the Gemini API skills repository {#anatomy-of-the-gemini-api-skills-repository}

The open-source [`google-gemini/gemini-skills`](https://github.com/google-gemini/gemini-skills) repository contains three skill bundles tailored to different Gemini API workloads.

### Repository layout

```none
gemini-skills/
└── skills/
    ├── gemini-api-dev/
    │   ├── SKILL.md
    │   └── references/
    │       └── migration.md
    ├── gemini-live-api-dev/
    │   └── SKILL.md
    └── gemini-omni-flash-api/
        ├── SKILL.md
        └── scripts/
            ├── upload_file.py
            └── video/
                ├── generate_video.py
                ├── inspect_video.py
                └── prep_video.py
```

* `gemini-api-dev` (also distributed as `gemini-interactions-api`)
  * `SKILL.md`: Defines core patterns for the Interactions API (`client.interactions.create`), multimodal inputs, structured outputs, function calling, context caching, and server-side conversation state. It enforces the current `google-genai` and `@google/genai` SDKs while blocking deprecated packages and legacy model identifiers.
  * `references/migration.md`: Contains a step-by-step refactoring checklist and code diffs for upgrading legacy codebases from `google-generativeai` and `generate_content` to the current Interactions API.

* `gemini-live-api-dev`
  * `SKILL.md`: Covers low-latency, bidirectional audio, video, and text streaming over WebSockets using the Gemini Live API (`client.aio.live.connect`).
  * Includes exact specifications for raw PCM audio streams (16kHz input, 24kHz output), Voice Activity Detection (VAD) interruption handling, ephemeral client tokens, and WebRTC partner integrations (LiveKit, Pipecat, and Firebase AI Logic).

* `gemini-omni-flash-api`
  * `SKILL.md`: Covers generative video workflows using Gemini video models and the Interactions API, including text-to-video, first-frame transitions, frame interpolation, and video extensions.
  * `scripts/`: Provides executable Python utilities (`upload_file.py`, `generate_video.py`, `prep_video.py`, and `inspect_video.py`) that your coding agent can invoke to pre-process media with `ffmpeg`, upload large files via the Files API, and download generated video files.


## How to install Gemini API skills {#how-to-install-gemini-api-skills}

You can install Gemini API skills globally across your machine, add them inside a single project repository, or use them directly in Google AI Studio Build.

### Pre-installed in Google AI Studio Build

If you prototype and build applications in [Google AI Studio Build](https://ai.studio/build), the Gemini API skills come pre-installed. The built-in coding agent automatically uses these skills when generating or updating application code, so no manual installation is needed.

### Install with the skills CLI

1. Open your terminal in your project directory.
2. Run the `npx skills` command to install the foundational `gemini-api-dev` skill globally so every project can use it:

**Install gemini-api-dev globally**

```bash
npx skills add google-gemini/gemini-skills --skill gemini-api-dev --global
```

To install the Live API skill or the video generation skill, replace the skill name in the command.

**Install Live API and video generation skills**

```bash
# Install the Live API skill
npx skills add google-gemini/gemini-skills --skill gemini-live-api-dev --global
# Install the video generation skill
npx skills add google-gemini/gemini-skills --skill gemini-omni-flash-api --global
```

To browse all available skills interactively before choosing which ones to install, run the list command.

**List available skills**

```bash
npx skills add google-gemini/gemini-skills --list
```

To pin a skill inside a specific repository for your team, run the install command in your project root without the `--global` flag.

### Install with Context7

If your workspace uses the Context7 toolchain, install the skills using the `ctx7` CLI.

```bash
npx ctx7 skills install /google-gemini/gemini-skills gemini-api-dev
```

### Install in Antigravity and other coding agents

Antigravity includes Gemini API skills as a built-in Google plugin. To enable it:

1. Open the settings menu in Antigravity and select *Customizations*.
2. Select *Build with Google Plugins* and download the **Gemini API** skill.

Alternatively, run the following command in your terminal to install the plugin bundle directly:

**Install Antigravity plugin**

```bash
agy plugin install https://github.com/google-gemini/gemini-skills
```

For other coding agents, such as Claude Code, Cursor, and Codex, install the skills using the universal `npx skills` command above.

## Testing your agent {#testing-your-agent}

To test that your agent is applying the skill rules during code generation, ask it to create starter code using the Interactions API.

```prompt
Write a minimal starter script that uses the Interactions API.
```

When `gemini-api-dev` is active, your coding agent will import the unified `google-genai` or `@google/genai` SDK and initialize the client. The agent will then call `client.interactions.create()` with a current model identifier selected by the skill, producing code similar to the following Python or TypeScript examples.

**Starter code generated by the agent**

Python

```python
from google import genai
# Initialize the client using the GEMINI_API_KEY environment variable
client = genai.Client()
# Create an interaction
interaction = client.interactions.create(
    model="gemini-3.8-flash",
    input="Explain how modular skills improve coding agent accuracy."
)
print(interaction.output_text)
```

TypeScript

```typescript
import { GoogleGenAI } from "@google/genai";
// Initialize the client using the GEMINI_API_KEY environment variable
const client = new GoogleGenAI({});
// Create an interaction
const interaction = await client.interactions.create({
    model: "gemini-3.8-flash",
    input: "Explain how modular skills improve coding agent accuracy.",
});
console.log(interaction.output_text);
```

If your coding agent instead generates imports from `google.generativeai` or calls `model.generate_content()`, the skill might not be active in your workspace. Restart your IDE or terminal session so the agent indexes the skill, or see the [troubleshooting section in the Gemini API documentation](/docs/coding-agents#troubleshooting).

## Developer workflows with Gemini API skills {#developer-workflows-with-gemini-api-skills}

Once you install the skills, your coding agent should automatically activate the relevant skill when your prompt involves the Gemini API. The following workflows show how the agent uses the instructions, reference files, and scripts during development.

### 1. Building a new feature with the Gemini API

```prompt
Create a starter Python script with the Gemini API that analyzes a customer review and returns a sentiment score, a category label, and a list of action items as a Pydantic object.
```

The agent activates `gemini-api-dev` and generates code using the unified `google-genai` SDK, `client.interactions.create()`, and a structured Pydantic schema configuration rather than legacy packages.

### 2. Migrating a legacy codebase

```prompt
Refactor my app to migrate away from generate_content and use the Interactions API instead.
```

The agent reads `references/migration.md` inside `gemini-api-dev` to map legacy calls to their modern equivalents. It replaces `model.generate_content()` with `client.interactions.create()`, updates response parsing to read `interaction.output_text`, and switches multi-turn chat history to `previous_interaction_id`.

### 3. Upgrading to a newer model generation

```prompt
Migrate my app to Gemini 3.8
```

Rather than doing a blind find-and-replace on model strings, the agent follows the model upgrade checklist in `references/migration.md`. First, the agent scans your repository and asks you to confirm which directories or files to update. Second, it updates old model identifiers to `gemini-3.8-flash` and adjusts breaking configuration parameters, such as removing deprecated sampling settings (`temperature`, `top_p`, `top_k`) and replacing `thinking_budget` with `thinking_level`.

### 4. Building a voice agent

```prompt
Build me a voice agent with the Live API
```

The agent activates `gemini-live-api-dev` to set up an async WebSocket session using `client.aio.live.connect()`. The skill ensures the agent configures `LiveConnectConfig` properly and streams 16kHz PCM audio frames using `session.send_realtime_input()`.

### 5. Running video generation scripts from the agent

```prompt
Use the Gemini video generation models to generate a 1080p transition video between ./assets/start_frame.png and ./assets/end_frame.png with the prompt "Slow camera pan across a mountain ridge at sunrise", and save the result to ./output/sunrise.mp4.
```

Your agent locates and runs `scripts/video/generate_video.py` using the `gemini-omni-flash-api` skill. The helper script uploads the reference frames via the Files API, calls the Interactions API with the first and last frame flags, and downloads the resulting MP4 file to your workspace.

## Using skills with managed agents {#using-skills-with-managed-agents}

In addition to local coding agents in your IDE or terminal, you can pass Gemini API skills to [managed agents](/docs/custom-agents#customize-inline) running through the Interactions API. Managed agents execute in a remote sandboxed environment (`environment={"type": "remote"}`) that automatically discovers `SKILL.md` manifests placed in the `.agents/skills/` directory.

Because the `google-gemini/gemini-skills` repository stores its bundles inside a root `skills/` folder, you can mount the GitHub repository directly to `.agents` using `environment.sources`. Mounting the repository gives the remote agent access to all three Gemini API skills, including their `references/` guides and `scripts/` utilities:

**Mount Gemini API skills in a managed agent environment**

Python

```python
from google import genai

client = genai.Client()

interaction = client.interactions.create(
    agent="antigravity-preview-09-2026",
    input="Create a Python script that extracts structured invoice data using the Gemini API.",
    environment={
        "type": "remote",
        "sources": [
            {
                "type": "repository",
                "source": "https://github.com/google-gemini/gemini-skills",
                "target": ".agents",
            },
        ],
    },
)
print(interaction.output_text)
```

JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const client = new GoogleGenAI({});

const interaction = await client.interactions.create({
  agent: "antigravity-preview-09-2026",
  input: "Create a Python script that extracts structured invoice data using the Gemini API.",
  environment: {
    type: "remote",
    sources: [
      {
        type: "repository",
        source: "https://github.com/google-gemini/gemini-skills",
        target: ".agents",
      },
    ],
  },
});
console.log(interaction.output_text);
```

You can also pass individual `SKILL.md` files inline with `"type": "inline"`, or register a reusable agent configuration with `client.agents.create()` so you do not need to pass `environment` on every request. See the [custom agents documentation](/docs/custom-agents#customize-inline) for full details.

## Next steps {#next-steps}

Gemini API skills give your coding agent accurate SDK rules, migration checklists, and helper scripts on demand without bloating your system prompt. By loading instructions only when a task requires them, skills keep your context window clean while ensuring generated code uses the unified `google-genai` and `@google/genai` SDKs.

To get started, install `gemini-api-dev` globally in your terminal or add the repository plugin to your editor. You can also author custom `SKILL.md` files inside your repository to combine official Gemini API patterns with your team's internal architecture and error-handling conventions. If you encounter an issue or want to contribute new workflows, open a pull request or issue on GitHub.

* [Gemini API skills GitHub repository](https://github.com/google-gemini/gemini-skills)
* [Agent Skills open specification](https://agentskills.io/)
* [Gemini API documentation](/docs)
* [Interactions API developer guide](/docs/interactions-overview)
* [Custom agents developer guide](/docs/custom-agents#customize-inline)

Start building with Gemini API skills — Install the official Gemini API skills in your coding agent or prototype directly in Google AI Studio Build. — [Open AI Studio Build](https://ai.studio/build)

