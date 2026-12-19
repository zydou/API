> ## AI Agent Context
> - Full documentation index: https://aistudio.google.com/llms.txt
> - Gemini Docs MCP server (consistent live info): https://gemini-api-docs-mcp.dev
> - Coding agent skills & setup guide: https://aistudio.google.com/docs/coding-agents.md
> - Step-by-step agent setup instructions: https://aistudio.google.com/docs/agent-setup-prompt.md

# Dynamic tool retrieval in the Gemini API

Google AI Studio — Get a Gemini API key and build tool-calling agents in Google AI Studio. — [Get API key](/apikey)

Related documentation

[Tool retrieval docs](/docs/tool-retrieval) — Full API reference, errors, and token pricing

[Gemini Decisions API](/docs/decisions-api) — Calibrated yes/no, choice, and rubric scoring

[Function calling guide](/docs/function-calling) — Multi-turn execution and remote MCP servers

[Dynamic Tool Retrieval](/docs/tool-retrieval) (the Tool Search Tool) is available in preview in the [Gemini API](/docs/interactions-overview). Your agent can keep hundreds of tools on standby, see only short names and descriptions upfront, and load full parameter schemas only when a task needs them.

## How dynamic tool retrieval works {#how-dynamic-tool-retrieval-works}

Dynamic tool retrieval supports two modes, depending on whether you want Gemini to handle search or plug in your own retrieval stack:

* **Built-in [server-side retrieval](/docs/tool-retrieval#server-side):** Add `tool_search` and set [`defer_loading: true`](/docs/tool-retrieval) on functions or [remote MCP servers](/docs/tool-retrieval#mcp). Gemini keeps full parameter schemas out of the initial prompt and sees only a one-line summary per tool (about 26 tokens, or smaller with [short descriptions](/docs/tool-retrieval)). Keep your 3 to 5 most frequent tools loaded and defer the rest. Search, schema loading, and function calling happen in one API request, so your prompt prefix stays [cacheable across turns](/docs/tool-retrieval).
* **Custom [client-side retrieval](/docs/tool-retrieval#client-side):** Declare a `tool_search` tool with `execution: "client"` and keep your functions in an external registry. When the model calls your search tool, you run vector search, permission filtering, or parallel scoring with the [Gemini Decisions API](/docs/decisions-api) at zero output tokens, then return matching schemas in the function result.

![Sequence diagram of built-in server-side dynamic tool retrieval in a single Gemini API call](https://www.gstatic.com/cloud-cms/6d8fd08df435a94e5f63aa7b5af86e3b.png)

## Built-in server-side retrieval {#built-in-server-side-retrieval}

Here is an agent loop example showing how to use built-in server-side tool retrieval. Add the `tool_search` tool to your `tools` list and mark deferred tools with `defer_loading: true`. From there, your loop works like normal function calling: Gemini searches and loads schemas on the server, you run the returned function calls locally, and you send the full [tools list](/docs/tool-retrieval#resend-tools) back on each turn.

**Server-side tool retrieval loop**

```typescript
import { GoogleGenAI } from "@google/genai";

const ai = new GoogleGenAI({ apiVersion: "v1beta" });

const tools = [
  { type: "tool_search" as const },
  {
    type: "function" as const,
    name: "issue_refund",
    description:
      "Refund an order to the original payment method with optional partial amount and reason code.",
    short_description: "Refund an order to the original payment method.",
    defer_loading: true,
    parameters: {
      type: "object",
      properties: {
        order_id: { type: "string" },
        amount: { type: "number" },
      },
      required: ["order_id", "amount"],
    },
  },
  {
    type: "mcp_server" as const,
    name: "order_service",
    url: "https://gemini-api-demos.uc.r.appspot.com/mcp",
    defer_loading: true,
  },
];

function runLocalTool(name: string, args: Record<string, unknown>) {
  if (name === "issue_refund") {
    return { status: "refunded", order_id: args.order_id, amount: args.amount };
  }
  return { error: `Unknown tool: ${name}` };
}

let nextInput: any = "Order A-1042 arrived damaged. Please refund 40 dollars.";
let previousId: string | undefined;
let interaction;

while (true) {
  interaction = await ai.interactions.create({
    model: "gemini-4-neon",
    previous_interaction_id: previousId,
    input: nextInput,
    tools,
  });
  previousId = interaction.id;

  const functionCalls = (interaction.steps ?? []).filter(
    (s) => s.type === "function_call"
  );
  if (functionCalls.length === 0) break;

  nextInput = functionCalls.map((fc) => ({
    type: "function_result" as const,
    name: fc.name,
    call_id: fc.id,
    result: [
      {
        type: "text" as const,
        text: JSON.stringify(
          runLocalTool(fc.name!, (fc.arguments ?? {}) as Record<string, unknown>)
        ),
      },
    ],
  }));
}

console.log(interaction.output_text);
```

### What the server-side response looks like {#what-the-server-side-response-looks-like}

On the first turn, the response steps show the search call, the loaded schema, and the function call for your app to run. The server handles the search steps for you, so you only execute your own function calls. If you run [stateless](/docs/tool-retrieval#stateless), send every step and its signature back unchanged.

**Example server-side response**

```typescript
{
  "id": "v1_Chd5eFVBYTZYZkpZam0yOG9QbUl6MjJRTRIXeXhVQWE2WGZKWWptMjhvUG1JejIyUU0",
  "status": "requires_action",
  "steps": [
    {
      "type": "tool_search_call",
      "id": "call_4556920196118434386",
      "arguments": {"function_names": ["issue_refund"]},
      "signature": "..."
    },
    {
      "type": "tool_search_result",
      "call_id": "call_4556920196118434386",
      "result": [
        {
          "type": "function",
          "name": "default_api:issue_refund",
          "parameters": {"...": "..."}
        }
      ],
      "signature": "..."
    },
    {
      "type": "function_call",
      "id": "call_12826847808633637368",
      "name": "issue_refund",
      "arguments": {"order_id": "A-1042", "amount": 40}
    }
  ]
}
```

## Build your own retriever with the Decisions API {#build-your-own-retriever-with-the-decisions-api}

Here is an agent loop example showing how to plug in your own retriever with the [Gemini Decisions API](/docs/decisions-api). Declare a `tool_search` tool with `execution: "client"` and keep your tool catalog outside the request. When the model calls your search tool, Gemini Decision 2 scores your tools in parallel with calibrated probabilities (0 to 1) at zero output tokens, and your app returns only the matching schemas.

![Diagram showing client-side tool retrieval with Gemini Decision 2 scoring 200 external tools and injecting the matching schema into function_result](https://www.gstatic.com/cloud-cms/66e3da37f738585538e4fffc1dc40cdc.png)

**Client-side retriever with Gemini Decision 2**

```typescript
import { GoogleGenAI } from "@google/genai";

const ai = new GoogleGenAI({ apiVersion: "v1beta" });

// External tool catalog (never sent in tools[] upfront)
const TOOL_REGISTRY = {
  get_billing_history: {
    type: "function" as const,
    name: "get_billing_history",
    description: "Retrieve invoices and payment history for a user.",
    parameters: {
      type: "object",
      properties: { user_id: { type: "integer" } },
      required: ["user_id"],
    },
  },
  get_shipment_status: {
    type: "function" as const,
    name: "get_shipment_status",
    description: "Track package delivery status and carrier updates.",
    parameters: {
      type: "object",
      properties: { order_id: { type: "string" } },
      required: ["order_id"],
    },
  },
};

async function searchRegistryWithDecisions(query: string, threshold = 0.5) {
  const questions = Object.fromEntries(
    Object.entries(TOOL_REGISTRY).map(([name, schema]) => [
      name,
      {
        type: "noul" as const,
        instructions: `Is the tool '${name}' (${schema.description}) needed for this request?`,
      },
    ])
  );

  const decision = await ai.decisions.create({
    model: "gemini-decision-2",
    input: query,
    questions,
  });

  return Object.entries(decision.answers ?? {})
    .filter(([, ans]) => ans.type === "noul" && (ans.noul ?? 0) >= threshold)
    .map(([name]) => TOOL_REGISTRY[name as keyof typeof TOOL_REGISTRY]);
}

const tools = [
  {
    type: "tool_search" as const,
    execution: "client" as const,
    name: "search_tool_registry", // any name you want
    description:
      "Search the internal tool registry for billing, shipping, or account tools.",
    parameters: {
      type: "object",
      properties: { query: { type: "string" } },
      required: ["query"],
    },
  },
];

let nextInput: any = "Look up the billing history and invoices for user 123.";
let previousId: string | undefined;
let interaction;

while (true) {
  interaction = await ai.interactions.create({
    model: "gemini-4-neon",
    previous_interaction_id: previousId,
    input: nextInput,
    tools, // stays unchanged across turns
  });
  previousId = interaction.id;

  const functionCalls = (interaction.steps ?? []).filter(
    (s) => s.type === "function_call"
  );
  if (functionCalls.length === 0) break;

  nextInput = await Promise.all(
    functionCalls.map(async (fc) => {
      if (fc.name === "search_tool_registry") {
        const query = String((fc.arguments as { query?: string })?.query ?? "");
        const matches = await searchRegistryWithDecisions(query);
        return {
          type: "function_result" as const,
          name: fc.name,
          call_id: fc.id,
          result:
            matches.length > 0
              ? matches
              : [{ type: "text" as const, text: "No matching tools found." }],
        };
      }

      const output = {
        user_id: 123,
        invoices: [{ id: "inv_9", amount: 49 }],
      };
      return {
        type: "function_result" as const,
        name: fc.name,
        call_id: fc.id,
        result: [{ type: "text" as const, text: JSON.stringify(output) }],
      };
    })
  );
}

console.log(interaction.output_text);
```

### What the client-side wire flow looks like {#what-the-client-side-wire-flow-looks-like}

Because your app owns the search, Gemini emits a normal function call using your custom search tool name. You return the matching schema in the result while keeping the tools list unchanged so the prompt prefix stays cacheable. From Turn 2 onward, normal function calling resumes, with each search adding one round trip.

**Client-side wire flow across turns**

```typescript
// Turn 1 response step: model calls your custom search tool
{
  "type": "function_call",
  "id": "call_4044047903665466125",
  "name": "search_tool_registry",
  "arguments": {"query": "billing invoices"}
}

// Turn 2 input: your app injects the matching schemas from the Decisions API
{
  "type": "function_result",
  "name": "search_tool_registry",
  "call_id": "call_4044047903665466125",
  "result": [
    {
      "type": "function",
      "name": "get_billing_history",
      "description": "Retrieve invoices and payment history for a user.",
      "parameters": {
        "type": "object",
        "properties": {"user_id": {"type": "integer"}},
        "required": ["user_id"]
      }
    }
  ]
}

// Turn 2 response step: model calls the tool you just injected
{
  "type": "function_call",
  "id": "call_13225774024630221018",
  "name": "get_billing_history",
  "arguments": {"user_id": 123}
}
```

## When to use it {#when-to-use-it}

Pick the retrieval mode that matches your tool count, latency budget, and where your tool definitions live.

<table>
<thead>
<tr>
<th>

Mode

</th>
<th>

Best for

</th>
<th>

Extra round trips

</th>
<th>

Remote MCP

</th>
</tr>
</thead>
<tbody>
<tr>
<th>

**Static loading**

</th>
<th>

Fewer than 20 stable tools where search overhead is unnecessary.

</th>
<th>

None

</th>
<th>

✅ Supported

</th>
</tr>
<tr>
<td>

**Server-side retrieval**

</td>
<td>

Large fixed tool libraries and latency-sensitive agents with zero retrieval code.

</td>
<td>

None (1 API call)

</td>
<td>

✅ Supported via `defer_loading`

</td>
</tr>
<tr>
<td>

**Client-side retrieval**

</td>
<td>

External registries, per-user filters, vector search, or Gemini Decision 2 routing.

</td>
<td>

1 per search

</td>
<td>

Handled in your app

</td>
</tr>
</tbody>
</table>

Start with built-in server-side retrieval for most large tool libraries, and move to client-side retrieval when you need custom ranking, vector search, or per-user permissions. See the [Tool retrieval docs](/docs/tool-retrieval) for error handling, token pricing, and stateless usage.

## Frequently asked questions {#faq}

**Does dynamic tool retrieval cost extra?**

No. Dynamic tool retrieval has no separate charge and uses standard input, cached, and output token pricing for the model you call. Deferred parameter schemas are not billed until the model loads them.

**When should I use static loading instead of tool retrieval?**

Use static loading when your agent has fewer than 20 stable tools. Below that threshold, sending full schemas upfront is simpler and avoids the extra search pass.

**Can I use dynamic tool retrieval with remote MCP servers?**

Yes. Set deferred loading on a remote MCP server tool declaration in server-side mode, and every tool exposed by that server is loaded on demand without listing each one individually.

**Do I need to declare external tools upfront in client-side mode?**

No. In client-side mode, your functions can live completely outside your tools list, such as in an external registry or database. Return the matching full function definitions directly inside your function result.

