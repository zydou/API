> ## AI Agent Context
> - Full documentation index: https://aistudio.google.com/llms.txt
> - Gemini Docs MCP server (consistent live info): https://gemini-api-docs-mcp.dev
> - Coding agent skills & setup guide: https://aistudio.google.com/docs/coding-agents.md
> - Step-by-step agent setup instructions: https://aistudio.google.com/docs/agent-setup-prompt.md

# What is the Gemini API CLI? (and when to use it)

Install gemini-api — One standalone binary with zero dependencies. Fast media generation for agents and developers. — [GitHub Repository](https://github.com/google-gemini/gemini-api-cli)

Related resources

[Introducing the Gemini API CLI](/learn/introducing-the-gemini-api-cli) — Preview announcement & features

[Benchmark test script](https://gist.github.com/jackwotherspoon/b754c3f90d6c45fdc9eca68eef2d8b3b) — GitHub Gist: run trials locally

[Gemini API CLI on GitHub](https://github.com/google-gemini/gemini-api-cli) — google-gemini/gemini-api-cli

[Gemini API CLI docs](/docs/cli) — Install, commands & workflows

[Gemini API skills for agents](https://github.com/google-gemini/gemini-skills/tree/main/skills/gemini-api-cli) — gemini-api-cli skill on GitHub

[Google GenAI SDKs](/docs/libraries) — Python, TypeScript, Go, Java & C#

## What is the Gemini API CLI? {#what-is-the-gemini-api-cli}

Why another CLI? In short: to make media generation fast and token-efficient for coding agents.

The [Gemini API CLI (`gemini-api`)](/docs/cli) was recently introduced in beta. This article explains what this new CLI is, what it is designed for, and - more importantly - what it is not: **it is not another coding agent**.

While "CLI" in the name might give that impression, it is actually a wrapper around the Gemini API to make it more efficient for humans and agents to leverage Gemini for certain tasks.

It is meant as a tool that you give to the agent of your choice (Antigravity, Codex, Hermes, Claude Code, etc.) to generate images, video, audio, etc., and not meant to replace that agent.

* 📹 **Generate a video in Codex?** → Install the Gemini API CLI and now you have Gemini Omni.
* 🖼️ **Create images in Hermes?** → Install the Gemini API CLI and now you have Nano Banana 🍌.

Get access to everything the Gemini API can do in one binary with no dependencies.

## How is this different? {#how-is-this-different}

Couldn’t I just do this before by asking my agent to *"Create an image of a dog using Gemini’s Nano Banana"*?

Yes, but if you did that in Claude Code it would probably do something like this:

**Search the web → read the docs → write a Python script → run the code → Get an image 🖼️**

All of the above uses tokens that go towards your quota and takes time. That is also best case - it may not search the docs and not know that Nano Banana 3 has been released and instead uses an out-of-date model string or needs to debug an error. (The [`gemini-api-dev`](https://github.com/google-gemini/gemini-skills/tree/main/skills/gemini-api-dev) skill can be used to prevent this).

The new CLI was built with agentic workflows in mind and agents are efficient at using CLIs. With the Gemini API CLI installed and a simple *"Use the gemini-api CLI for all media generation (images, video, audio)"* in your `AGENTS.md` it becomes:

**Agent execution with the CLI**

```bash
# Step 1: Discover top-level commands locally (0 network calls, compact help)
gemini-api --help || which gemini-api

# Step 2: Inspect flags for `image`
gemini-api image --help

# Step 3: Generate image directly to disk
gemini-api image "a cute dog" --output-mime-type image/jpeg --out dog.jpg
```

## Putting it to the test {#putting-it-to-the-test}

This saves both time and tokens. The Gemini API CLI also covers setting sensible defaults to the latest models while offering flags for full control.

To test the actual impact on tokens and latency, I set up a quick benchmark using [Gemini Managed Agents](/docs/custom-agents).

*Note: This same test could be done in any agent. I chose managed agents because they are a quick and easy way to spin up the Antigravity harness in its own isolated environment.*

I used two versions of the base agent, which used `gemini-3.8-flash` as the default model at the time:

* **Agent 1 (Gemini API CLI):** Pre-installed the Gemini API CLI in the environment with a single line in `AGENTS.md`: *"Use the gemini-api CLI for all media generation (images, video, audio)"*.
* **Agent 2 (Skill + Python SDK):** Added the [`gemini-api-dev`](https://github.com/google-gemini/gemini-skills/tree/main/skills/gemini-api-dev) skill so the agent had up-to-date docs and model strings when writing its Python script.

I ran each agent 10 times in a fresh sandbox with the same prompt: *"Generate me an image of a dog and save it to dog.jpg"*.

Both agents picked Nano Banana 2.1 on every run, keeping the underlying image generation call identical. (If I hadn’t provided the skill this might not have been the case).

Across all 10 runs, the Gemini API CLI won every time, using **85.8% fewer tokens on average** (50.5k vs. 355.9k) and finishing **nearly 2x faster** (64.9s vs. 126.1s):

![Total tokens for managed agent runs (CLI vs SDK)](https://www.gstatic.com/cloud-cms/7a6c1946d7375cc84b12ded37e7dab40.png)![Time spent for managed agent runs (CLI vs SDK)](https://www.gstatic.com/cloud-cms/88eee36a70d13efaa759a395d921a935.png)

### Token and latency breakdown {#token-and-latency-breakdown}

Instead of reading skill files, fetching docs over the network, installing dependencies like pillow, and writing a one-off Python script on every run, the agent with the CLI just checked `gemini-api --help` locally and then generated `dog.jpg` in one command.

*Note: If you ran this same test with a different agent harness the gap between the two may vary slightly. As the sandbox didn’t have dependencies like pillow installed so the agent had to go install it, whereas your local agent’s environment might have it.*

Here are all 20 dogs generated across the trials so that you can see the outputs are of the same quality (seems Nano Banana really loves golden retrievers):

![All 20 dogs generated across the trials](https://www.gstatic.com/cloud-cms/b012f6251144265d80d027ff7b0f281b.png)

> **Info:**
> 
> Here is the full script to run the benchmark if you want to give it a try yourself.
> 
> [View benchmark script on GitHub Gist.](https://gist.github.com/jackwotherspoon/b754c3f90d6c45fdc9eca68eef2d8b3b)

## When to use the SDK versus the CLI? {#when-to-use-the-sdk-versus-the-cli}

When you should use the [Google GenAI SDKs](/docs/libraries) versus the [Gemini API CLI](/docs/cli) comes down to the task at hand. If you are building software on top of the Gemini API and building Gemini into your product or app, use the SDK. If you are just wanting your agent to generate a quick soundtrack to a video or create a hero image for a blogpost, use the CLI.

Use cases for the Gemini API CLI:

* 🎮 - *"Add a soundtrack for the boss fight in my game"*
* 📊 - *"Create a cover image for this week’s newsletter"*
* 📹 - *"Make a 10s hero video for the landing page"*

Hopefully this helps clarify the value the Gemini API CLI brings. It is meant to augment your agentic workflows by making it more efficient to leverage all the models and multi-modal strengths Gemini provides.

We appreciate any and all feedback as we are in the beta phase. Give the [Gemini API CLI](https://github.com/google-gemini/gemini-api-cli) a try and let us know what you think. We look forward to continuing to improve it and make it even more useful for users.

## Frequently asked questions {#faq}

**How is the Gemini API CLI different from coding agents or harnesses like Antigravity?**

The Gemini API CLI is a focused tool, not an agent harness or autonomous coding system. Just as developers use the GitHub CLI (gh) to interact with GitHub from their shell, agents use gemini-api to call Gemini multimodal capabilities (such as Nano Banana, Gemini Omni, or audio transcription) without replacing the agent’s own reasoning and planning loop.

**Why provide a CLI instead of another MCP server or Python library?**

Every coding agent natively understands how to invoke shell commands, inspect --help flags, and process standard exit codes. A standalone binary eliminates the need to run persistent background server processes, author custom MCP schemas, or manage package manager dependencies inside the agent’s container.

**Does the CLI support structured JSON output for automated agent pipelines?**

Yes. The CLI includes a `--output-format json` flag across commands, enabling agents and shell scripts to parse deterministic JSON payloads directly without extracting information from human-facing text tables.

**How does authentication and billing work with the CLI?**

The CLI authenticates using your standard GEMINI_API_KEY environment variable. Billing is handled through standard Gemini API pricing, including access to the Gemini API Free tier and pay-as-you-go tokens. It does not draw from Google Workspace or Google One consumer subscription plans, which apply to web interfaces.

**Can I select specific models for lighter versus heavier tasks?**

Yes. While the CLI sets sensible defaults to the latest stable multimodal models (such as Nano Banana 3 for images and Gemini Omni 1.2 Flash for video), commands expose explicit --model flags so you or your agent can target Gemini 3.5 Flash-Lite for rapid low-cost tasks or Gemini Carbon for complex reasoning.

Supercharge your coding agent with Gemini — Equip your agent with the Gemini API CLI to generate high-fidelity images, videos, and audio in seconds. — [Get Gemini API CLI](https://github.com/google-gemini/gemini-api-cli)

