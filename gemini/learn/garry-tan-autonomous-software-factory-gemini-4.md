> ## AI Agent Context
> - Full documentation index: https://aistudio.google.com/llms.txt
> - Gemini Docs MCP server (consistent live info): https://gemini-api-docs-mcp.dev
> - Coding agent skills & setup guide: https://aistudio.google.com/docs/coding-agents.md
> - Step-by-step agent setup instructions: https://aistudio.google.com/docs/agent-setup-prompt.md

# How Garry Tan runs an autonomous software factory with Gemini 4

Try Gemini Neon — Test Gemini Neon in Playground or build with the Gemini API. — [Open Playground](/prompts/new_chat?model=gemini-4-neon)

### Built with {#built-with .hide-from-toc}

* [Gemini Neon](/docs/models/gemini-4-neon) (xhigh)
* [Gemini Carbon](/docs/models/gemini-4-carbon) (high)
* [Gemini API](/docs)
* [Google AI Studio](/prompts/new_chat)

Related guides

[What's new in Gemini Neon](/docs/whats-new-gemini-4-neon) — Thinking levels, capabilities, and getting started

[Gemini Carbon developer guide](/learn/gemini-4-carbon-developer-guide) — Deep reasoning, Long Decode, and audits

[YC x Google DeepMind Startups Day](/learn/yc-gdm-startups-day-building-agi-era) — Building for the AGI era with founders

![Garry Tan, President and CEO of Y Combinator, speaking onstage at YC x Google DeepMind Startups Day.](https://www.gstatic.com/cloud-cms/091adf29b03b7980fca467b7bfcd9151.jpg)

## AI models that write, review, and audit each other's code {#overview .hide-from-toc}

Garry Tan, President and CEO of Y Combinator, also builds [gstack](https://github.com/garrytan/gstack) and [gbrain](https://github.com/garrytan/gbrain), an open-source engineering ecosystem. Inside it, **13 AI agents** called orchestrators coordinate coding work across six programming languages, shipping **800 to 1,000 merged pull requests a week** in sessions that read about 234,000 tokens of context per turn.

Work at that scale needs models that stay sharp across hundreds of turns, catch subtle bugs and grade work reliably. Gemini does both: Neon writes most of the code, and Neon and Carbon check it together.

## Impact {#impact}

In Gemini Neon's first 3 days — 252 merged pull requests

Median time from opening a pull request to merging it — 1.28 hours

Across 424 commits after the switch to Neon — 0 reverts

With human graders on long-term memory tests for both Gemini Neon and Carbon — 92%+ agreement

![Garry Tan posting on X: Gemini Neon is A+++, quoting Suhail: Impressed with Neon. Now my default.](https://www.gstatic.com/cloud-cms/fd783825da3ed24a7db496528dd2b4f4.png)

## Moving a 12-repo factory to Gemini Neon {#moving-a-12-repo-factory-to-gemini-4-neon}

Until December, Garry's engineering agents ran almost entirely on models from a single provider, with none on Gemini. On December 1, after trying Gemini 4 through the Gemini API, he switched every orchestrator and his own default coding model to Gemini Neon at its highest reasoning setting (`xhigh`), and brought in Gemini Carbon for audits and evaluation.

Within three days, Neon was handling **more than 90%** of engineering threads and **94.5%** of the threads that ship code, processing **nearly 15 billion tokens**. That work spanned **11 repositories**, from [garrytan/gstack](https://github.com/garrytan/gstack) and [garrytan/gbrain](https://github.com/garrytan/gbrain) to multiplayer web games and a personal assistant app.

## Pairing Gemini Neon and Carbon in a tiered architecture {#pairing-gemini-4-neon-and-carbon-in-a-tiered-architecture}

Rather than ask one model to do everything, Garry built routing into [garrytan/gstack](https://github.com/garrytan/gstack) that matches each task to a model based on its risk.

* **Building with Gemini Neon:** Neon handles most everyday engineering, including long, multi-file tasks. A model from a different family reviews every change, so no model grades its own work.
* **Auditing with Gemini Carbon:** Before high-risk changes to authentication, billing, storage migrations or large refactors, gstack runs a blind, read-only audit that pairs Carbon with models from two other families.

> **Info: Blind fleet audit findings**
> 
> The pairing paid off quickly. In one blind audit of the whole fleet, Neon and Carbon independently caught the same critical bug, a rate-limit watchdog stuck in an endless loop. Carbon also found two that the others missed: an imbalance in how the evaluation panel weighted votes, and a bug in the process that shuts down unused virtual machines.

> "**Gemini Neon is A+++.** It's a new era of model.   
>   
> We moved **all 13 of our engineering orchestrators** onto Neon, and **within 72 hours** it was running **over 90% of our active engineering work across 12 repos** and **shipping hundreds of PRs**. When models can both build at this speed and verify complex work with human-level precision, **autonomous software factories stop being a demo and become how modern teams ship.**"
> 
> — **Garry Tan**

## Grading agent memory with taste {#grading-agent-memory-with-taste}

One surprise was how well Neon and Carbon handle long-term memory and use great judgment.

On Garry's [public memory benchmarks](https://github.com/garrytan/gbrain-evals), Neon scored **240 out of 240** on keeping an agent's memory up to date, with no errors, and flagged conflicting sources **98.3%** of the time. On LongMemEval, a public long-term memory benchmark, Neon ranked first on one half of a blind, human-labeled test (**κ = 0.952**) and tied Carbon for first on the other (**κ = 0.828**). When replaying whole conversation histories, Carbon's grades agreed with human labelers **93.5%** of the time and Neon's **92.2%**.

That accuracy lets Garry's team replace manual labeling with panels of models from different families. In public tests, panels with Neon and Carbon agreed on **all 312 cases** where false information had been slipped into an agent's memory, and on **94 of 96** live-recall checks. Neon now serves as a primary judge on those panels.

## Sharing the blueprint {#sharing-the-blueprint}

Garry has open-sourced the routing in [garrytan/gstack](https://github.com/garrytan/gstack) and the evaluation suites in [garrytan/gbrain-evals](https://github.com/garrytan/gbrain-evals) and [garrytan/gstack-evals](https://github.com/garrytan/gstack-evals), so any engineering team can check his results or adopt the same setup.

Build with Gemini 4 in Google AI Studio — Go from prompt to production with Gemini Neon and Gemini Carbon in Playground or via the Gemini API. — [Open Google AI Studio](/prompts/new_chat?model=gemini-4-neon)

