> ## AI Agent Context
> - Full documentation index: https://aistudio.google.com/llms.txt
> - Gemini Docs MCP server (consistent live info): https://gemini-api-docs-mcp.dev
> - Coding agent skills & setup guide: https://aistudio.google.com/docs/coding-agents.md
> - Step-by-step agent setup instructions: https://aistudio.google.com/docs/agent-setup-prompt.md

# Gemini Carbon: Developer Guide

Try Gemini Carbon — Test prompts in Playground or create apps in Build. — [Playground](/prompts/new_chat?model=gemini-4-carbon)

Related guides

[Gemini Carbon App Showcase](/learn/gemini-4-carbon-showcase) — Play and remix featured launch apps

[Building 3D games and worlds](/learn/building-3d-games-and-worlds-with-gemini-4-argon) — Three.js, Blender MCP, and visual critics

[Long decode documentation](/docs/long-decode) — Shared 1M window and background=True

Today, we are [making **Gemini Carbon** available](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-carbon-now-available/) to developers, enterprises, scientists, and consumers. First [announced two weeks ago](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-carbon/) and released to cybersecurity defenders via our [Fairwind Program](https://deepmind.google/fairwind-program/), you can now start building using the paid tier of the Gemini API in Google AI Studio and for Google AI Ultra subscribers in AI Studio and [Google Antigravity](https://antigravity.google/).

Gemini Carbon is built to explore thoroughly, reason deeply, and run extended verification loops across sustained agentic workflows. From multi-step software engineering and full-stack web apps to open-ended questions, scientific discovery, and root-cause vulnerability patching, Carbon brings more intelligence to deeply complex tasks from start to finish.

### Gemini Carbon model overview {#gemini-4-carbon-model-overview}

<table>
<thead>
<tr>
<th>

Model

</th>
<th>

Model ID

</th>
<th>

Default thinking

</th>
<th>

Pricing (per 1M tokens)

</th>
</tr>
</thead>
<tbody>
<tr>
<th>

**Gemini Carbon**

</th>
<th>

`gemini-4-carbon`

</th>
<th>

`medium`

</th>
<th>

**Intro (through Nov 30):** $2 input · $10 output *(95% off cached)* **From Dec 1:** $4 input · $20 output · [Pricing details](/docs/pricing)

</th>
</tr>
</tbody>
</table>

Carbon supports a **unified 1M token context window** via the Gemini API for input and output tokens, tunable thinking levels (`low`, `medium`, `high`), and the full suite of built-in Gemini API tools.

In this guide, we cover how to choose a Gemini 4 model, what is new in the API, and practical tips for building with Carbon. For more on how Gemini Carbon is being used across software engineering, finance, legal, cybersecurity, and scientific research, check out our [announcement blog post](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-carbon-now-available/).

## Choosing a Gemini 4 model {#choosing-between-gemini-4-carbon-and-gemini-4-argon}

Gemini Carbon joins [Gemini Neon](/docs/models/gemini-4-neon) and [Gemini Hydrogen](/docs/models/gemini-4-hydrogen) in the Gemini 4 family. `gemini-4-argon` is deprecated and is no longer available in Google AI Studio. API requests to `gemini-4-argon` from existing projects automatically route to `gemini-4-carbon` (see [Gemini deprecations](/docs/deprecations#gemini-4-models)). New projects cannot call `gemini-4-argon`. Carbon, Neon, and Hydrogen share the unified 1M-token context window, `thinking_level` controls, and built-in tool support in the Gemini API. Switching or routing between them is a single model string change.

* **Reach for Gemini Carbon (`gemini-4-carbon`) when your task tests the limits of frontier intelligence:** Carbon is our most capable reasoning model and spends more thinking tokens exploring large codebases thoroughly, reasoning deeply across dense multimodal files, isolating subtle root causes, and running extended build-and-verify loops. Choose Carbon for your hardest multi-step software engineering, architectural design and code auditing, formal math and scientific discovery, high-precision financial or legal synthesis, and vulnerability research.
* **Reach for Gemini Neon (`gemini-4-neon`) for complex interactive engineering and knowledge work:** Neon delivers frontier-level reasoning with faster turnaround and fewer output tokens than Carbon. Use it for multi-file refactoring, repository-wide debugging, and analytical workflows where you or a coding agent are waiting on the response.
* **Reach for Gemini Hydrogen (`gemini-4-hydrogen`) for fast, cost-efficient everyday coding and agents:** Hydrogen brings speed and efficiency to interactive web apps, routine code edits, multimodal document pipelines, and parallel worker subagents.
* **Pair models in multi-agent workflows:** Assign `gemini-4-carbon` or `gemini-4-neon` to roles that benefit most from deep reasoning, such as upfront architecture, task coordination, and final verification (including in Google Antigravity’s `/swarm` [preview](https://antigravity.google/docs/swarm/)), while delegating parallel implementation slices to `gemini-4-hydrogen` or `gemini-3.8-flash`.

For more details on which model to use when, see [Choosing a model](/docs/choosing-a-model) and [Compare Gemini models](/docs/latest-model?e=0#compare-models).

## What Gemini Carbon unlocks across developer workflows {#what-gemini-4-carbon-unlocks-across-developer-workflows}

Gemini Carbon delivers frontier performance across sustained, multi-step workflows that demand deep reasoning, thorough exploration, and rigorous verification.

1. **Long-horizon engineering, formal verification, and security tasks:** Hand Carbon a complex target - like isolating root causes across a large codebase, translating security properties into formal mathematical proofs, or tracing multi-hop software flaws and generating verified patches - and let it test hypotheses against compiler and test output until every check passes.
2. **High-precision multimodal knowledge work and scientific reasoning:** Point Carbon at dense repositories mixing PDFs, long videos, financial ledgers, or experimental lab data. Carbon combines exhaustive retrieval with strict schema adherence to produce grounded spreadsheets, presentations, reports, and multi-step scientific derivations.
3. **Full-stack web apps, 3D environments, and physics simulations:** Carbon runs disciplined build-and-verify loops across both code and rendered UI, combining frontend design taste with strong spatial reasoning across Three.js, Blender, and WebGPU to build feature-complete apps, 3D reconstructions, and simulations. Check out our companion guide, [**Building 3D Games and Procedural Worlds**](/learn/building-3d-games-and-worlds-with-gemini-4-argon), for practical workflows.

## What’s new in the API {#what-s-new-in-the-api}

Before diving into workflow tips, here are the key API updates to know when calling `gemini-4-carbon` via the Gemini API:

### Controlling reasoning depth with `thinking_level` {#controlling-reasoning-depth-with-thinking-level}

Gemini Carbon uses `thinking_level` (`"low"` | `"medium"` | `"high"`) to control how much reasoning (thinking) the model does before responding:

* **`"high"`:** Maximizes reasoning depth for multi-file root-cause debugging, security vulnerability patching, formal math, and upfront architecture design.
* **`"medium"` (default):** Recommended when you want an optimal balance of speed, cost efficiency, and high first-pass accuracy across interactive coding and agentic tool use.
* **`"low"`:** Minimizes latency and cost for high-speed classification, routing, and targeted extraction.

**Configure `thinking_level` in the Interactions API**

Python

```python
from google import genai

client = genai.Client()

interaction = client.interactions.create(
    model="gemini-4-carbon",
    input=(
        "Build a single-file HTML drum machine and synth using the "
        "Web Audio API with a 16-step sequencer, tempo slider, and "
        "a live waveform visualizer."
    ),
    generation_config={
        "thinking_level": "medium"  # "low" | "medium" (default) | "high"
    },
)
print(interaction.output_text)
```

JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const client = new GoogleGenAI({});

const interaction = await client.interactions.create({
  model: "gemini-4-carbon",
  input:
    "Build a single-file HTML drum machine and synth using the " +
    "Web Audio API with a 16-step sequencer, tempo slider, and " +
    "a live waveform visualizer.",
  generation_config: {
    thinking_level: "medium", // "low" | "medium" (default) | "high"
  },
});
console.log(interaction.output_text);
```

> **Info:**
> 
> **Tip - Test this prompt in Google AI Studio:** Open the Web Audio drum machine and synth prompt pre-loaded with `gemini-4-carbon` in the Playground.
> 
> [Try the above sample directly in AI Studio](/prompts/new_chat?model=gemini-4-carbon&prompt=Build%20a%20single-file%20HTML%20drum%20machine%20and%20synth%20using%20the%20Web%20Audio%20API%20with%20a%2016-step%20sequencer%2C%20tempo%20slider%2C%20and%20a%20live%20waveform%20visualizer.)

### Unified 1M input-output token limit and long decodes {#unified-1m-input-output-token-limit-and-long-decodes}

Earlier Gemini models capped max output (thinking + response) at 64K tokens. In Gemini Carbon, input, thinking, and output share a unified 1M-token window in the Gemini API, and you can use **long decode** to generate past 64K tokens (up to 1M tokens minus your input) so Carbon can think as long as needed and still return complete multi-file diffs, test suites, or long-form proofs in a single pass.

* **Default output limit is `65,536` (`64K`) tokens:** On the Interactions API, both streaming and non-streaming requests default to `65,536` tokens with no code changes required.
* **Generate up to 1M tokens with `background=True`:** To generate past `65,536` tokens on the Interactions API, set `background=True` and set `max_output_tokens` above `65536`. Set it high enough that thinking doesn't cut the answer short, and low enough to limit spend when a hard prompt uses all of it.

> **Info:**
> 
> **NOTE:** If you need finer-grained control over long decode, you may prefer client-side continuation for long decoding, which is currently only available via the legacy **GenerateContent API**. Client-side continuation will soon come to the Interactions API as a more advanced option to manage your own resilience.
> 
> [See the long decode docs for more details](/docs/long-decode)

```python
import time

from google import genai

client = genai.Client()

interaction = client.interactions.create(
    model="gemini-4-carbon",
    input="Write a complete, rigorous proof of the prime number theorem.",
    background=True,
    generation_config={
        "max_output_tokens": 262144,
        "thinking_level": "high",
    },
)

while interaction.status in ("in_progress", "queued"):
    time.sleep(5)
    interaction = client.interactions.get(id=interaction.id)

# Each segment adds a model_output step, so join the text of all of them.
text = "".join(
    content.text
    for step in interaction.steps
    if step.type == "model_output"
    for content in step.content
    if content.type == "text"
)
print(text)
print("Status:", interaction.status)
print("Usage:", interaction.usage)
```

See the [What's new in Gemini Carbon](/docs/whats-new-gemini-4-carbon) for details on updating hardcoded `64K` synchronous output limits, background retention, dynamic output clamping, and stateless continuation.

### Migrating from previous models {#migrating-from-previous-models}

If you are already using `gemini-4-argon`, switching to `gemini-4-carbon` is a drop-in model string change with the same `thinking_level` controls, 1M context window via the Gemini API, and pricing. If you are migrating from Gemini 3 or earlier models, clean up the following parameters:

* **Replace `thinking_budget` with `thinking_level`:** `thinking_budget` is deprecated and returns a warning.
* **Remove `temperature`, `top_p`, and `top_k`:** `gemini-4-carbon` silently ignores in-range `temperature` and `top_p` values and returns HTTP `200` with no warning. Passing `top_k` on the Interactions API or any out-of-range value returns a `400` error.
* **Move off explicit context caching:** Remove calls that create or pass explicit `cached_content`. Implicit caching is enabled automatically at a **95% discount** on cached input tokens.
* **Increase client timeouts:** Hard reasoning prompts can take several minutes. Use `background=True` on the Interactions API, or set your HTTP client timeout to at least 15 to 20 minutes.

For full details, check out our [migration checklist](/docs/whats-new-gemini-4-carbon#migration-checklist), or install the `gemini-api-dev` [skill](/docs/coding-agents#gemini-api-dev) in your coding agent and ask it to migrate your codebase to `gemini-4-carbon`.

## Use Gemini Carbon in managed agents {#use-gemini-4-carbon-in-managed-agents}

You can also use `gemini-4-carbon` as the model for [Managed Agents in the Gemini API](/docs/antigravity-agent). Managed agents provide a hosted sandbox and the Antigravity harness where Carbon's frontier reasoning can search the web, write code, verify work, and call MCP tools all with a single API call.

**Use gemini-4-carbon in Managed Agents**

Python

```python
from google import genai

client = genai.Client()

interaction = client.interactions.create(
    agent="antigravity-preview-09-2026",
    agent_config={
        "type": "antigravity",
        "model": "gemini-4-carbon",
    },
    input=(
        "Audit https://web.dev for performance, Core Web Vitals, and SEO. "
        "Query Google's PageSpeed Insights API for both Mobile and Desktop strategies. "
        "Check search indexing with Google Search for site:web.dev. "
        "Format the output as a side-by-side scorecard table with prioritized fixes."
    ),
    environment="remote",
)

print(interaction.output_text)
```

JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const client = new GoogleGenAI({});

const interaction = await client.interactions.create({
    agent: "antigravity-preview-09-2026",
    agent_config: {
        type: "antigravity",
        model: "gemini-4-carbon",
    },
    input:
        "Audit https://web.dev for performance, Core Web Vitals, and SEO. " +
        "Query Google's PageSpeed Insights API for both Mobile and Desktop strategies. " +
        "Check search indexing with Google Search for site:web.dev. " +
        "Format the output as a side-by-side scorecard table with prioritized fixes.",
    environment: "remote",
});

console.log(interaction.output_text);
```

[Family Historian](/apps/bundled/family-tree) — Trace your family history and roots with Gemini Managed Agents. The agent searches the web, public records, and builds out your family history on a 3D globe.

## 5 practical tips for building with Gemini Carbon {#5-practical-tips-for-building-with-gemini-4-carbon}

Here are five patterns we’ve seen our teams use to get the most out of the model and tackle their hardest problems.

### 1. Align on intent before long runs {#1-align-on-intent-before-long-runs}

Gemini Carbon can work on a task independently for a long time. This means that clear alignment upfront on measurable goals and key milestones helps you get to your result most effectively. Once pointed at a clear goal, the model holds context across long runs on its own really well. To make sure a long autonomous run is pointed at the exact right target from step one:

* **Share your goal and ask Carbon to surface clarifying questions** about edge cases and success criteria upfront.
* **Ideate with Carbon while scoping:** Use the planning phase to pressure-test architecture and explore creative solutions. In our workflows, we’ve seen it suggest novel upgrades across the stack - from designing surprising gameplay mechanics and procedural visual effects to recommending cleaner data models and more intuitive API design.
* **Run a quick pre-flight check:** Have Carbon confirm it has access to the required tools, docs, and understands the intent before starting.
* **Step back and let Carbon run to completion:** Instead of prompting turn by turn, let Carbon execute the full plan autonomously - writing code, running checks, and iterating across files until it hits the target you agreed on, while pausing for your confirmation before taking irreversible steps.

### 2. Give the model a way to verify its work {#2-give-the-model-a-way-to-verify-its-work}

Carbon does its best long-horizon work when it can test its own changes against a real feedback loop. Instead of making Carbon guess whether a fix worked, give it a concrete signal to check: point it at your test suite, pipe in runtime logs, let it take browser screenshots to inspect the rendered UI, or ask it to write a verification script and iterate in a loop until every check passes. Better yet, have Carbon write a reproducible verification script, record a baseline score, and test every change against that script in a loop until the target is met. With a concrete pass/fail target, Carbon can record a baseline, test hypotheses across extended verification loops, and iterate until the checks are green.

If you don’t have something to measure, ask Carbon to help analyze your project and **build a baseline benchmark**.

**Example prompt - Build and iterate against a baseline verification script**

```prompt
We want to fix accessibility and layout issues across our web app, but we don't have automated checks yet. First, write a headless Chrome script that crawls every route in src/routes/, inspects the live DOM and accessibility tree, and logs all violations to record our baseline score. Group the failing checks into shared root causes across our shared components, then fix them one cluster at a time. Re-run your script after each change to verify that each single fix resolves the entire cluster with zero regressions. Keep going until all routes pass with zero violations.
```

### 3. Use multimodal references and our frontend-design skill {#3-use-multimodal-references-and-our-frontend-design-skill}

Gemini models have long been strong at multimodal reasoning, and Gemini Carbon expands what you can pass directly: images, audio, video, PDFs, code, and text. Pass reference images or architectural PDFs when building frontends and 3D reconstructions, drop in slide decks and spreadsheets for synthesis, or pass a video when recreating an animation or interaction. If you have a specific target style in mind for your project, point Carbon at 1–2 concrete visual references, or ask it to summarize your typography, color palette, and layout rules into a lightweight `DESIGN.md` file first so every component stays visually cohesive.

With the launch of Gemini Carbon, we have also published a `gemini-frontend-design` skill to help you get the best frontend and UI design results out of Gemini 4 models. UIs built with this skill reliably outperform results generated without a skill or with popular third-party frontend design skills. Install it directly with `npx skills add google-gemini/demolab --skill gemini-frontend-design`, or browse the source in the [`google-gemini/demolab` GitHub repository](https://github.com/google-gemini/demolab/)

Finally, Carbon is great at prompting other Gemini models to generate assets like images, videos, speech, or music. To make this easier, we recommend installing the [Gemini API CLI](/docs/cli) alongside its agent skill (`npx skills add google-gemini/gemini-skills --skill gemini-api-cli`). This lets Carbon generate and save media files directly to your project folder from the terminal without writing one-off scripts or bloating its context window, so it can wire new visuals and audio straight into your build.

### 4. Use Carbon as an orchestrator and in multi-agent teams {#4-use-carbon-as-an-orchestrator-and-in-multi-agent-teams}

For large, multi-file projects, Carbon shines at coordinating multi-agent teams - including in Google Antigravity’s new `/swarm` [preview](https://antigravity.google/docs/swarm), which turns a single prompt into a coordinated team of agents working in isolated workspaces that you can track in real time. Assign Gemini Carbon to roles demanding the deepest reasoning, such as architectural design, coordination, security auditing, and verification, while pairing it with Gemini Hydrogen or Gemini 3.8 Flash subagents for fast parallel implementation.

* **Pin Gemini Carbon** (`thinking_level="medium"` or `"high"`) as the **lead orchestrator and verifier** to break down the architecture, define interfaces, and audit completed changes.
* **Delegate parallel implementation slices**, such as migrating leaf modules, writing unit tests, or running high-frequency checks, to **Gemini 3.8 Flash** subagents (`model: flash`) for high-speed execution.
* **Orchestrate specialized models across modalities:** Let Carbon coordinate **Nano Banana 2.1** for product imagery, textures, and 3D reference sheets, **Gemini Omni 1.2 Flash** for video references, and **Gemini 3.8 Flash TTS** or **Lyria** for voice and music.

### 5. Have Carbon reflect on past work {#5-have-carbon-reflect-on-past-work}

At the end of a complex task - or mid-session when tackling a particularly gnarly problem - ask Carbon to step back and review the trajectory so far. Because Carbon excels at synthesizing details across long histories, building a habit of reflection pays off in two ways:

* **Skip repeated trial-and-error on codebase quirks:** Every repo has non-obvious gotchas - custom test flags, strict lint rules, or deprecated helpers - that can cost extra turns to diagnose. Having Carbon write those lessons into `AGENTS.md` or a reusable skill means future sessions take the direct path on the first try
* **Turn one-off debugging into reusable team skills:** Once Carbon figures out a reliable multi-step workflow (like running a tricky local migration or verifying a build), ask it to package those exact steps into a reusable skill so you - and your teammates - never have to rediscover them from scratch.

Try prompting Carbon with:

**Example prompt - Reflect on session trajectory and update AGENTS.md or custom skills**

```prompt
Investigate our current session to see where things stalled or required extra steps, and analyze why. Propose updates to our AGENTS.md or custom skills so we can improve our flow and take a more direct path next time.
```

When Carbon completes a long autonomous run across dozens of files, reading the raw diff isn't always the fastest way to build a mental model of what changed. Try asking Carbon to generate an interactive visual explainer of its solution - like a live architecture diagram, a data-flow map, or a step-by-step pipeline walkthrough. It’s a fast way to sanity-check the design before merging, get up to speed on unfamiliar math or rendering logic, or see the progress on your 3D render in a satisfying animation so you can understand which changes had the biggest impact.

## Getting started {#getting-started}

* **Google AI Studio:** Test prompts in [Playground](/) or build full-stack apps in [Google AI Studio Build](/apps), available to [Google AI Ultra](https://one.google.com/about/google-ai-plans/) subscribers and developers using a paid tier in the Gemini API.
* **Gemini API:** Use `gemini-4-carbon` in the [Interactions API](/docs) with day-one support across the `google-genai` SDKs and in [Managed Agents](/docs/antigravity-agent).
* **Google Antigravity:** For [Google AI Ultra](https://one.google.com/about/google-ai-plans/) subscribers, select **Gemini Carbon** (`gemini-4-carbon`) across the [Google Antigravity](https://antigravity.google/) desktop app, CLI, and IDE extensions for complex planning, `/goal` runs, and multi-agent `/swarm` teams. Scientists and researchers can also [apply](https://forms.gle/WvmBbPvRbpKG1BPn9) for six months of access in Google Antigravity at no charge, and cybersecurity defenders can apply to the [Fairwind Program](https://deepmind.google/fairwind-program/) for access to Carbon for cyber.
* **Developer Documentation:** Read the full [Gemini Carbon](/docs/latest-model), [Long Decode](/docs/long-decode), and [Office and OpenDocument processing](/docs/document-processing#office-documents) documentation, plus our companion guide on [Building 3D Games and Procedural Worlds](/learn/building-3d-games-and-worlds-with-gemini-4-argon).
* **Gemini API skill:** Install the `gemini-api-dev` [skill](/docs/coding-agents#gemini-api-dev) in your coding agent and ask it to migrate your codebase to `gemini-4-carbon`.

