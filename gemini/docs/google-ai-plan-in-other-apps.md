> ## AI Agent Context
> - Full documentation index: https://aistudio.google.com/llms.txt
> - Gemini Docs MCP server (consistent live info): https://gemini-api-docs-mcp.dev
> - Coding agent skills & setup guide: https://aistudio.google.com/docs/coding-agents.md
> - Step-by-step agent setup instructions: https://aistudio.google.com/docs/agent-setup-prompt.md

# Use your Google AI Ultra plan in eligible coding agents

Use your personal Google AI Ultra plan to access Gemini 4 models inside eligible third-party coding tools and agents. During this fixed 30-day pilot (through January 9, 2027), Ultra subscribers receive an added monthly allowance with zero impact on existing usage limits in the Gemini app, Google AI Studio, or Google Antigravity.

{% card description="Subscribe to a personal Google AI Ultra plan to try Gemini 4 models in eligible coding agents during the 30-day pilot. Pilot quota limits apply." title="Get a Google AI Ultra plan" %}
  {% section class="card-actions" %}
  {% button href="https://ai.dev/ultra" icon="spark" variant="ais" %}Get Google AI Ultra{% /button %}

  {% /section %}

{% /card %}

{% callout title=Fixed 30-day pilot (through January 9, 2027) type="note" %}
  Eligible apps, model availability, quotas, eligible plans, and future pilot duration may change based on what we learn. Subscribing during this period does not affect your Google AI Ultra plan access to Google apps after the pilot.

{% /callout %}

For heavy, everyday coding, [Google Antigravity](https://antigravity.google/) remains the primary home for your Google AI Ultra plan, with our highest weekly usage limits and deepest Gemini 4 integration. During this pilot, you receive an added monthly allowance so you can try Gemini 4 models in eligible third-party coding agents without touching your core Google AI limits.

To get started, open an eligible coding agent's model provider settings, select **Google AI Ultra plan**, and connect the personal Google Account (`@gmail.com`) linked to your subscription. Connecting a personal Google Account that does not have an active Google AI Ultra plan prompts you to upgrade before continuing.

## Eligible coding agents  {% id="eligible-coding-agents" %}

You can connect your personal Google AI Ultra plan in these officially listed eligible apps:

{% card-grid columns="3" %}
  {% card description="Amp Frontier" href="https://ampcode.com" icon="amp_code" subtitle="ampcode.com" title="Amp" variant="stacked-icon" /%}

  {% card description="Vercel" href="https://fx.sh" icon="fx" subtitle="fx.sh" title="fx" variant="stacked-icon" /%}

  {% card description="Nous Research" href="https://hermesagent.com" icon="hermes_agent" subtitle="hermesagent.com" title="Hermes Agent" variant="stacked-icon" /%}

  {% card description="Stencil Labs" href="https://stencil.so" icon="omp" subtitle="stencil.so" title="omp" variant="stacked-icon" /%}

  {% card description="OpenClaw Foundation" href="https://openclaw.ai" icon="open_claw" subtitle="openclaw.ai" title="OpenClaw" variant="stacked-icon" /%}

  {% card description="Anomaly" href="https://opencode.ai" icon="opencode" subtitle="opencode.ai" title="OpenCode" variant="stacked-icon" /%}

  {% card description="Earendil" href="https://pi.dev" icon="pi" subtitle="pi.dev" title="Pi" variant="stacked-icon" /%}

{% /card-grid %}

{% callout type="caution" %}
  Only connect your Google AI Ultra plan to the officially listed eligible apps above. Using your subscription in unlisted apps, unofficial plugins, or proxies may result in permanent loss of access to this feature.

{% /callout %}

{% callout title="Using T3 Code" type="note" %}
  You don't need this pilot to use [T3 Code](https://t3.codes). T3 Code runs the official [Google Antigravity](https://antigravity.google/) runtime over the [Agent Client Protocol (ACP)](https://antigravity.google/docs/cli/acp/). Sign in through T3 Code's built-in Antigravity provider to use your Google Antigravity limits. For other allowed Antigravity integrations, see the [Antigravity FAQ](https://antigravity.google/docs/faq/).

{% /callout %}

## Eligible plans  {% id="eligible-plans" %}

Connecting an eligible third-party app requires a personal Google AI Ultra subscription on a personal Google Account (`@gmail.com`) held directly by the individual subscriber or the paying family plan manager. Shared Google Family group plans are not eligible during the pilot.

| Plan or account type | Eligible | How to get access |
| :--- | :--- | :--- |
| Google AI Ultra (individual or paying family plan manager) | {% badge type="supported" /%} | Connect your personal Google AI Ultra plan in an eligible app's model provider settings. |
| Google AI Ultra (shared family member) | {% badge type="not-supported" /%} | Only the paying family plan manager is eligible. Connect a separate personal Google Account (`@gmail.com`) that holds its own [Google AI Ultra](https://ai.dev/ultra) plan, or connect a [Gemini API key](https://aistudio.google.com/apikey). |
| Google AI Pro or Google AI Plus | {% badge type="not-supported" /%} | Upgrade to a personal [Google AI Ultra](https://ai.dev/ultra) plan while connecting or on Google One, or connect a [Gemini API key](https://aistudio.google.com/apikey). |
| No Google AI plan | {% badge type="not-supported" /%} | Subscribe to a personal [Google AI Ultra](https://ai.dev/ultra) plan, or connect a [Gemini API key](https://aistudio.google.com/apikey). |
| Google Workspace, Education, or Google AI Ultra for Business | {% badge type="not-supported" /%} | Connect a paid [Gemini API key](https://aistudio.google.com/apikey) with Google Cloud Billing for work or commercial code. For personal projects, connect a personal Google Account (`@gmail.com`) on [Google AI Ultra](https://ai.dev/ultra). |

{% callout type="note" %}
  If your Google Account is a non-paying member of a Google Family plan and also holds its own Google AI Ultra subscription, connecting may still be blocked during consent. Connect a [Gemini API key](https://aistudio.google.com/apikey) instead, or connect a personal Google Account that isn't receiving a shared family plan.

{% /callout %}

Connecting an eligible app during this fixed 30-day pilot (through January 9, 2027) comes at no additional charge from Google beyond your Google AI Ultra plan. Subscribing during this period does not affect your Google AI Ultra plan access to Google apps (such as the Gemini app, Google AI Studio, or Google Antigravity) after the pilot. Eligible apps may charge separately for their own optional cloud hosting, tools, or features.

## Connect an eligible app  {% id="connect-an-app" %}

1. Inside an eligible coding agent's model provider settings, select **Google AI Ultra plan** (some CLI menus show **Sign in with Google (AI Ultra)** or **Continue with Google**).
2. In your system browser, choose the personal Google Account (`@gmail.com`) linked to your Google AI Ultra plan.
3. Confirm the consent screen shows the eligible app's name and logo, then select **Connect** to grant inference-only access to Gemini models on your plan.
4. Return to the app and pick a Gemini 4 model under **Google AI Ultra plan**.

{% callout type="note" %}
  Using a remote SSH machine, cloud devbox, or container? Google binds each connection session to the machine where you start setup. Copying a saved credential file to another machine does not work. Run the connection command on the remote machine and forward the callback port over SSH (`ssh -L <port>:127.0.0.1:<port> user@remote-host`), or open the printed link locally and paste the final `http://127.0.0.1:...` callback URL into the remote terminal.

{% /callout %}

## Permissions and data handling  {% id="data-handling" %}

Connecting grants eligible apps inference-only permissions to run Gemini model requests on your Google AI Ultra plan. The connection does not grant access to your Gmail, Google Drive, Google Chat, Gemini app chats, Cloud Billing, or Gemini API keys.

| Shared with the app | Never shared with the app |
| :--- | :--- |
| **Basic account profile** (name, email address, and profile photo, when requested) so the app can display which Google Account is connected. | **Your Gemini chats and preferences** on [gemini.google.com](https://gemini.google.com), the Gemini mobile app, or any other official Gemini product from Google. |
| **Inference-only Gemini plan permission** to run Gemini model requests that you start in that app on your device. | **Your Google Workspace or Cloud data** (Gmail, Google Drive, Google Chat, Docs, Photos, or Google Cloud Billing) and **your Google password or Gemini API keys**. |

* **Data terms**: Requests made with your Google AI Ultra plan in eligible third-party apps follow the [Gemini API Additional Terms of Service for Unpaid Services](/docs/terms#unpaid-services). Prompts, code context, tool calls, and responses may be logged and used to improve and develop Google products and models.
* **Commercial data governance**: Do not send confidential or regulated enterprise code using a personal Google AI Ultra plan. Connect a paid [Gemini API key](https://aistudio.google.com/apikey) backed by Google Cloud Billing under the [Paid Services terms](/docs/terms#paid-services) instead.
* **App privacy**: Local coding tools read files and run commands on your computer under the app developer's own terms of service and privacy policy. Only connect apps you trust.

## How pilot quota limits work  {% id="plan-limits" %}

* **Google Antigravity stays your primary home for coding**: [Google Antigravity](https://antigravity.google/) remains the primary home for heavy, everyday coding on your Google AI Ultra plan, with our highest weekly usage limits and deepest Gemini 4 integration.
* **Added monthly allowance for eligible apps**: During this fixed 30-day pilot (through January 9, 2027), Ultra subscribers receive an added monthly allowance to try Gemini 4 models in eligible apps, with zero impact on existing usage limits in the Gemini app ([gemini.google.com](https://gemini.google.com)), Google AI Studio, or Google Antigravity.
* **One shared pool across eligible apps and models**: All available models and connected eligible apps draw from one shared monthly third-party quota allowance.
* **Check your usage**: Eligible apps can show your remaining monthly allowance along with a per-model breakdown of your usage (for example, through a `/usage` or `/status` command in terminal tools, or an in-app usage indicator). Refer to each eligible app's documentation for the exact command or UI location.
* **Continuing after you reach your quota or after the pilot**: To keep using third-party apps after you hit your monthly allowance or after the pilot ends, connect a [Gemini API key](https://aistudio.google.com/apikey) at any time. You can also claim the [monthly API credits included in your personal Google AI Ultra subscription](/docs/google-ai-plans#claim-api-credits). Your Google AI Ultra plan access to Google apps, including [Google Antigravity](https://antigravity.google/), the Gemini app, and Google AI Studio, remains unaffected during and after the pilot.

Connecting your Google AI Ultra plan unlocks Gemini models tailored to different stages of an agentic workflow:

| Available models | Model IDs | Best for |
| :--- | :--- | :--- |
| [Gemini 4 Neon](/docs/models/gemini-4-neon) | `gemini-4-neon` | Deep reasoning with fast end-to-end completion across software engineering, knowledge work, and science. |
| [Gemini 4 Carbon](/docs/models/gemini-4-carbon) | `gemini-4-carbon` | Most capable reasoning model for the hardest long-horizon projects, deep debugging, and complex research. |
| [Gemini 4 Hydrogen](/docs/models/gemini-4-hydrogen) | `gemini-4-hydrogen` | Speed and efficiency for everyday interactive coding and agentic workflows. |
| [Gemini 3.5 Flash-Lite](/docs/models/gemini-3.5-flash-lite) | `gemini-flash-lite-latest`, `gemini-3.5-flash-lite` | Low-latency, high-throughput performance for fast searches and lightweight background tasks. |

All available models share your monthly third-party quota allowance, and larger reasoning models consume it faster. Start a fresh session when switching tasks, and use Gemini 4 Hydrogen or Gemini 3.5 Flash-Lite for routine work to stretch your quota.

{% callout title="Features that require a Gemini API key" type="note" %}
  Connecting your Google AI Ultra plan in eligible apps does not support Google Search grounding (`google_search`), server-side Deep Research, File Search, image generation, or text-to-speech (TTS). Requests using these features return a `400`, `403`, or zero-quota `429` error. To use them, connect a [Gemini API key](https://aistudio.google.com/apikey).

{% /callout %}

## Disconnect an app  {% id="disconnect-an-app" %}

* **Sign out on this device**: Select **Sign out on this device** in the app's settings under **Google AI Ultra plan** to remove credentials from that computer only.
* **Disconnect everywhere**: Select **Disconnect Google Account** in the app's settings, or open [Google Account > Third-party apps & services](https://myaccount.google.com/connections), select the app, and select **Delete all connections you have with [App Name]**. Disconnecting blocks future Gemini requests from that app right away. Use the app's own settings to delete local or app-held history.

## Troubleshooting  {% id="troubleshooting" %}

* **Account not eligible (blocked during setup or `403`)**: Confirm you connected the personal Google Account (`@gmail.com`) holding an active Google AI Ultra plan (individual subscriber or paying family plan manager, not a shared family member). Accounts that are both a non-paying family plan member and hold their own Google AI Ultra subscription may still be blocked. Otherwise, subscribe or upgrade at [Google AI plans](https://ai.dev/ultra) or connect a **Gemini API key** in the app.
* **Monthly quota allowance reached (`429`)**: All available models and connected eligible apps share one monthly third-party quota allowance, so switching models does not reset this limit. Connect a [Gemini API key](https://aistudio.google.com/apikey) at any time to continue, and claim the [monthly API credits included in your personal Google AI Ultra subscription](/docs/google-ai-plans#claim-api-credits). Your full weekly usage limits in [Google Antigravity](https://antigravity.google/) remain unaffected.
* **Brief rate-limit pause (`429`)**: Fast tool-calling loops can hit a 1-minute burst limit even when you have monthly quota allowance left. Wait 15 to 60 seconds while the app retries automatically.
* **Unsupported feature error (`400`, `403`, or zero-quota `429`)**: Connecting your Google AI Ultra plan in eligible apps does not support features such as Google Search grounding (`google_search`), server-side Deep Research, File Search, image generation, or text-to-speech (TTS). Disable unsupported features or connect a [Gemini API key](https://aistudio.google.com/apikey).
* **Asked to reconnect (`invalid_grant` or `invalid_dpop_proof`)**: Google requires reconnecting every 7 days to renew access. If you are prompted sooner, run the connection flow on the machine running the app rather than copying credential files across machines, and verify that your computer or VM syncs its clock automatically with NTP.
* **Model isn't supported (`400`)**: The app requested a model that isn't available with your Google AI Ultra plan in eligible apps. In the app's model picker, select one of the available models listed on this page. If the app doesn't offer them, update the app to its latest version.
* **"User location is not supported" (`400`)**: Check [Available regions](/docs/available-regions) and turn off VPNs or proxies that route traffic through unsupported regions.

## How this relates to Google Antigravity  {% id="google-antigravity" %}

Your Google AI Ultra plan supports two distinct coding surfaces that do not share credentials or quota:

* **Google Antigravity (primary home)**: Your core agentic coding environment on Google AI Ultra, with our highest weekly usage limits and deepest Gemini 4 integration inside Antigravity's own apps and official integrations (such as [Agent Client Protocol (ACP)](https://antigravity.google/docs/cli/acp/) in supported editors and apps like [T3 Code](https://t3.codes), or CLI headless mode).
* **Eligible third-party coding agents (30-day pilot through January 9, 2027)**: An added monthly allowance managed through Google AI Studio for trying Gemini 4 models inside the seven officially listed eligible apps during this fixed 30-day pilot. Connecting an eligible app uses its own authorization and tokens and has zero impact on your Google Antigravity limits or your Google AI Ultra plan access to Google apps after the pilot.

**Keep the two connections separate**: Connecting your Google AI Ultra plan through an eligible app's built-in **Google AI Ultra plan** option is officially supported and independent of Google Antigravity. Reusing a Google Antigravity login, OAuth token, or unofficial plugin or proxy outside the official Antigravity runtime violates the [Google Antigravity Additional Terms of Service](https://antigravity.google/terms), even inside an eligible app. Doing so may suspend your Antigravity access.

**How to verify you're using the official connection**: Check Google's consent screen in your browser when connecting. The official connection shows the eligible app's name and logo (for example, OpenCode or Hermes Agent), never Antigravity's. For allowed Antigravity integrations and suspension appeals, see the [Antigravity FAQ](https://antigravity.google/docs/faq/).

## Frequently asked questions  {% id="faq" %}

Common questions about connecting your personal Google AI Ultra plan in eligible coding agents.

### Can I use my Google AI Ultra plan in other coding tools or unofficial plugins?  {% class="hide-from-toc" id="faq-unlisted-apps" %}

No. Only connect your Google AI Ultra plan to the officially listed eligible apps on this page (Amp, fx from Vercel, Hermes Agent, omp, OpenClaw, OpenCode, and Pi). Using unlisted apps, unofficial plugins, or proxies violates our Terms of Service and may result in permanent loss of access to this feature. For any other coding tool, connect a [Gemini API key](https://aistudio.google.com/apikey).

Tools like [T3 Code](https://t3.codes) don't need this pilot. They run the official [Google Antigravity](https://antigravity.google/) runtime over the [Agent Client Protocol (ACP)](https://antigravity.google/docs/cli/acp/). Sign in through their built-in Antigravity integration to use your Google Antigravity limits.

Remove any unofficial plugins, proxies, or token bridges that reuse Antigravity OAuth tokens outside the official Antigravity runtime, and sign out of those unauthorized integrations.

### How long does this pilot last, and will you add more apps?  {% class="hide-from-toc" id="faq-more-apps" %}

This is a fixed 30-day pilot ending on January 9, 2027, starting with Amp, fx from Vercel, Hermes Agent, omp, OpenClaw, OpenCode, and Pi. Eligible apps, model availability, quotas, eligible plans, and future pilot duration may change based on what we learn.

Subscribing to Google AI Ultra during this period does not affect your Google AI Ultra plan access to Google apps (including the Gemini app, Google AI Studio, and Google Antigravity) after the pilot. To use Gemini models in other tools, or to continue in third-party apps after the pilot ends, connect a [Gemini API key](https://aistudio.google.com/apikey). You can also claim the [monthly API credits included in your personal Google AI Ultra subscription](/docs/google-ai-plans#claim-api-credits).

### Can I use Google AI Pro or another Google One plan?  {% class="hide-from-toc" id="faq-other-plans" %}

No. This pilot is available only to personal Google AI Ultra subscribers. Developers on any plan can use Gemini models in third-party tools with a [Gemini API key](https://aistudio.google.com/apikey).

### Why can't Google AI Ultra family group members connect?  {% class="hide-from-toc" id="faq-family-plans" %}

During this pilot, shared Google Family plans aren't eligible. Only an individual subscriber or the paying family plan manager with a personal Google Account (`@gmail.com`) can connect eligible apps.

If your Google Account is a non-paying member of a Google Family plan and also holds its own Google AI Ultra subscription, connecting may still be blocked during consent. In that case, connect a [Gemini API key](https://aistudio.google.com/apikey), or connect a personal Google Account that isn't receiving a shared family plan.

### Can I use a Google Workspace, Education, or Google AI Ultra for Business account?  {% class="hide-from-toc" id="faq-workspace" %}

No. This pilot supports personal Google Accounts (`@gmail.com`) with Google AI Ultra. For work or commercial code, connect a paid [Gemini API key](https://aistudio.google.com/apikey) backed by Google Cloud Billing under the [Paid Services terms](/docs/terms#paid-services). For personal projects, connect a personal Google Account (`@gmail.com`) on [Google AI Ultra](https://ai.dev/ultra).

### What age and region requirements apply?  {% class="hide-from-toc" id="faq-age-and-regions" %}

To connect an eligible app, your personal Google Account must meet [Google AI Studio access requirements](/docs/troubleshoot-ai-studio#other-access-checks):

* **Age verification (18+)**: You must be 18 or older with a verified age on your Google Account (including in the EU/EEA and UK). See [Verify age requirements](/docs/troubleshoot-ai-studio#age-requirements).
* **Supported region**: You must be in a country or territory where both Google AI Ultra and the Gemini API are supported. Check [Available regions](/docs/available-regions) and turn off VPNs or proxies routing through unsupported regions.

### Does third-party usage count against my Gemini app, Google AI Studio, or Google Antigravity limits?  {% class="hide-from-toc" id="faq-first-party-limits" %}

No. Usage in eligible third-party apps draws from an added monthly allowance shared across Amp, fx from Vercel, Hermes Agent, omp, OpenClaw, OpenCode, and Pi. Hitting a limit in an eligible app has zero impact on your existing usage limits in the Gemini app, Google AI Studio, or Google Antigravity.

### Where can I see my remaining quota?  {% class="hide-from-toc" id="faq-quota-meter" %}

Eligible apps can show your remaining monthly allowance and a per-model usage breakdown (for example, with `/usage`, `/status`, or an in-app usage indicator). Refer to your eligible app's documentation for exact commands and UI details, and update to the latest version if you don't see a usage readout yet. All available models and connected eligible apps share one monthly third-party quota allowance. If you use up your allowance, connect a [Gemini API key](https://aistudio.google.com/apikey) at any time to continue. You can also claim the [monthly API credits included in your personal Google AI Ultra subscription](/docs/google-ai-plans#claim-api-credits). Your full weekly usage limits in [Google Antigravity](https://antigravity.google/) remain unaffected.

### Is there a waitlist for this pilot?  {% class="hide-from-toc" id="faq-waitlist" %}

No. Eligible personal Google AI Ultra subscribers can connect Amp, fx from Vercel, Hermes Agent, omp, OpenClaw, OpenCode, or Pi right away.

### Does connecting an eligible app cost extra?  {% class="hide-from-toc" id="faq-pricing" %}

Google charges nothing extra beyond your Google AI Ultra plan during this fixed 30-day pilot (through January 9, 2027), and subscribing during this period does not affect your Google AI Ultra plan access to Google apps after the pilot. Eligible apps don't charge to connect your plan, though they may charge separately for their own optional cloud hosting or paid features.

## What's next  {% id="whats-next" %}

* [Google AI plans](/docs/google-ai-plans): Compare plan benefits and claim your monthly API credits in Google AI Studio.
* [Using Gemini API keys](/docs/api-key): Configure an API key for commercial or pay-as-you-go usage.

