> ## AI Agent Context
> - Full documentation index: https://aistudio.google.com/llms.txt
> - Gemini Docs MCP server (consistent live info): https://gemini-api-docs-mcp.dev
> - Coding agent skills & setup guide: https://aistudio.google.com/docs/coding-agents.md
> - Step-by-step agent setup instructions: https://aistudio.google.com/docs/agent-setup-prompt.md

# Getting started with Computer Use in Gemini

Ready to build UI agents? — Create a Gemini API key in Google AI Studio on the free-of-cost tier. — [Get API key](/apikey)

Official resources

[Computer Use documentation](/docs/computer-use) — Full loop guides, action schemas, and custom functions

[Browser starter on GitHub](https://github.com/google-gemini/computer-use-preview) — Playwright, Browserbase, and Docker sandbox CLI

[Android starter on GitHub](https://github.com/google-gemini/gemini-android-computer-use-quickstart) — ADB-driven mobile automation on virtual devices

[Gemini Browserbase demo](https://gemini.browserbase.com/) — Test a cloud browser agent with zero local setup

Many everyday workflows still live behind graphical interfaces: filling out web forms, stepping through app flows, or gathering data across tabs. Computer Use in the Gemini API lets you build agents that navigate browsers, mobile apps, and desktops visually. Using screenshots, Gemini "sees" the screen and "acts" through UI commands such as clicks, keystrokes, scrolls, and gestures.

With Computer Use, you can build agents that:

* Automate repetitive data entry or form filling on websites.
* Perform automated testing of web applications and user flows.
* Conduct research across various websites (for example, gathering product information, prices, and reviews from e-commerce sites to inform a purchase).

In this post, you will learn how Computer Use works, launch your first browser or mobile agent, and explore the supported Gemini models.

## How it works {#how-it-works}

Unlike server-side tools, Computer Use runs as a continuous loop between your application and the Gemini API. Gemini plans what to do next from visual context, while your code executes each action and returns the updated screen.

![Computer Use interaction loop between Gemini and the client environment](https://www.gstatic.com/cloud-cms/11f06431115108612ca61d317f97e7fc.webp)

Each turn of the loop follows four steps:

* Send the user's goal and a screenshot of the current screen to the model with the Computer Use tool enabled.
* Receive the model's response containing the next suggested UI action, such as clicking, typing, or scrolling.
* Execute that action in your client environment.
* Capture a new screenshot of the updated screen and send it back to the model to request the next step.

This process repeats until the model completes the task.

## Quickstart {#quickstart}

Enable Computer Use in an API request by passing `computer_use` and a target `environment` (`"browser"`, `"mobile"`, or `"desktop"`) in `tools`:

```python
from google import genai

client = genai.Client()

interaction = client.interactions.create(
    model="gemini-4-hydrogen",
    input="Search for 'Gemini API' on Google.",
    tools=[{"type": "computer_use", "environment": "browser"}],
)

print(interaction)
```

To turn this single request into a full agent, pair it with a sandboxed environment and a client-side handler that runs each returned action and sends back a fresh screenshot. See the [Computer Use documentation](/docs/computer-use#implement-computer-use) for complete loop examples in Python, JavaScript, Java, and Go.

## Starter repositories {#starter-repositories}

If you want a working agent loop out of the box without writing action handlers from scratch, start from our open-source reference repositories on GitHub.

### Browser agent {#browser-agent}

The [google-gemini/computer-use-preview](https://github.com/google-gemini/computer-use-preview) repository provides a ready-to-run Python CLI for web automation, complete with Playwright action handlers, or cloud browser support through Browserbase.

Here is the browser starter agent searching Google Flights in a local Playwright session:

```prompt
Go to https://www.google.com/travel/flights and search for good flights from Berlin to Istanbul in the first week of august
```

[Browser starter agent searching Google Flights in a local Playwright session](https://firebasestorage.googleapis.com/v0/b/ais-content-production-3.firebasestorage.app/o/editorial-assets%2Fgetting-started-with-computer-use%2F4e6576dd.mp4?alt=media&token=4e6576dd)

### Android agent {#android-agent}

Setting `environment` to `"mobile"` switches Gemini to mobile-specific actions for opening apps, tapping, swiping, and navigating back. The [google-gemini/gemini-android-computer-use-quickstart](https://github.com/google-gemini/gemini-android-computer-use-quickstart) repository connects Gemini to an Android Virtual Device over ADB and includes a setup script to boot a virtual phone.

Here is Gemini completing a task on an Android emulator with the quickstart:

```prompt
find the latest blog post from patrick loeber and summarize it
```

[Gemini completing a task on an Android emulator with the Android Computer Use quickstart](https://firebasestorage.googleapis.com/v0/b/ais-content-production-3.firebasestorage.app/o/editorial-assets%2Fgetting-started-with-computer-use%2F81049533.mp4?alt=media&token=81049533)

## Capabilities and supported models {#capabilities-and-supported-models}

Gemini 4 models (along with supported Gemini 3.x models) include several built-in capabilities for Computer Use agents:

* Multi-environment support to target [browser, mobile, and desktop](/docs/computer-use#supported-environments) interfaces with tailored action sets.
* Streamlined actions with intents, returning an `intent` field on every step that explains why the model chose that action.
* Configurable [safety policies](/docs/computer-use#safety-policies) with built-in policy categories, confirmation hooks, and overrides.
* Opt-in [prompt injection detection](/docs/computer-use#prompt-injection) that scans screenshots for hidden adversarial instructions.

You can enable Computer Use on the following [models](/docs/computer-use#model-versions):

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

Best for

</th>
</tr>
</thead>
<tbody>
<tr>
<th>

Gemini Hydrogen

</th>
<th>

`gemini-4-hydrogen`

</th>
<th>

Recommended default: fast and cost-efficient for everyday computer use and interactive agentic UI workflows

</th>
</tr>
<tr>
<td>

Gemini Neon

</td>
<td>

`gemini-4-neon`

</td>
<td>

Deeper reasoning for complex interactive workflows, finishing faster with fewer output tokens than Carbon

</td>
</tr>
<tr>
<td>

Gemini Carbon

</td>
<td>

`gemini-4-carbon`

</td>
<td>

Long-horizon asynchronous runs, deep verification, and the hardest multi-step UI tasks

</td>
</tr>
<tr>
<td>

Gemini 3.5 Flash-Lite

</td>
<td>

`gemini-3.5-flash-lite`

</td>
<td>

Fastest, lowest-cost option for high-volume or low-latency browser and mobile tasks

</td>
</tr>
</tbody>
</table>

## What's next {#what-s-next}

Computer Use lets you automate workflows across web browsers, mobile apps, and desktops from visual context alone. Because UI agents interact with live interfaces and untrusted content, always run them in a sandboxed environment and review the [safety best practices](/docs/computer-use#safety-best-practices) before deploying beyond local prototypes.

Explore these resources to start building:

* [Computer Use documentation](/docs/computer-use) for full loop guides, action schemas, and custom user-defined functions
* [Browser starter repository](https://github.com/google-gemini/computer-use-preview) for Playwright, Browserbase, and Docker sandbox examples
* [Android starter repository](https://github.com/google-gemini/gemini-android-computer-use-quickstart) for ADB-driven mobile automation
* [Gemini Browserbase demo](https://gemini.browserbase.com/) to test a browser agent in the cloud with zero setup

Turn visual workflows into working agents — Create a Gemini API key in Google AI Studio or explore the full Computer Use reference docs. — [Get API key](/apikey)

