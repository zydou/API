> ## AI Agent Context
> - Full documentation index: https://aistudio.google.com/llms.txt
> - Gemini Docs MCP server (consistent live info): https://gemini-api-docs-mcp.dev
> - Coding agent skills & setup guide: https://aistudio.google.com/docs/coding-agents.md
> - Step-by-step agent setup instructions: https://aistudio.google.com/docs/agent-setup-prompt.md

# Google AI plans

Use your Google AI subscription plan in Google AI Studio and claim monthly Gemini API credits without leaving the app.

Google AI Pro and Ultra plans give you higher daily usage limits, access to more models, and monthly Google Cloud credits for the Gemini API. To sign up or upgrade in Google AI Studio, click **Upgrade** in the left menu, or visit the [Google AI Plans page](https://one.google.com/about/google-ai-plans/).

## Plan benefits {#overview}

Paid Google AI Pro and Ultra subscriptions unlock frontier models and higher daily rate limits across the [Playground](https://aistudio.google.com/prompts/new_chat) and [Build](https://aistudio.google.com/apps) interfaces, including the Code Assistant in [Build mode](/docs/aistudio-build-mode). Daily allowances reset each day rather than using rolling windows.

Both plans also include monthly promotional Google Cloud credits from the [Google Developer Program](https://developers.google.com/program). You can claim these credits in AI Studio and apply them to any paid Gemini API key.

| Plan | AI Studio daily quota | Model access | Monthly API credits |
| :--- | :--- | :--- | :--- |
| **Free** | Modest quota | Basic access, including [Gemini Helium](/docs/models/gemini-helium) and [Gemini Hydrogen](/docs/models/gemini-4-hydrogen). | None |
| **AI Pro** | Higher quota | Access to [Gemini Neon](/docs/models/gemini-4-neon), [Gemini Nano Banana 3](/docs/models/gemini-nano-banana-3), [Lyria 4](/docs/models/lyria-4), and [Lyria 3.5](/docs/models/lyria-3.5) on paid plans. Free trials and promotional/partner-bundled offers include [Gemini Helium](/docs/models/gemini-helium), [Gemini Hydrogen](/docs/models/gemini-4-hydrogen), and standard AI Studio models ([details](/docs/google-ai-plans#trial-and-promotional-plans)). | $10/month |
| **AI Ultra** | Highest quota | Highest limits and frontier models, including [Gemini Carbon](/docs/models/gemini-4-carbon), [Gemini Neon](/docs/models/gemini-4-neon), and [Lyria 4](/docs/models/lyria-4). | $40/month (Ultra 5x) or $100/month (Ultra 20x) |

## Frontier model access on trial and promotional plans {#trial-and-promotional-plans}

Access to frontier models in Google AI Studio requires a paid Google AI Pro or Google AI Ultra subscription (or a [paid Gemini API key](/docs/billing#setup-billing) where supported). Users on free trials or promotional/partner-bundled Google AI Pro offers (and family members on those plans) continue to have access to [Gemini Helium](/docs/models/gemini-helium), [Gemini Hydrogen](/docs/models/gemini-4-hydrogen), and standard AI Studio models. To unlock frontier models immediately, plan managers can upgrade to a paid Google AI plan at [one.google.com/ai](https://one.google.com/ai?utm_source=ai_studio) (available plan options vary by offer; switching ends the remaining trial or promotional period and starts paid billing immediately), or any user can link a paid Gemini API key in AI Studio.

## Claim monthly API credits in AI Studio {#claim-api-credits}

Google AI Pro and Ultra subscribers can claim monthly Google Cloud credits through a guided flow inside AI Studio. Each monthly grant lasts 12 months and works with your paid Gemini API keys in Playground, Build mode, external applications, and other Google Cloud services.

Before you start, make sure you have:

* An active Google AI Pro or Google AI Ultra plan on the primary subscriber account.
* The same `@gmail.com` Google Account signed in to [Google AI Studio](https://aistudio.google.com/).
* A payment method for the initial [Prepay](/docs/billing#buy-credits) deposit (usually at least $5) if you are setting up a new Prepay Cloud Billing account.

![The Claim Google Cloud Credits dialog in Google AI Studio showing the Claim credits step](https://www.gstatic.com/cloud-cms/4290d23d482411fbc878465380262ca1.png)

To claim and start using your credits:

1. In [Google AI Studio](https://aistudio.google.com/), click **Claim monthly credits** (or the **Redeem** credits card if you already have a developer profile and billing account) in the left menu.
2. Choose an existing Google Cloud project and API key, or keep the auto-created **Default Gemini Project** and key.
3. Click **Set up billing** to link or create a Cloud Billing account. For Prepay accounts, purchase the required minimum in credits (usually $5, though higher initial minimums may apply) to activate your paid balance. See [Buy credits](/docs/billing#buy-credits) for details.
4. Review the Google Developer Program Terms of Service and click **Redeem and Continue** (or **Redeem** / **Redeem all**). Leave **Auto-apply future Google Developer Program credits to this billing account** checked so future monthly grants apply automatically.
5. Click **Select key** to link your paid API key in AI Studio. In Playground, the key icon in the prompt box confirms your paid key is active. In Build mode, link the key when prompted or set `GEMINI_API_KEY` in your app's **Secrets** tab.

> **Note:**
> 
> Prepay billing accounts require a paid balance greater than $0 before promotional Google Cloud credits can apply. Google draws from your eligible promotional credits before using your paid balance. If your Prepay paid balance reaches $0, promotional credits pause until you add funds. See [Billing plans](/docs/billing#billing-plans) for details.

You can also view the [step-by-step visual guide to claiming Google AI plan credits](https://aistudio.google.com/learn/claim-google-ai-plan-credits-in-ai-studio).

## Gemini API usage and spend controls {#gemini-api-usage}

Once you link a paid API key, you can switch between your subscription allowance and pay-as-you-go API usage at any time. Use your paid key when you reach your daily AI Studio subscription limit, build external applications, or need models and [agents](/docs/agents) that require API billing.

* **Check credit balances:** View your remaining promotional credits, expiration dates, and paid balance on the [AI Studio Billing](https://aistudio.google.com/billing) page, in the AI Studio account menu, or on your [Google Developer Program](https://me.developers.google.com/) profile.
* **Monitor usage:** Track request volume and costs per project or API key on the [AI Studio Usage](https://aistudio.google.com/usage) and [Projects](https://aistudio.google.com/projects) pages.
* **Set spend caps:** Add a [monthly project spend cap](/docs/billing#project-spend-caps) on the [AI Studio Spend](https://aistudio.google.com/spend) page to stop paid API requests after reaching a budget you choose.

If you want to build and deploy full-stack apps without setting up Cloud Billing first, check whether you are eligible for a [Starter Tier project](/docs/aistudio-deploying#about-the-starter-tier).

## Limitations {#limitations}

* **Personal Google Accounts only:** The plans on this page apply to personal Google Accounts. AI Pro and AI Ultra benefits in AI Studio are [not included in Google Workspace](https://one.google.com/about/google-ai-plans/#:~:text=I%E2%80%99m%20a%20Google%20Workspace%20customer%2C%20can%20I%20sign%20up%20for%20Google%20AI%20plans%3F) plans and those associated with them. For higher rate limits and access to all models, a [Gemini API key](https://aistudio.google.com/apikey) is the recommended alternative.
* **Subscription quota vs. API credits:** Your AI Studio subscription quota applies inside the Google AI Studio web interface. Personal Google AI Ultra subscribers also receive an added monthly allowance for [eligible third-party coding agents](/docs/google-ai-plan-in-other-apps) during the fixed 30-day pilot (through January 9, 2027). Subscribing during this period does not affect your Google AI Ultra plan access to Google apps after the pilot. Claimed Google Cloud credits apply to Gemini API requests made with a paid API key, both in AI Studio and in external applications.
* **Different from API billing:** Google AI plans for AI Studio are separate from [Gemini API usage tiers](/docs/billing), which govern API rate limits and spend caps.
* **Primary subscriber only:** Monthly API credits are issued only to the primary subscriber's Google Account and can be applied to a single Cloud Billing account. Family plan members and Google AI Plus plans are not eligible for Google Developer Program API credits.
* **Google One AI credits:** [Google One AI credits](https://support.google.com/googleone/answer/16287445) are a separate consumer credit system. They do not work in AI Studio and do not overlap with Google Cloud credits.
* **Frontier model access:** [Gemini Helium](/docs/models/gemini-helium) and [Gemini Hydrogen](/docs/models/gemini-4-hydrogen) are available on all plans, including Free. [Gemini Neon](/docs/models/gemini-4-neon) and select image, video, music, and speech models require a paid Google AI Pro or Google AI Ultra subscription (or a [paid Gemini API key](/docs/billing#setup-billing) where supported). [Gemini Carbon](/docs/models/gemini-4-carbon) requires AI Ultra in AI Studio, or a paid API key. See [Frontier model access on trial and promotional plans](/docs/google-ai-plans#trial-and-promotional-plans).
* **Agent access:** Google AI plans do not include subscription quota for agents like Deep Research or Antigravity Preview. These features require a [paid API key](/docs/billing#setup-billing), which can draw from your claimed API credits.

## What's next {#whats-next}

* [Use your Google AI Ultra plan in eligible coding agents](/docs/google-ai-plan-in-other-apps) during the fixed 30-day pilot (through January 9, 2027).
* Follow the visual guide to [claim Google AI plan credits in AI Studio](https://aistudio.google.com/learn/claim-google-ai-plan-credits-in-ai-studio).
* Understand [Gemini API billing, Prepay, and spend caps](/docs/billing).
* Learn more about [AI Studio Build mode](/docs/aistudio-build-mode).
* Learn more about [Starter Tier in AI Studio](/docs/aistudio-deploying#about-the-starter-tier) and [Google Cloud Starter Tier](https://docs.cloud.google.com/docs/starter-tier).
* Explore available [Gemini models](/docs/models).

