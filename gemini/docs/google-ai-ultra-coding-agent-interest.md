> ## AI Agent Context
> - Full documentation index: https://aistudio.google.com/llms.txt
> - Gemini Docs MCP server (consistent live info): https://gemini-api-docs-mcp.dev
> - Coding agent skills & setup guide: https://aistudio.google.com/docs/coding-agents.md
> - Step-by-step agent setup instructions: https://aistudio.google.com/docs/agent-setup-prompt.md

# AI Ultra in 3P coding agents: Partner interest form {.h0}

Let people sign in to your app with their personal Google Account and use their
Google AI Ultra plan to access Gemini models. When a user connects their plan,
Gemini API requests from your app draw from a separate monthly allowance
included with their Google AI Ultra subscription instead of your Google Cloud
project.

[One sign-in](/docs/google-ai-ultra-coding-agent-interest#how-it-works) — Users connect the personal Google Account linked to their Google AI Ultra plan directly in your app.

[Separate monthly allowance](/docs/google-ai-plan-in-other-apps#plan-limits) — Google AI Ultra subscribers bring a separate monthly allowance, with no impact on their Gemini app, Google AI Studio, or Google Antigravity limits.

User control — Users approve inference-only Gemini access on Google's consent screen and can disconnect your app anytime from their Google Account.

## How it works {#how-it-works}

1.  A user selects **Google AI Ultra plan** in your app and signs in with their
    personal Google Account.
2.  Google asks the user to approve inference-only access to Gemini models on
    their plan.
3.  Your app gets an OAuth token scoped to per-user Gemini inference.
4.  Your app calls the Gemini API with that token. Usage draws from the user's
    separate monthly allowance for eligible third-party apps, not your Google
    Cloud project.

## Who should apply {#who-should-apply}

We're starting with partners whose users already subscribe to a personal Google
AI Ultra plan and want to use Gemini in third-party coding tools. Strong fits
include:

*   Coding agents, agent harnesses, and terminal tools
*   IDE and editor extensions
*   Local desktop apps where Gemini is a core feature

Open-source projects and commercial apps are both welcome. Building another type
of app? Register your interest in the [following
form](/docs/google-ai-ultra-coding-agent-interest#register-interest) to help
inform future waves. If you build tools for other developers, see [Partner and
library integrations](/docs/partner-integration) too.

## Register interest {#register-interest}

This feature is in a limited pilot with a small set of partners. Tell us about
your app, and we'll reach out if there's a fit.

[Fill out the interest form](https://docs.google.com/forms/d/e/1FAIpQLSeOLBOWff3B8xSp7Gjh-uCxCyU5L6QJpo8mHeF7A_jKvKRZRw/viewform)

## What happens next {#what-happens-next}

We review every submission. If your app is a fit for the pilot, we'll email you
with next steps, including the partner terms, branding guidelines, and
integration guide.

Approved partners agree to the partner terms and the
[Gemini API Additional Terms of Service for Unpaid Services](/docs/terms#unpaid-services).
Because space in the pilot is limited, we can't respond to every request.

## Related resources {#related-resources}

*   [Use your Google AI Ultra plan in eligible coding
    agents](/docs/google-ai-plan-in-other-apps): See eligible apps, available
    models, and how the separate monthly allowance works.
*   [Google AI plans](/docs/google-ai-plans): Learn what Google AI Pro and Ultra
    include in Google AI Studio and the Gemini API.

