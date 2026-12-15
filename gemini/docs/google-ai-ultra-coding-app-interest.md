> ## AI Agent Context
> - Full documentation index: https://aistudio.google.com/llms.txt
> - Gemini Docs MCP server (consistent live info): https://gemini-api-docs-mcp.dev
> - Coding agent skills & setup guide: https://aistudio.google.com/docs/coding-agents.md
> - Step-by-step agent setup instructions: https://aistudio.google.com/docs/agent-setup-prompt.md

# Connect with Gemini interest form {.h0}

Let people sign in to your app with their Google Account and use the Google AI
Ultra plan they already have for access to Gemini. When a user signs in with
Google and connects their plan, Gemini API requests from your app run on that
user's Google AI Ultra plan instead of your API key.

[One sign-in](/docs/google-ai-ultra-coding-app-interest#how-it-works) — Users sign in with the Google Account they already use. No API keys to copy or manage.

[Their plan, their quota](/docs/google-ai-plans) — Google AI Ultra subscribers bring their plan's Gemini quota to your app.

User control — Users see what your app can access and can disconnect it at any time from their Google Account.

## How it works {#how-it-works}

1.  A user clicks **Sign in with Google** in your app.
2.  Google asks the user to approve your app's access to Gemini on their plan.
3.  Your app gets an OAuth token scoped to the Gemini API.
4.  Your app calls the Gemini API with that token. Usage counts against the
    user's Google AI Ultra plan, not your Google Cloud project.

## Who should apply {#who-should-apply}

We're starting with partners whose users already pay for Google AI Ultra and
want to use it outside of Google products. Strong fits include:

*   Coding agents, agent harnesses, and terminal tools
*   IDE and editor extensions
*   Desktop and web apps where Gemini is a core feature

Open-source projects and commercial apps are both welcome. If you build tools
for other developers, see [Partner and library
integrations](/docs/partner-integration) too.

## Register interest {#register-interest}

This feature is in a limited pilot with a small set of partners. Tell us about
your app, and we'll reach out if there's a fit.

[Fill out the interest form](https://docs.google.com/forms/d/e/1FAIpQLSeOLBOWff3B8xSp7Gjh-uCxCyU5L6QJpo8mHeF7A_jKvKRZRw/viewform)

## What happens next {#what-happens-next}

We review every submission. If your app is a fit for the early access program,
we'll email you with next steps, including the program terms and setup guide.

People in the early access program agree to the
[Early Access Program rules](/docs/eap#program-rules). Because space is
limited, we can't respond to every request.

## Related resources {#related-resources}

*   [Google AI plans](/docs/google-ai-plans): Learn what Google AI Pro and Ultra
    include in AI Studio and the Gemini API.
*   [OAuth authentication](/docs/oauth): Set up OAuth for the Gemini API in your
    own Google Cloud project.
*   [Gemini API Early Access Program](/docs/eap): Learn how early access works.

