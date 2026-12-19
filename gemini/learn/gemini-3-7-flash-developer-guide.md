> ## AI Agent Context
> - Full documentation index: https://aistudio.google.com/llms.txt
> - Gemini Docs MCP server (consistent live info): https://gemini-api-docs-mcp.dev
> - Coding agent skills & setup guide: https://aistudio.google.com/docs/coding-agents.md
> - Step-by-step agent setup instructions: https://aistudio.google.com/docs/agent-setup-prompt.md

# Gemini 3.7 Flash: Developer Guide

### Models {#models}

* `gemini-3.7-flash`


Resources

[Documentation](/docs/latest-model) — API reference and getting started

[Model Card](https://deepmind.google/models/model-cards/gemini-3-7-flash) — Technical details and capabilities

Try 3.7 Flash today! — [Open in Build](https://ai.studio/build)

Today, we’re introducing [Gemini 3.7 Flash](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-3-7-flash/), our most intelligent workhorse model yet for coding and agents across Google Antigravity, the Gemini API via Google AI Studio, and Gemini Enterprise Agent Platform.

Built as an intelligent everyday driver for developers, Gemini 3.7 Flash delivers a step forward in software engineering, feeling distinctly better to build with. This release brings better intelligence for complex tasks, instruction following, and tool calling into your daily workflows.

Gemini 3.7 Flash is available at an introductory price of **$0.75/1M** input tokens and **$3.75/1M** output tokens. Introductory pricing ends on December 31, 2026; at which point $1.50/1M input tokens and $7.50/1M output tokens will apply.

We are excited for you to throw your coding tasks at it and let 3.7 Flash prove itself.

Key highlights for developers include:

* **Better intelligence for coding and multi-step agentic tasks:** Strong gains in issue resolution, debugging, alongside significantly higher accuracy on real-world software engineering benchmarks and multi-step execution that reduce failed agent loops and manual debugging overhead.
* **Web development and UI design:** Generates higher-fidelity desktop and web application code directly from design mocks, with strong gains in design adherence and in auditing existing codebases against mocks to verify 1:1 design parity.
* **New default model:** Rolling out as the default model across *Google Antigravity* (new users), *Google AI Studio Build*, and *Managed Agents in the Gemini API*.

![Gemini 3.7 Flash benchmark results across coding and agentic evaluations](https://www.gstatic.com/cloud-cms/dcfe77870891ba2b71e059cd0f5bc996.png)

## Everyday developer workflows {#everyday-developer-workflows}

Gemini 3.7 Flash brings noticeable improvements and discipline across daily engineering workflows.

## Coding and terminal execution {#coding-and-terminal-execution}

When operating inside agentic environments like Google Antigravity or other coding harnesses:

* **Thorough investigation before editing**: Explores repositories, inspects configs, and runs tests prior to modifying code, avoiding wasted turns and superficial fixes. This means the model feels great to build with. It reliably handles complex tasks in a single prompt by calling the right tools to complete a task successfully.
* **Autonomous error recovery:** More accurately parses compiler errors, test failures, and terminal output to resolve issues in fewer attempts, thoroughly investigating root causes rather than making over-eager edits.

3.7 Flash achieves higher first-pass code accuracy and has improved performance in generating production-ready code as seen in DeepSWE v1.1 (**65.3%** vs 49.0% for 3.6 Flash) and FrontierCode 1.1 Main (**43.6%** vs 34.4% for 3.6 Flash). These reliability improvements translate directly to better handling of complex multi-turn tasks, fewer broken builds, and less time spent supervising agentic coding sessions.

[https://www.gstatic.com/cloud-cms/7156a0d80b1da0c86ead0b12474c3cb1.mp4](https://www.gstatic.com/cloud-cms/7156a0d80b1da0c86ead0b12474c3cb1.mp4)

## Web development and UI design {#web-development-and-ui-design}

On LMArena's WebDev Arena, Gemini 3.7 Flash achieves an Elo score of 1588 (vs. 1538 for 3.6 Flash). Beyond standard frontend generation, developers are seeing strong gains in design adherence and parity when connecting 3.7 Flash to design tools like Google Stitch.
The model excels at bidirectional design workflows: taking UI mocks directly from design tools to generate desktop and web application code, as well as auditing existing codebases against design mocks to verify 1:1 design parity.

[https://www.gstatic.com/cloud-cms/503037a60d5d0782087e2bfe71b60593.mp4](https://www.gstatic.com/cloud-cms/503037a60d5d0782087e2bfe71b60593.mp4)

## Understanding thinking levels {#understanding-thinking-levels}

Gemini 3.7 Flash gives developers flexible control over latency and intelligence by adjusting the model's thinking level `(thinking_level= “low”|”medium”|”high”)”`

* **Low thinking effort**: Reduces time-to-answer for latency-critical tasks like incident response pipelines, real-time chat, writing drafts, and fast data analysis.
* **Medium (default):** Recommended for most tasks and agentic use cases, with higher first-pass accuracy.
* **High thinking effort**: Maximizes the model's ability to think and use tools. Best for complex reasoning, hard math, and the difficult coding or agent tasks. Allows extended thoughts and function calls, with higher token consumption and cost.

Python

```python
from google import genai

client = genai.Client()

interaction = client.interactions.create(
    model="gemini-3.7-flash",
    input="Triage the /logs folder and categorize each incident as P0|P1|P2 ",
    generation_config={
        "thinking_level": "low"
    }
)
print(interaction.output_text)
```

JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const client = new GoogleGenAI({});

const interaction = await client.interactions.create({
    model: "gemini-3.7-flash",
    input: "Triage the /logs folder and categorize each incident as P0|P1|P2",
    generation_config: {
        thinking_level: "low"
    }
});
console.log(interaction.output_text);
```

Depending on your workflow, you can adjust the thinking level accordingly.

## Powering agentic platforms {#powering-agentic-platforms}

Gemini 3.7 Flash is designed to serve as the daily driver across Google's developer products:

* [**Google Antigravity**](https://antigravity.google): 3.7 Flash is now the default model for new users across Antigravity surfaces, including Antigravity 2.0, CLI, and [SDK](https://github.com/google-antigravity/antigravity-sdk-python). You can use 3.7 Flash as your primary model for balanced reasoning, code editing, and terminal execution, or spawn it as a subagent configured with `model: flash` to run workers, investigate bugs, or fix code.
* **Managed Agents in the Gemini API**: Gemini Managed Agents are now using Gemini 3.7 Flash as the default model for the [Antigravity agent](/docs/antigravity-agent).
* **Interactions API**: When building custom agents, maintaining multi-turn context on the client side is often fragile. The [Interactions API](/docs/interactions-overview) manages conversation state and tool history server-side, enabling robust agentic loops with zero client-side effort.

Below is an example of a [subagent](https://antigravity.google/docs/subagents) in Antigravity for a design auditor agent:

`~/.gemini/config/agents/design_auditor.md`

```markdown
---
name: design-auditor
description: Audits UI code against design mocks to enforce 1:1 design parity.
model: flash
---

You are a specialized design auditing subagent for frontend React components.

### Workflow
1. Search /designs folder to fetch layout and visual specs for the target frame.
2. Inspect the local component implementation in `src/components/`.
3. Compare typography, padding, design tokens and layout flex properties.
4. Report any visual discrepancies and propose code edits to align pixel-perfect with the design.
```

## Getting started {#getting-started}

You can start building with Gemini 3.7 Flash today across Google's developer platforms:

* **Google AI Studio:** Get an API key and test prompts in [Google AI Studio](/).
* **Google Antigravity:** Set `gemini-3.7-flash` as your active model in [Google Antigravity](https://antigravity.google/), or set flash for custom subagents.
* **Developer Ecosystem**: Drop Gemini 3.7 Flash directly into your existing workflows with day-one support across many third-party developer frameworks and platforms, such as LangChain, OpenCode, Eigent.ai and LiteLLM, among many others.
* **Developer Documentation:** Read the latest guides and API specs on [Google AI Dev](/docs/latest-model).

