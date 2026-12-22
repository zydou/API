> ## AI Agent Context
> - Full documentation index: https://aistudio.google.com/llms.txt
> - Gemini Docs MCP server (consistent live info): https://gemini-api-docs-mcp.dev
> - Coding agent skills & setup guide: https://aistudio.google.com/docs/coding-agents.md
> - Step-by-step agent setup instructions: https://aistudio.google.com/docs/agent-setup-prompt.md

# Start building with Google AI Ultra in your coding agent

Google AI Ultra — Connect your personal Ultra plan to use Gemini 4 in eligible coding agents. — [Get Google AI Ultra](https://ai.dev/ultra)

### Before you start {#before-you-start}

* Personal Google AI Ultra plan
* One of the eligible coding tools or agents

Related guides

[Use your Google AI Ultra plan in eligible coding agents](/docs/google-ai-plan-in-other-apps) — Eligibility, setup, and troubleshooting

[Choose a Gemini model](/docs/choosing-a-model) — Compare Helium, Carbon, Neon, and thinking

[Launch announcement](https://blog.google/innovation-and-ai/technology/developers-tools/google-ai-ultra-eligible-coding-agents/) — News from Google overview

[Claim your Google AI plan credits in AI Studio](/learn/claim-google-ai-plan-credits-in-ai-studio) — Apply monthly Cloud credits to API keys

![Minimal editorial banner showing the Gemini spark alongside Google AI Ultra, the line Use Gemini 4 directly in eligible coding agents, and chips for OpenCode, Hermes Agent, OpenClaw, Amp, Pi, omp, and fx from Vercel.](https://www.gstatic.com/cloud-cms/4ecdd2c6067505bb6c0ee711c96bf6b0.png)

Starting today in a fixed 30-day pilot through January 9, 2027, personal Google AI Ultra subscribers receive a separate, pooled monthly allowance to try Gemini 4 models directly inside eligible third-party coding tools and agents, with zero impact on existing usage limits in the Gemini app, Google AI Studio, or Google Antigravity.

## Connect your Google AI Ultra plan in an eligible coding app {#connect-your-google-ai-ultra-plan-in-an-eligible-coding-app}

1. Inside an eligible coding agent's model provider settings, select **Google AI Ultra plan** (some CLI menus show **Sign in with Google (AI Ultra)** or **Continue with Google**).
2. In your system browser, choose the personal Google Account (`@gmail.com`) linked to your Google AI Ultra plan (individual subscriber or paying family plan manager), confirm the consent screen shows the eligible app's name and logo, and select **Connect**.
3. Return to the app and pick a Gemini model under **Google AI Ultra plan**.

Read setup documentation for the eligible coding agent you are using:

[Amp](https://ampcode.com/docs/model-selector#use-your-google-ai-ultra-plan) — Amp Frontier

[fx](https://fx.sh/docs/getting-started/authentication#google-ai-ultra) — Vercel

[Hermes Agent](https://hermes-agent.nousresearch.com/docs/guides/google-gemini) — Nous Research

[omp](https://omp.sh/docs/providers) — Stencil Labs

[OpenClaw](https://docs.openclaw.ai/providers/google#google-ai-ultra-plan) — OpenClaw Foundation

[OpenCode](https://opencode.ai/docs/providers/#google) — Anomaly

[Pi](https://docs.pi.dev/latest/subscriptions#google-ai-ultra-plan) — Earendil

> **Warning:**
> 
> **Use official eligible apps only:** Connecting through an eligible app's built-in Google AI Ultra plan option is officially supported and separate from Google Antigravity. [Read the setup reference guide.](/docs/google-ai-plan-in-other-apps)

## How your monthly allowance and permission scope work {#how-your-monthly-allowance-and-permission-scope-work}

[Looping diagram showing a blue ring for the core Google AI Ultra plan containing Google Antigravity, Gemini app, and Google AI Studio opening to add a smaller light-blue arc labeled Added monthly bonus · Shared pool alongside Amp, fx from Vercel, Hermes Agent, OpenClaw, OpenCode, omp, and Pi.](https://www.gstatic.com/cloud-cms/3d46c3f10e8fe487c8a5eca2c156a20a.mp4) — Eligible coding agents share a separate, pooled monthly allowance while keeping your core Google AI ecosystem limits untouched.

Usage draws from a separate, pooled monthly allowance at no extra charge from Google during this fixed 30-day pilot (through January 9, 2027) and has no impact on your existing usage limits in the Gemini app, Google AI Studio, or [Google Antigravity](https://antigravity.google/). All available Gemini models and all connected eligible apps share this single pool on a monthly cycle. Brief per-minute request burst limits recover automatically after a short pause, while reaching your monthly allowance pauses all available Gemini models across connected apps until it resets.

For heavy, everyday coding, [Google Antigravity](https://antigravity.google/) remains the primary home for your Google AI Ultra plan, with our highest weekly usage limits and deepest Gemini 4 integration. Because larger reasoning models consume the shared pool faster, start a fresh session when switching tasks and use Gemini Helium, Gemini Hydrogen, or Gemini 3.5 Flash-Lite for routine work to stretch your allowance. To keep using third-party apps after you reach your monthly allowance or after the pilot ends, connect a [Gemini API key](/apikey) at any time and claim the [monthly API credits included in your personal Google AI Ultra subscription](/learn/claim-google-ai-plan-credits-in-ai-studio). Subscribing during this period does not affect your Google AI Ultra plan access to Google apps after the pilot.

Connecting grants eligible apps inference-only permissions to run Gemini model requests on your Google AI Ultra plan and never shares your Gmail, Google Drive, Google Chat, Gemini app chats, Cloud Billing, or Gemini API keys. Sessions stay bound to your device, renew every 7 days, and can be disconnected anytime in app settings or your [Google Account](https://myaccount.google.com/connections).

## Pick the right model for your task {#pick-the-right-model-for-your-task}

Choose the Gemini model that fits your task, or compare thinking levels in the [model selection guide](/docs/choosing-a-model).

<table>
<thead>
<tr>
<th>

Model

</th>
<th>

When to pick it

</th>
<th>

Model ID

</th>
</tr>
</thead>
<tbody>
<tr>
<th>

[**Gemini Helium**](/docs/models/gemini-helium)

</th>
<th>

Best-in-class intelligence with speed and efficiency for everyday interactive coding, parallel subagents, and agentic workflows.

</th>
<th>

`gemini-helium`

</th>
</tr>
<tr>
<td>

[**Gemini Neon**](/docs/models/gemini-4-neon)

</td>
<td>

Deep reasoning with fast end-to-end completion across software engineering, knowledge work, and science.

</td>
<td>

`gemini-4-neon`

</td>
</tr>
<tr>
<td>

[**Gemini Carbon**](/docs/models/gemini-4-carbon)

</td>
<td>

Most capable reasoning model for the hardest long-horizon projects, deep debugging, and complex research.

</td>
<td>

`gemini-4-carbon`

</td>
</tr>
<tr>
<td>

[**Gemini Hydrogen**](/docs/models/gemini-4-hydrogen)

</td>
<td>

Speed and efficiency for everyday interactive coding and agentic workflows.

</td>
<td>

`gemini-4-hydrogen`

</td>
</tr>
<tr>
<td>

[**Gemini 3.5 Flash-Lite**](/docs/models/gemini-3.5-flash-lite)

</td>
<td>

Low-latency, high-throughput performance for fast searches, lightweight background tasks, and conserving your monthly allowance.

</td>
<td>

`gemini-3.5-flash-lite`, `gemini-flash-lite-latest`

</td>
</tr>
</tbody>
</table>

> **Info:**
> 
> **Stick to one model per session:** Within one model, cached prompt prefixes reuse files and history already read so follow-ups stay fast and draw from your monthly allowance at a lower rate. Switching models mid-thread clears that cache and re-reads everything.

## What people have built with Gemini and coding tools {#what-people-have-built-with-gemini-and-coding-tools}

Builders and developers are using Gemini 4 models inside their favorite coding tools for everything from developing UI frameworks, to visualizing agent telemetry, and to real life business automation.

### OpenCode: Building Rune with Gemini Carbon {#opencode-building-rune-with-gemini-4-carbon}

The OpenCode team built [Rune](https://github.com/anomalyco/rune), a native GPU-rendered Rust UI framework, primarily with Gemini Carbon and Gemini Neon. Every Rune app can run headless so an agent can render screens to PNG, inspect the element tree, and verify UI changes directly.

> "I gave Gemini Carbon a list of requirements, asked it to post progress updates in Slack, and went to bed. I woke up to around 20 updates where it had built a new Rust UI library from scratch and recorded working demos, including a rewrite of our OpenCode desktop app. Carbon is an incredibly brainy model, and has been helpful for our hardest tasks."
> 
> **Kit Langton**, Software Engineer, OpenCode

Explore the project on GitHub at [OpenCode Rune](https://github.com/anomalyco/rune).

### Live virtual office for Hermes Agents {#live-virtual-office-for-hermes-agents}

Hermes Agent user Shaker built Office 2.0, which turns real-time Hermes WebSocket telemetry into a pixel-art workspace animating multi-model sessions across Telegram, Desktop, WebUI, and CLI. Clicking any agent displays latest output, active tool call, message/tool/cost stats, model and profile labels, and a streaming prompt/tool log, alongside swappable room skins and a campus screensaver. Using Gemini Neon, Shaker rebuilt the renderer in one afternoon in over 6,100 lines of zero-dependency Canvas 2D.

[Demo of Office 2.0, a live pixel-art virtual workspace animating multi-model Hermes Agent sessions with a docked inspector and switchable room skins, rebuilt with Gemini Neon.](https://www.gstatic.com/cloud-cms/092f88fb94df141290b8fb55b4f57cf1.mp4) — Office 2.0 real-time pixel-art workspace for Hermes Agent sessions, rebuilt with Gemini Neon.

### Hermes Agent: Property operations and billing bot {#hermes-agent-property-operations-and-billing-bot}

Hermes Agent user VengefulPineappl built a multi-profile property operations and billing system using Gemini Neon and Gemini Hydrogen across two Hermes profiles. It runs daily operations for a 26-unit rental portfolio, for staff operating in 3 languages, covering automated billing, rent ledger audits, Google Workspace Drive invoice archiving, Sheets ledgers, and Calendar reminders, alongside weather-aware cleaning schedules, blackouts, and staff scheduling.

[Walkthrough of the Hermes Agent multi-profile property operations and billing workflow built by VengefulPineappl with Gemini Neon and Hydrogen across a 26-unit rental portfolio.](https://www.gstatic.com/cloud-cms/c71a9e3531fc271abebe531c8cce1660.mp4) — Hermes Agent multi-profile property operations and billing workflow built with Gemini Neon and Gemini Hydrogen by Hermes Agent user VengefulPineappl.

Ready to connect your coding tool? — Subscribe to a personal Google AI Ultra plan to try Gemini 4 in eligible coding agents during the 30-day pilot, or read the full setup guide for eligible plans, remote SSH steps, and troubleshooting. — [Get Google AI Ultra](https://ai.dev/ultra)

## Frequently asked questions {#faq}

**What's included with my Google AI Ultra plan?**

Personal Google AI Ultra subscribers receive a separate, pooled monthly allowance to try Gemini models (Gemini Helium, Gemini Neon, Gemini Carbon, Gemini Hydrogen, and Gemini 3.5 Flash-Lite) inside seven official eligible coding agents: Amp, fx from Vercel, Hermes Agent, omp, OpenClaw, OpenCode, and Pi. Google charges nothing extra beyond your plan (apps may charge separately for optional cloud hosting or paid features), and this usage has zero impact on your existing limits in the Gemini app, Google AI Studio, or Google Antigravity.

**How does the separate, pooled monthly allowance work, and can I see my remaining quota?**

All available Gemini models and connected eligible apps share one separate, pooled monthly allowance tracked on a monthly cycle. Cached prompt prefixes draw at a lower rate, and using faster models like Gemini Helium, Gemini Hydrogen, or Gemini 3.5 Flash-Lite for routine tasks helps stretch your allowance further. Brief per-minute burst limits recover automatically after a short pause. A usage meter is coming soon.

**What happens if I reach my monthly allowance?**

Because all five available Gemini models share one pooled monthly allowance across eligible apps, switching Gemini models does not reset the limit. You can wait for your monthly allowance to refresh, or connect a [Gemini API key](/apikey) in settings at any time to continue (Google AI Ultra subscribers can also claim the [monthly Gemini API credits included in their personal subscription](/learn/claim-google-ai-plan-credits-in-ai-studio)). Your full weekly usage limits in [Google Antigravity](https://antigravity.google/) remain unaffected.

**Is this officially supported? Will it affect my Google Account or Antigravity?**

Yes. Connecting your personal Google AI Ultra plan through an eligible app's built-in Google AI Ultra plan option is officially supported and completely separate from Google Antigravity. Check Google's consent screen in your browser to confirm it shows the eligible app's name and logo, never Antigravity's. Reusing an Antigravity login, OAuth token, or unofficial plugin or proxy violates Antigravity's Terms of Service and may result in loss of access.

**Why is this a fixed 30-day pilot, and what happens after January 9, 2027?**

There is no waitlist for personal Google AI Ultra subscribers. We are launching this as an initial 30-day pilot through January 9, 2027 so we can learn from real-world usage and continue evolving eligible apps, models, quotas, and features (including usage visibility) based on community feedback, with the goal of extending and expanding the program from there. Subscribing during this period does not affect your Google AI Ultra plan access to Google apps (including the Gemini app, Google AI Studio, and Google Antigravity) after the pilot, and you can connect a [Gemini API key](/apikey) to continue in third-party apps anytime.

**Can I use a Workspace, family member, or Google AI Pro account?**

No. This pilot requires a personal Google Account (`@gmail.com`) held directly by an individual Google AI Ultra subscriber or the paying family plan manager (18+ age verification and [supported region](/docs/available-regions) requirements apply). Shared Google Family group members, Google AI Pro or Plus subscribers, and Google Workspace, Education, or Google AI Ultra for Business accounts aren't eligible; accounts that are both a non-paying family group member and hold their own Ultra subscription may also be blocked during consent. In those cases, connect a [Gemini API key](/apikey) instead.

**Can I use my Google AI Ultra plan on a remote server or VM?**

Yes, if you run the connection flow on that remote machine. Sessions stay bound to the machine where you start setup and renew every 7 days, so copying saved credentials from another computer will not work. Follow the remote SSH port forwarding or callback URL steps in the [setup reference guide](/docs/google-ai-plan-in-other-apps).

**When should I use a Gemini API key instead of my Ultra plan?**

For heavy, everyday personal coding, use [Google Antigravity](https://antigravity.google/) for your highest weekly Ultra limits. Use a paid [Gemini API key](/apikey) with Google Cloud Billing for work or commercial code, sustained high-volume third-party usage, or features outside this integration such as Google Search grounding, server-side Deep Research, image generation, File Search, or speech synthesis. For enterprise IAM, VPC Service Controls, and Data Processing Agreements, use Vertex AI on Google Cloud.

