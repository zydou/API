> ## AI Agent Context
> - Full documentation index: https://aistudio.google.com/llms.txt
> - Gemini Docs MCP server (consistent live info): https://gemini-api-docs-mcp.dev
> - Coding agent skills & setup guide: https://aistudio.google.com/docs/coding-agents.md

# Using tools with Gemini API

Tools extend the capabilities of Gemini models, enabling them to take action in
the world, access real-time information, and perform complex computational
tasks. Models can use tools in both standard request-response interactions and
real-time streaming sessions using the [Live API](/docs/live-api/tools).

Tools are specific capabilities (like Google Search or Code Execution) that a
model can use to answer queries. The Gemini API provides a suite of fully
managed, built-in tools, or you can define custom tools using [Function
Calling](/docs/function-calling).

To build multi-step, goal-oriented systems, see the [Agents
Overview](/docs/agents).

## Available built-in tools  {% id="build-in-tools" %}

{% table %}
  * Tool
  * Description
  * Use Cases

  ---

  * [Google Search](/docs/google-search)
  * Ground responses in current events and facts from the web to reduce hallucinations.
  * Answering questions about recent events, verifying facts with diverse sources.

  ---

  * [Google Maps](/docs/maps-grounding)
  * Build location-aware assistants that can find places, get directions, and provide rich local context.
  * Planning travel itineraries with multiple stops, finding local businesses based on user criteria.

  ---

  * [Code Execution](/docs/code-execution)
  * Allow the model to write and run Python code to solve math problems or process data accurately.
  * Solving complex mathematical equations, processing and analyzing text data precisely.

  ---

  * [URL Context](/docs/url-context)
  * Direct the model to read and analyze content from specific web pages or documents.
  * Answering questions based on specific URLs or documents, retrieving information across different web pages.

  ---

  * [Computer Use](/docs/computer-use)
  * Enable Gemini to view a screen and generate actions to interact with web browser UIs (Client-side execution).
  * Automating repetitive web-based workflows, testing web application user interfaces.

  ---

  * [File Search](/docs/file-search)
  * Index and search your own documents to enable Retrieval Augmented Generation (RAG).
  * Searching technical manuals, question answering over proprietary data.

  ---

  * [Tool Retrieval (Preview)](/docs/tool-retrieval)
  * Let the model search your tool library and load only the schemas it needs.
  * Agents with dozens of functions, or several connected MCP servers.
{% /table %}

See the [Pricing page](/docs/pricing#pricing-for-tools) for details
on costs associated with specific tools.

## How tools execution works  {% id="how-tools-execution-works" %}

Tools allow the model to request actions during a conversation. The flow differs
depending on whether the tool is built-in (managed by Google) or custom (managed
by you).

### Built-in tool flow  {% id="built-in-tool-flow" %}

For built-in tools (Google Search, Google Maps, URL Context, File Search,
Code Execution), the entire process happens within one API call:

1. **You** send a prompt: "What is the square root of the latest stock price of
   GOOG?"

2. **Gemini** decides it needs tools and executes them on Google's servers
   (e.g., searches for the stock price, then runs Python code to calculate the
   square root).

3. **Gemini** sends back the final answer grounded in the tool results.


### Custom tool flow (Function calling)  {% id="custom-tool-flow-function-calling" %}

For custom tools and Computer Use, your application handles the execution:

1. **You** send a prompt along with functions (tools) declarations.

2. **Gemini** might send back structured JSON to call a specific function
   (for example, `{"name": "get_order_status", "args": {"order_id": "123"}}`),
   always with a unique `id`.

3. **You** execute the function in your application or environment.

4. **You** send the function results, with the same `id` as the function call,
   back to Gemini.

5. **Gemini** uses the results to generate a final response or another tool
   call.


{% callout type="note" %}
  Preview: For those building with a mix of bash and custom tools, Gemini 3.1 Pro
  Preview comes with a separate endpoint available via the API called
  [`gemini-3.1-pro-preview-customtools`](/docs/models/gemini-3.1-pro-preview#gemini-31-pro-preview-customtools).

{% /callout %}

Learn more in the [Function calling guide](/docs/function-calling).

### Combining built-in and custom tools flow  {% id="combining-built-in-and-custom-tools-flow" %}

{% callout type="note" %}
  Preview: Gemini 4 and Gemini 3 series models support the option to combine built-in tools
  with custom tools in a single turn.

{% /callout %}

For requests that combine built-in tools and custom tools (function calls), the
model uses [tool context circulation](/docs/tool-combination) to
coordinate execution across different environments:

1. **You** send a prompt and declare the built-in tools and custom functions you
   want to enable, setting a flag to turn on combination support.

2. **Gemini** executes built-in tools and yields to the user if any
   client-side function calls are generated (which executes first depends on the
   prompt and what the model decides). It sends back a response with:

   *    Confirmation of the tool call

   *    Results of the tool response (this may come after the JSON if the model
        generated two parallel function calls)

   *    Structured JSON to call your function

   *    Encrypted thought signatures to preserve context


3. **You** execute the function in your application or environment.

4. **You** return all parts of Gemini's response, plus your function call
   results.

5. **Gemini** generates the final response using all combined context.


Read the [Tool combination guide](/docs/tool-combination) to learn
how to turn on support for built-in and custom tools combination and examples of
context circulation.

## Structured outputs vs. function calling  {% id="structured-outputs-vs-function-calling" %}

Gemini offers two methods for generating structured outputs. Use [Function
calling](/docs/function-calling) when the model needs to perform an
intermediate step by connecting to your own tools or data systems. Use
[Structured Outputs](/docs/structured-output) when you strictly need
the model's final response to adhere to a specific schema, such as for rendering
a custom UI.

## Structured outputs with tools  {% id="structured-outputs" %}

{% callout type="note" %}
  Preview: This feature is available only to Gemini 4 and Gemini 3 series models.

{% /callout %}

You can combine [Structured Outputs](/docs/structured-output) with
built-in tools to ensure that model responses grounded in external data or
computation still adhere to a strict schema.

See [Structured outputs with tools](/docs/structured-output?example=recipe#tools)
for code examples.

