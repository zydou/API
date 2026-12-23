> ## AI Agent Context
> - Full documentation index: https://aistudio.google.com/llms.txt
> - Gemini Docs MCP server (consistent live info): https://gemini-api-docs-mcp.dev
> - Coding agent skills & setup guide: https://aistudio.google.com/docs/coding-agents.md
> - Step-by-step agent setup instructions: https://aistudio.google.com/docs/agent-setup-prompt.md

# Rebuilding the Gemini API docs for agents

Explore the Gemini API docs — Browse live references, copy raw Markdown, or connect your coding agent. — [Read the docs](/docs)

Agent docs & tools

[Coding agent setup](/docs/coding-agents) — Connect Docs MCP, skills, and plugins

[Full docs index (llms.txt)](https://aistudio.google.com/llms.txt) — Lightweight Markdown index of every page

[Choosing a Gemini model](/docs/choosing-a-model) — Pick the right Gemini 4 model

[Gemini API CLI](/docs/cli) — Call Gemini models and media from terminal

Picture launch day for a new model like Gemini Neon. You open your coding agent to try it out. Maybe you don't open the docs at all, and your agent decides on its own to go find them, navigate to the right page, and write your code. Or maybe you do open the docs, grab the link, and throw the URL at your agent.

Either way, your agent is reading the docs right alongside you. Today, more than half of all HTTP requests to our docs come from agents, CLIs, and automated tools rather than web browsers.

When we looked at what happened on launch day with our old Gemini API docs on `ai.google.dev`, the cracks were obvious. Like most existing documentation sites, that setup was built to publish web pages first. Serving anything else, like Markdown, meant maintaining a separate pipeline. Every time a new format or channel showed up, we had to bolt another pipeline onto a system that only understood HTML. As agents became primary readers, we couldn't adapt quickly to new formats, and updates took too long to reach new delivery channels. In a space where standards shift very rapidly, we needed a setup that could keep up and let us move first.

At the same time, you were still bouncing between `ai.google.dev` to read about a model and Google AI Studio to get an API key or create in [Build](https://ai.studio/build). Moving the docs into AI Studio solved that split, and our team could build the new frontend and delivery pipelines, but we still had to figure out where the content itself should live so every surface stays in sync on launch day.

Around the same time, Google Cloud's documentation platform team (who built our previous platform) was working on a similar headless CMS, so we teamed up to build it together. We launched the Gemini API docs inside [Google AI Studio](/docs) as the first major site on that foundation, and the same platform is now rolling out across Google.

## Designing for how agents read docs {#designing-for-how-agents-read-docs}

Rebuilding from scratch gave us a chance to design around what agents actually do when they land on your site.

### One pipeline for every surface {#one-pipeline-for-every-surface}

Agents don't browse docs the way humans do. Over a recent week of traffic, nearly 2 in 5 AI coding agent page fetches (39%) went straight to five heavy reference pages: pricing (23% alone), models, rate limits, changelog, and deprecations. Intro pages like the docs landing page, Get Started, and quickstarts made up less than 0.5%. Those reference pages are also the ones that change on every launch, so keeping every format in sync matters.

Whether you're browsing an interactive pricing table or your agent is pulling model IDs mid-task, everyone needs the same answer at the same time. We needed one pipeline that delivers both the web app and Markdown, while also updating our internal knowledge API and both `/llms.txt` and `/llms-full.txt` automatically whenever we add or edit a doc, so agents can discover and read however they see fit.

To do that, we kept a docs-as-code workflow in the AI Studio repository and paired it with the headless CMS. We write in Markdoc so interactive components like code tabs and model cards share one definition, and we can quickly spin up whatever component the team needs. Every commit checks links and routes before merge, then compiles each page into a structured syntax tree alongside its Markdown source.

From there, the AI Studio web app is just one client. The website renders interactive HTML from the tree, and agents get matching Markdown from the same source. For example, when we launched Gemini Neon, a single publish updated the website, every Markdown URL, `/llms.txt`, `/llms-full.txt`, and our internal knowledge API at once. Because content is decoupled from web layout, we can also add new renderers later, such as structured JSON or typed tool schemas, without rewriting a single page.

![Diagram showing the shift from legacy ai.google.dev where separate agent outputs drift out of sync, to a single headless CMS source updating the website and agent formats together for Gemini Neon.](https://www.gstatic.com/cloud-cms/1ceaf0579bbb3353efc7d11facecd18c.gif)

### Automatic Markdown, with signposts just in case {#automatic-markdown-with-signposts-just-in-case}

Having Markdown only helps if your agent actually receives it. We didn't want to wait for agents to add `.md` to a URL or send a `text/markdown` header, because often they just fetch the normal link and get stuck reading bloated HTML. So now when an agent CLI, `curl`, or a code library requests a standard doc URL, our server returns Markdown automatically, while browsers and `Googlebot` still get the full HTML experience.

Just in case an agent lands on an HTML page or wants to find the rest of the docs from a single link, we also signpost the alternatives at every layer:

* **Top of every Markdown page:** A short header points agents straight to our full docs index (`/llms.txt`), our MCP server, and our coding-agent setup guide. See for yourself on [aistudio.google.com/docs/pricing.md](https://aistudio.google.com/docs/pricing.md).
* **Inside every HTML page:** Link discovery tags in the document `<head>` and HTTP response headers point to the page's `.md` version and `/llms.txt`.

![Side-by-side HTTP response diagram for aistudio.google.com/docs/function-calling showing Browser and Googlebot receiving text/html with head discovery tags, while agent CLIs, curl, and Accept: text/markdown requests automatically receive text/markdown with the AI Agent Context block, roughly 70% smaller.](https://www.gstatic.com/cloud-cms/2eecaf1bc0809060e5595efde80b0c91.png)

Our first full week of traffic on `aistudio.google.com/docs` showed why making Markdown automatic matters. Nearly 97% of agent CLI fetches and two-thirds of `curl` requests hit plain browser URLs without `.md`. Across the week, 57% of all HTTP docs responses were served as Markdown or `/llms.txt`. Skipping the HTML shell cut the average response size by roughly 70%, or more than 3x fewer tokens.

### Beyond raw pages {#beyond-raw-pages}

Markdown makes a single page fast and accurate to read, once your agent knows which page it wants. In practice, agents still run into two problems. First, fetching full pages one by one to hunt for an answer wastes context window space. Second, even with live docs available, models sometimes fall back on older SDK patterns from their training data.

To solve both, we also have a set of agent tools under the **Agents** tab on [aistudio.google.com/docs](/docs). You can start with zero setup and layer on tools when you need them:

* **Connect the Gemini Docs MCP server:** Give your agent live search and page-read tools via the [Gemini Docs MCP server](/docs/coding-agents#mcp-setup) so it pulls only what it needs without filling up its context window:

```bash
npx add-mcp "https://gemini-api-docs-mcp.dev"
```

* **Install Gemini Agent Skills:** Open-source skills in our [gemini-skills repository](https://github.com/google-gemini/gemini-skills) give your agent concrete instructions for writing current code with the `google-genai` SDK and Interactions API:

```bash
npx skills add google-gemini/gemini-skills --skill gemini-api-dev
```

* **Install the Gemini API plugin:** In Antigravity, install the [Gemini API plugin](https://github.com/google-gemini/gemini-skills) to bundle the Docs MCP server and all official skills in one step (SDK skills also come pre-installed in AI Studio Build; install the [Gemini API CLI](/docs/cli) separately for local shells and CI):

```bash
agy plugin install https://github.com/google-gemini/gemini-skills
```

* **Fetch any standard doc URL or index:** For zero-setup access, paste any Gemini API doc link into your agent for automatic Markdown, or point it to [llms.txt](https://aistudio.google.com/llms.txt) (an index of every page) or [llms-full.txt](https://aistudio.google.com/llms-full.txt) (a single-file bundle).

## What to consider for your own docs site {#what-to-consider-for-your-own-docs-site}

You don't need to rebuild your entire CMS tomorrow to make your documentation work better for agents. Four lessons from our rebuild apply to almost any docs site:

1. **Prioritize heavy reference pages over tutorials.** Agents rarely read getting-started guides. Start by making your pricing, models, limits, changelogs, and API references structured and easy to fetch.
2. **Generate human and agent views from one source.** Scraping your live website to build separate agent files creates drift every time you ship. Keep authoring decoupled from web layout so updates stay in sync and you can support new formats quickly.
3. **Serve Markdown automatically on canonical URLs.** Don't wait for agents to ask for `.md` endpoints. Return Markdown to CLIs and agent user-agents by default, and signpost your `.md` URLs and `/llms.txt` both at the top of Markdown responses and in HTML head tags.
4. **Help agents search, not just fetch.** Pair readable page URLs with a lightweight index like `/llms.txt` and targeted search tools like an MCP server so agents can find the right detail without burning through context tokens.

Model weights will always lag behind your latest release. On launch day, your live docs and the tools around them (from automatic Markdown to MCP servers and skills) are what decide whether the user's agent can actually build with your product or gets stuck writing yesterday's code. Sharing knowledge is no longer just publishing static pages. Going forward, start treating your documentation like an API.

Give your coding agent live Gemini context — Point your agent at aistudio.google.com/docs, connect the Gemini Docs MCP server, or install official skills. — [Open Gemini API docs](/docs)

