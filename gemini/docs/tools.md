> ## AI Agent Context
> - Full documentation index: https://aistudio.google.com/llms.txt
> - Gemini Docs MCP server (consistent live info): https://gemini-api-docs-mcp.dev
> - Coding agent skills & setup guide: https://aistudio.google.com/docs/coding-agents.md
> - Step-by-step agent setup instructions: https://aistudio.google.com/docs/agent-setup-prompt.md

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

## Available built-in tools {#build-in-tools}

<table>
<thead>
<tr>
<th>

Tool

</th>
<th>

Description

</th>
<th>

Use Cases

</th>
</tr>
</thead>
<tbody>
<tr>
<th>

[Google Search](/docs/google-search)

</th>
<th>

Ground responses in current events and facts from the web to reduce hallucinations.

</th>
<th>

Answering questions about recent events, verifying facts with diverse sources.

</th>
</tr>
<tr>
<td>

[Google Maps](/docs/maps-grounding)

</td>
<td>

Build location-aware assistants that can find places, get directions, and provide rich local context.

</td>
<td>

Planning travel itineraries with multiple stops, finding local businesses based on user criteria.

</td>
</tr>
<tr>
<td>

[Code Execution](/docs/code-execution)

</td>
<td>

Allow the model to write and run Python code to solve math problems or process data accurately.

</td>
<td>

Solving complex mathematical equations, processing and analyzing text data precisely.

</td>
</tr>
<tr>
<td>

[URL Context](/docs/url-context)

</td>
<td>

Direct the model to read and analyze content from specific web pages or documents.

</td>
<td>

Answering questions based on specific URLs or documents, retrieving information across different web pages.

</td>
</tr>
<tr>
<td>

[Computer Use](/docs/computer-use)

</td>
<td>

Enable Gemini to view a screen and generate actions to interact with web browser UIs (Client-side execution).

</td>
<td>

Automating repetitive web-based workflows, testing web application user interfaces.

</td>
</tr>
<tr>
<td>

[File Search](/docs/file-search)

</td>
<td>

Index and search your own documents to enable Retrieval Augmented Generation (RAG).

</td>
<td>

Searching technical manuals, question answering over proprietary data.

</td>
</tr>
<tr>
<td>

[Tool Retrieval (Preview)](/docs/tool-retrieval)

</td>
<td>

Let the model search your tool library and load only the schemas it needs.

</td>
<td>

Agents with dozens of functions, or several connected MCP servers.

</td>
</tr>
</tbody>
</table>

See [Pricing](/docs/tools#pricing) below for details on costs associated with
specific tools.

## Pricing {#pricing}

<table>
<thead>
<tr>
<th>

Feature

</th>
<th>

Free Tier

</th>
<th>

Paid Tier, per 1M tokens in USD

</th>
</tr>
</thead>
<tbody>
<tr>
<th>

[Google Search](/docs/google-search#pricing)*

</th>
<th>

500 RPD free (limit shared for Flash and Flash-Lite).    
Not available for Pro.

</th>
<th>

Gemini 2.5 models:    
1,500 RPD free (limit shared for Flash and Flash-Lite).    
Then $35 / 1,000 grounded prompts    
Gemini 3 and newer models:    
5,000 free search queries per month (shared across all Gemini 3 and newer
models), then $14 per 1,000 search queries. (Subject to a default daily cap of
1,500 grounded API requests per day (RPD) per project on the Gemini Developer
API.)

</th>
</tr>
<tr>
<td>

[Google Maps](/docs/maps-grounding#pricing-and-rate-limits)

</td>
<td>

500 RPD    
Not available for Pro.

</td>
<td>

Gemini 2.5 models:    
1,500 RPD free (limit shared for Flash and Flash-Lite)    
10,000 RPD free for Pro.    
Then $25 / 1,000 grounded prompts    
Gemini 3 and newer models:    
5,000 requests per month (free, shared across all Gemini 3 and newer models), then
$14 / 1,000 search queries.

</td>
</tr>
<tr>
<td>

[Code execution](/docs/code-execution#billing)

</td>
<td>

Free of charge

</td>
<td>

Code execution is billed at the standard token rates for the selected model.
  
Costs are determined solely by tool usage; no charges accrue for session    
runtime. Generated code and execution results are billed as **Output    
tokens** when created, and as **Input tokens** when used by the model in    
its iterative reasoning process.

</td>
</tr>
<tr>
<td>

[URL context](/docs/url-context#limitations)

</td>
<td>

Free of charge

</td>
<td>

Charged as input tokens per model pricing.

</td>
</tr>
<tr>
<td>

[Computer use](/docs/computer-use)

</td>
<td>

Not available

</td>
<td>

Charged as regular tokens per model pricing (e.g., standard [Gemini 3.8
Flash](/docs/pricing#gemini-3.8-flash) pricing).

</td>
</tr>
<tr>
<td>

[File search](/docs/file-search#pricing)

</td>
<td>

Free of charge

</td>
<td>

Charged for embeddings at [Gemini Embedding](/docs/pricing#gemini-embedding)
($0.15 / 1M tokens) or
[Gemini Embedding 2](/docs/pricing#gemini-embedding-2) rates.   
Retrieved document tokens charged as regular tokens per model pricing.

</td>
</tr>
<tr>
<td>

[Tool retrieval](/docs/tool-retrieval#pricing)

</td>
<td>

Free of charge

</td>
<td>

No separate charge. The deferred tool list, the tool search instructions, and loaded tool schemas are charged as input tokens per model pricing. Each server-side tool search runs an extra model call whose prompt is reported as tool-use tokens and charged at the input token rate.

</td>
</tr>
<tr>
<td>

[Custom Tools endpoint (Gemini 3.1 Pro Preview)](/docs/models/gemini-3.1-pro-preview)

</td>
<td>

Not available

</td>
<td>

Same as [Gemini 3.1 Pro Preview](/docs/pricing#gemini-3.1-pro-preview)
pricing

</td>
</tr>
</tbody>
</table>

* For Gemini 3 and newer models, a customer-submitted request
to Gemini may result in one or more queries to Google Search. You will be
charged for each individual search query performed. See [Counting billed search
queries](/docs/google-search#counting-billed-search-queries).

## How tools execution works {#how-tools-execution-works}

Tools allow the model to request actions during a conversation. The flow differs
depending on whether the tool is built-in (managed by Google) or custom (managed
by you).

### Built-in tool flow {#built-in-tool-flow}

For built-in tools (Google Search, Google Maps, URL Context, File Search,
Code Execution), the entire process happens within one API call:

1. **You** send a prompt: "What is the square root of the latest stock price of
   GOOG?"

2. **Gemini** decides it needs tools and executes them on Google's servers
   (e.g., searches for the stock price, then runs Python code to calculate the
   square root).

3. **Gemini** sends back the final answer grounded in the tool results.


### Custom tool flow (Function calling) {#custom-tool-flow-function-calling}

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


> **Note:**
> 
> Preview: For those building with a mix of bash and custom tools, Gemini 3.1 Pro
> Preview comes with a separate endpoint available via the API called
> [`gemini-3.1-pro-preview-customtools`](/docs/models/gemini-3.1-pro-preview#gemini-31-pro-preview-customtools).

Learn more in the [Function calling guide](/docs/function-calling).

### Combining built-in and custom tools flow {#combining-built-in-and-custom-tools-flow}

> **Note:**
> 
> Preview: Gemini 4 and Gemini 3 series models support the option to combine built-in tools
> with custom tools in a single turn.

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

## Structured outputs vs. function calling {#structured-outputs-vs-function-calling}

Gemini offers two methods for generating structured outputs. Use [Function
calling](/docs/function-calling) when the model needs to perform an
intermediate step by connecting to your own tools or data systems. Use
[Structured Outputs](/docs/structured-output) when you strictly need
the model's final response to adhere to a specific schema, such as for rendering
a custom UI.

## Structured outputs with tools {#structured-outputs}

> **Note:**
> 
> Preview: This feature is available only to Gemini 4 and Gemini 3 series models.

You can combine [Structured Outputs](/docs/structured-output) with
built-in tools to ensure that model responses grounded in external data or
computation still adhere to a strict schema.

See [Structured outputs with tools](/docs/structured-output?example=recipe#tools)
for code examples.

