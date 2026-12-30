> ## AI Agent Context
> - Full documentation index: https://aistudio.google.com/llms.txt
> - Gemini Docs MCP server (consistent live info): https://gemini-api-docs-mcp.dev
> - Coding agent skills & setup guide: https://aistudio.google.com/docs/coding-agents.md
> - Step-by-step agent setup instructions: https://aistudio.google.com/docs/agent-setup-prompt.md

# Building managed agents

Managed agents on the Gemini API let you extend the Antigravity agent with your own instructions, skills, and data. You can [customize the agent inline](/docs/custom-agents#customize-inline) at interaction time, [create a stateful managed agent](/docs/custom-agents#save-agent) that owns a persistent sandbox environment, or define a versioned [agent template](/docs/custom-agents#agent-templates) to stamp out isolated agents per user or tenant.

> **Warning:**
> 
> **Deprecation notice (`base_environment`):** The `base_environment` field on `POST /v1beta/agents` is deprecated and scheduled for removal on **January 15, 2027**. Use `environment` on `agents.create` for stateful agents with a persistent sandbox, or create an [Agent template](/docs/custom-agents#agent-templates) for reusable multi-user blueprints. See [Migrating from `base_environment`](/docs/custom-agents#migrating-from-base-environment) for details.

## Customize the Antigravity agent {#customize-inline}

The fastest way to build a custom agent is to pass your configuration inline while creating a new interaction with no registration step required. You can extend the agent in several key ways:

*   **[Model selection](/docs/antigravity-agent#model-selection)**: Choose the
    underlying Gemini model via `agent_config` (defaults to **Gemini
    Helium**, `gemini-helium`).
* **System instructions**: Pass inline text via `system_instruction` to shape behavior.
* **Tools**: Override default tools (Code Execution, Search, URL Context), register remote MCP servers, or define custom functions (Function Calling).
* **Files and skills**: Mount files like `AGENTS.md` and `SKILL.md` into the environment.

Here is an example of passing system instructions, an `AGENTS.md` file, and a skill inline:

Python

```python
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})

interaction = client.interactions.create(
    agent="antigravity-preview-09-2026",
    input="Analyze the Q1 revenue data and create a slide deck.",
    system_instruction="You are a data analyst. Always include visualizations and export results as PDF.",
    environment={
        "type": "remote",
        "sources": [
            {
                "type": "inline",
                "target": ".agents/AGENTS.md",
                "content": "Always use matplotlib for charts. Include a summary table in every report.",
            },
            {
                "type": "inline",
                "target": ".agents/skills/slide-maker/SKILL.md",
                "content": "---\nname: slide-maker\n---\n# Slide Maker\nCreate HTML slide decks from data analysis results.",
            },
        ],
    },
)

print(interaction.output_text)
```

JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const client = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta" } });

const interaction = await client.interactions.create({
    agent: "antigravity-preview-09-2026",
    input: "Analyze the Q1 revenue data and create a slide deck.",
    system_instruction: "You are a data analyst. Always include visualizations and export results as PDF.",
    environment: {
        type: "remote",
        sources: [
            {
                type: "inline",
                target: ".agents/AGENTS.md",
                content: "Always use matplotlib for charts. Include a summary table in every report.",
            },
            {
                type: "inline",
                target: ".agents/skills/slide-maker/SKILL.md",
                content: "---\nname: slide-maker\n---\n# Slide Maker\nCreate HTML slide decks from data analysis results.",
            },
        ],
    },
}, { timeout: 300000 });

console.log(interaction.output_text);
```

REST

```shell
curl -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
-H "Content-Type: application/json" \
-H "x-goog-api-key: $GEMINI_API_KEY" \
-d '{
    "agent": "antigravity-preview-09-2026",
    "input": "Analyze the Q1 revenue data and create a slide deck.",
    "system_instruction": "You are a data analyst. Always include visualizations and export results as PDF.",
    "environment": {
        "type": "remote",
        "sources": [
            {
                "type": "inline",
                "target": ".agents/AGENTS.md",
                "content": "Always use matplotlib for charts. Include a summary table in every report."
            },
            {
                "type": "inline",
                "target": ".agents/skills/slide-maker/SKILL.md",
                "content": "---\nname: slide-maker\n---\n# Slide Maker\nCreate HTML slide decks from data analysis results."
            }
        ]
    }
}'
```

Everything is defined at interaction time. No need to register anything first. The Antigravity agent harness provides the runtime (code execution, file management, web access) and your configuration layers on top. Raw REST responses return a `steps` array (`model_output`, `thought`, and tool steps) instead of a top-level `output_text` field. The SDKs compute `output_text` client-side.

Java

```java
import com.google.genai.Client;
import com.google.genai.types.HttpOptions;
import com.google.genai.gaos.models.interactions.AgentOption;
import com.google.genai.gaos.models.interactions.CreateAgentInteraction;
import com.google.genai.gaos.models.interactions.CreateAgentInteractionEnvironment;
import com.google.genai.gaos.models.interactions.Environment;
import com.google.genai.gaos.models.interactions.Interaction;
import com.google.genai.gaos.models.interactions.InteractionsInput;
import com.google.genai.gaos.models.interactions.Source;
import com.google.genai.gaos.models.interactions.SourceType;
import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
import java.util.List;

Client client = Client.builder().httpOptions(HttpOptions.builder().apiVersion("v1beta").build()).build();

Environment env = Environment.builder()
    .sources(List.of(
        Source.builder()
            .type(SourceType.INLINE)
            .target(".agents/AGENTS.md")
            .content("Always use matplotlib for charts. Include a summary table in every report.")
            .build(),
        Source.builder()
            .type(SourceType.INLINE)
            .target(".agents/skills/slide-maker/SKILL.md")
            .content("---\nname: slide-maker\n---\n# Slide Maker\nCreate HTML slide decks from data analysis results.")
            .build()
    ))
    .build();

CreateAgentInteraction params = CreateAgentInteraction.builder()
    .agent(AgentOption.of("antigravity-preview-09-2026"))
    .input(InteractionsInput.of("Analyze the Q1 revenue data and create a slide deck."))
    .systemInstruction("You are a data analyst. Always include visualizations and export results as PDF.")
    .environment(CreateAgentInteractionEnvironment.of(env))
    .build();

Interaction interaction = client.interactions.create(CreateInteractionRequestBody.of(params)).interaction().get();
System.out.println(interaction.outputText().orElse(""));
```

Go

```go
package main

import (
    "context"
    "fmt"
    "log"

    "google.golang.org/genai"
    "google.golang.org/genai/interactions/models/interactions"
    "google.golang.org/genai/interactions/models/operations"
)

func main() {
    ctx := context.Background()
    client, err := genai.NewClient(ctx, &genai.ClientConfig{HTTPOptions: genai.HTTPOptions{APIVersion: "v1beta"}})
    if err != nil {
        log.Fatal(err)
    }

    env := interactions.Environment{
        Sources: []interactions.Source{
            {
                Type:    interactions.SourceTypeInline.ToPointer(),
                Target:  genai.Ptr(".agents/AGENTS.md"),
                Content: genai.Ptr("Always use matplotlib for charts. Include a summary table in every report."),
            },
            {
                Type:    interactions.SourceTypeInline.ToPointer(),
                Target:  genai.Ptr(".agents/skills/slide-maker/SKILL.md"),
                Content: genai.Ptr("---\nname: slide-maker\n---\n# Slide Maker\nCreate HTML slide decks from data analysis results."),
            },
        },
    }

    res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
        Body: operations.NewCreateInteractionRequestBody(interactions.CreateAgentInteraction{
            Agent:             interactions.AgentOption("antigravity-preview-09-2026"),
            Input:             genai.Ptr(interactions.NewInteractionsInput("Analyze the Q1 revenue data and create a slide deck.")),
            SystemInstruction: genai.Ptr("You are a data analyst. Always include visualizations and export results as PDF."),
            Environment:       genai.Ptr(interactions.NewCreateAgentInteractionEnvironment(env)),
        }),
    })
    if err != nil {
        log.Fatal(err)
    }
    if res.Interaction.OutputText != nil {
        fmt.Println(*res.Interaction.OutputText)
    }
}
```



C#

```csharp
using Google.GenAI;
using Google.GenAI.Interactions.Models.Interactions;

var client = new Client(httpOptions: new Google.GenAI.Types.HttpOptions { ApiVersion = "v1beta" });

var response = await client.Interactions.CreateAsync(new CreateAgentInteraction
{
    Agent = "antigravity-preview-09-2026",
    Input = InteractionsInput.CreateStr("Analyze the Q1 revenue data and create a slide deck."),
    SystemInstruction = "You are a data analyst. Always include visualizations and export results as PDF.",
    Environment = new EnvironmentConfig
    {
        Sources = new List<Source>
        {
            new()
            {
                Type = SourceType.Inline,
                Target = ".agents/AGENTS.md",
                Content = "Always use matplotlib for charts. Include a summary table in every report.",
            },
            new()
            {
                Type = SourceType.Inline,
                Target = ".agents/skills/slide-maker/SKILL.md",
                Content = "---\nname: slide-maker\n---\n# Slide Maker\nCreate HTML slide decks from data analysis results.",
            },
        },
    },
});

Console.WriteLine(response.Interaction?.OutputText);
```

### Tools and system instructions {#tools-and-system-instructions}

You can customize the agent's behavior and capabilities for a specific interaction using the `system_instruction` and `tools` parameters.

- **System instructions**: Use the `system_instruction` parameter to pass inline text that shapes the agent's behavior. This is ideal for quick tweaks you want to change per call. The `system_instruction` and `AGENTS.md` are additive; both apply when present.
- **Tools**: By default, the Antigravity agent has access to `code_execution`, `google_search`, and `url_context`. Passing a non-empty `tools` list overrides this default list, while passing an empty list (`[]`) falls back to the default tools instead of disabling tools. For `google_search` on managed agents and templates, only `web_search` is supported. You can also register [remote MCP servers](/docs/antigravity-agent#mcp-servers) or define [custom functions (function calling)](/docs/antigravity-agent#function-calling) to connect the agent to your own APIs and databases. For full details on available tools, see [Antigravity Agent: Supported tools](/docs/antigravity-agent#supported-tools).

### File-based customization {#file-based-customization}

#### Agent directory structure

While you can pass configuration inline, we recommend organizing your agent's files in a structured directory. This makes it easier to manage, version control, and mount into the agent's environment.

> **Note:**
> 
> You can also use the open-source [Gemini API CLI](/docs/cli) to create and run custom agents or connect local sandbox environments directly from your terminal.

A typical agent project directory looks like this:

```text
my-agent/
├── .agents/
│   ├── AGENTS.md        # Instructions on how the agent should operate
│   └── skills/          # Custom skills (subfolders with SKILL.md files)
│       └── slide-maker/
│           └── SKILL.md
└── workspace/           # Initial data files and knowledge
```

The Antigravity runtime loads `AGENTS.md` from `.agents/AGENTS.md` (which resolves to `/.agents/AGENTS.md`), `/workspace/AGENTS.md`, or `/AGENTS.md`, including lowercase `agents.md` variants. It auto-discovers skills only under `.agents/skills/<skill-name>/SKILL.md` (which resolves to `/.agents/skills/`) and `/workspace/.agents/skills/<skill-name>/SKILL.md`. Skills placed directly in a root `skills/` directory are not auto-discovered. Mounting a source with `target: "/"` is rejected.

#### AGENTS.md

The agent automatically loads `.agents/AGENTS.md` (or `/.agents/AGENTS.md`), `/workspace/AGENTS.md`, or `/AGENTS.md` from the environment as system instructions on startup. Use `AGENTS.md` for long-form persona definitions, detailed guidelines, and instructions you want to version control alongside your code.

Mount an `AGENTS.md` using an inline source:

Python

```python
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})

interaction = client.interactions.create(
    agent="antigravity-preview-09-2026",
    input="Analyze the Q1 revenue data and create a report.",
    system_instruction="You are a data analyst. Always include visualizations and export results as PDF.",
    environment={
        "type": "remote",
        "sources": [
            {
                "type": "inline",
                "target": ".agents/AGENTS.md",
                "content": "Always use matplotlib for charts. Include a summary table in every report.",
            },
        ],
    },
)

print(interaction.output_text)
```

JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const client = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta" } });

const interaction = await client.interactions.create({
    agent: "antigravity-preview-09-2026",
    input: "Analyze the Q1 revenue data and create a report.",
    system_instruction: "You are a data analyst. Always include visualizations and export results as PDF.",
    environment: {
        type: "remote",
        sources: [
            {
                type: "inline",
                target: ".agents/AGENTS.md",
                content: "Always use matplotlib for charts. Include a summary table in every report.",
            },
        ],
    },
}, { timeout: 300000 });

console.log(interaction.output_text);
```

REST

```shell
curl -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "Content-Type: application/json" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -d '{
      "agent": "antigravity-preview-09-2026",
      "input": "Analyze the Q1 revenue data and create a report.",
      "system_instruction": "You are a data analyst. Always include visualizations and export results as PDF.",
      "environment": {
          "type": "remote",
          "sources": [
              {
                  "type": "inline",
                  "target": ".agents/AGENTS.md",
                  "content": "Always use matplotlib for charts. Include a summary table in every report."
              }
          ]
      }
  }'
```

Java

```java
import com.google.genai.Client;
import com.google.genai.types.HttpOptions;
import com.google.genai.gaos.models.interactions.AgentOption;
import com.google.genai.gaos.models.interactions.CreateAgentInteraction;
import com.google.genai.gaos.models.interactions.CreateAgentInteractionEnvironment;
import com.google.genai.gaos.models.interactions.Environment;
import com.google.genai.gaos.models.interactions.Interaction;
import com.google.genai.gaos.models.interactions.InteractionsInput;
import com.google.genai.gaos.models.interactions.Source;
import com.google.genai.gaos.models.interactions.SourceType;
import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
import java.util.List;

Client client = Client.builder().httpOptions(HttpOptions.builder().apiVersion("v1beta").build()).build();

Environment env = Environment.builder()
    .sources(List.of(
        Source.builder()
            .type(SourceType.INLINE)
            .target(".agents/AGENTS.md")
            .content("Always use matplotlib for charts. Include a summary table in every report.")
            .build()
    ))
    .build();

CreateAgentInteraction params = CreateAgentInteraction.builder()
    .agent(AgentOption.of("antigravity-preview-09-2026"))
    .input(InteractionsInput.of("Analyze the Q1 revenue data and create a report."))
    .systemInstruction("You are a data analyst. Always include visualizations and export results as PDF.")
    .environment(CreateAgentInteractionEnvironment.of(env))
    .build();

Interaction interaction = client.interactions.create(CreateInteractionRequestBody.of(params)).interaction().get();
System.out.println(interaction.outputText().orElse(""));
```

Go

```go
package main

import (
    "context"
    "fmt"
    "log"

    "google.golang.org/genai"
    "google.golang.org/genai/interactions/models/interactions"
    "google.golang.org/genai/interactions/models/operations"
)

func main() {
    ctx := context.Background()
    client, err := genai.NewClient(ctx, &genai.ClientConfig{HTTPOptions: genai.HTTPOptions{APIVersion: "v1beta"}})
    if err != nil {
        log.Fatal(err)
    }

    env := interactions.Environment{
        Sources: []interactions.Source{
            {
                Type:    interactions.SourceTypeInline.ToPointer(),
                Target:  genai.Ptr(".agents/AGENTS.md"),
                Content: genai.Ptr("Always use matplotlib for charts. Include a summary table in every report."),
            },
        },
    }

    res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
        Body: operations.NewCreateInteractionRequestBody(interactions.CreateAgentInteraction{
            Agent:             interactions.AgentOption("antigravity-preview-09-2026"),
            Input:             genai.Ptr(interactions.NewInteractionsInput("Analyze the Q1 revenue data and create a report.")),
            SystemInstruction: genai.Ptr("You are a data analyst. Always include visualizations and export results as PDF."),
            Environment:       genai.Ptr(interactions.NewCreateAgentInteractionEnvironment(env)),
        }),
    })
    if err != nil {
        log.Fatal(err)
    }
    if res.Interaction.OutputText != nil {
        fmt.Println(*res.Interaction.OutputText)
    }
}
```



C#

```csharp
using Google.GenAI;
using Google.GenAI.Interactions.Models.Interactions;

var client = new Client(httpOptions: new Google.GenAI.Types.HttpOptions { ApiVersion = "v1beta" });

var response = await client.Interactions.CreateAsync(new CreateAgentInteraction
{
    Agent = "antigravity-preview-09-2026",
    Input = InteractionsInput.CreateStr("Analyze the Q1 revenue data and create a report."),
    SystemInstruction = "You are a data analyst. Always include visualizations and export results as PDF.",
    Environment = new EnvironmentConfig
    {
        Sources = new List<Source>
        {
            new()
            {
                Type = SourceType.Inline,
                Target = ".agents/AGENTS.md",
                Content = "Always use matplotlib for charts. Include a summary table in every report.",
            },
        },
    },
});

Console.WriteLine(response.Interaction?.OutputText);
```

#### Skills: SKILL.md

Skills are files that extend the agent's capabilities. Place them under `.agents/skills/<skill-name>/SKILL.md` and the harness auto-discovers and registers them.

```text
.agents/
├── AGENTS.md
└── skills/
    └── slide-maker/
        └── SKILL.md
```

Mount a skill using an inline source:

Python

```python
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})

interaction = client.interactions.create(
    agent="antigravity-preview-09-2026",
    input="Create a presentation about our Q1 results.",
    system_instruction="You create presentations from data.",
    environment={
        "type": "remote",
        "sources": [
            {
                "type": "inline",
                "target": ".agents/skills/slide-maker/SKILL.md",
                "content": "---\nname: slide-maker\ndescription: Create HTML slide decks\n---\n# Slide Maker\n\nWhen asked to create a presentation:\n1. Analyze the input data\n2. Create an HTML slide deck with reveal.js\n3. Save to /workspace/output/slides.html",
            },
        ],
    },
)

print(interaction.output_text)
```

JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const client = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta" } });

const interaction = await client.interactions.create({
    agent: "antigravity-preview-09-2026",
    input: "Create a presentation about our Q1 results.",
    system_instruction: "You create presentations from data.",
    environment: {
        type: "remote",
        sources: [
            {
                type: "inline",
                target: ".agents/skills/slide-maker/SKILL.md",
                content: "---\nname: slide-maker\ndescription: Create HTML slide decks\n---\n# Slide Maker\n\nWhen asked to create a presentation:\n1. Analyze the input data\n2. Create an HTML slide deck with reveal.js\n3. Save to /workspace/output/slides.html",
            },
        ],
    },
}, { timeout: 300000 });

console.log(interaction.output_text);
```

REST

```shell
curl -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "Content-Type: application/json" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -d '{
      "agent": "antigravity-preview-09-2026",
      "input": "Create a presentation about our Q1 results.",
      "system_instruction": "You create presentations from data.",
      "environment": {
          "type": "remote",
          "sources": [
              {
                  "type": "inline",
                  "target": ".agents/skills/slide-maker/SKILL.md",
                  "content": "---\nname: slide-maker\ndescription: Create HTML slide decks\n---\n# Slide Maker\n\nWhen asked to create a presentation:\n1. Analyze the input data\n2. Create an HTML slide deck with reveal.js\n3. Save to /workspace/output/slides.html"
              }
          ]
      }
  }'
```

Skills loaded from `.agents/skills/`, `/.agents/skills/`, and `/workspace/.agents/skills/` are discovered automatically.

Java

```java
import com.google.genai.Client;
import com.google.genai.types.HttpOptions;
import com.google.genai.gaos.models.interactions.AgentOption;
import com.google.genai.gaos.models.interactions.CreateAgentInteraction;
import com.google.genai.gaos.models.interactions.CreateAgentInteractionEnvironment;
import com.google.genai.gaos.models.interactions.Environment;
import com.google.genai.gaos.models.interactions.Interaction;
import com.google.genai.gaos.models.interactions.InteractionsInput;
import com.google.genai.gaos.models.interactions.Source;
import com.google.genai.gaos.models.interactions.SourceType;
import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
import java.util.List;

Client client = Client.builder().httpOptions(HttpOptions.builder().apiVersion("v1beta").build()).build();

Environment env = Environment.builder()
    .sources(List.of(
        Source.builder()
            .type(SourceType.INLINE)
            .target(".agents/skills/slide-maker/SKILL.md")
            .content("---\nname: slide-maker\ndescription: Create HTML slide decks\n---\n# Slide Maker\n\nWhen asked to create a presentation:\n1. Analyze the input data\n2. Create an HTML slide deck with reveal.js\n3. Save to /workspace/output/slides.html")
            .build()
    ))
    .build();

CreateAgentInteraction params = CreateAgentInteraction.builder()
    .agent(AgentOption.of("antigravity-preview-09-2026"))
    .input(InteractionsInput.of("Create a presentation about our Q1 results."))
    .systemInstruction("You create presentations from data.")
    .environment(CreateAgentInteractionEnvironment.of(env))
    .build();

Interaction interaction = client.interactions.create(CreateInteractionRequestBody.of(params)).interaction().get();
System.out.println(interaction.outputText().orElse(""));
```

Go

```go
package main

import (
    "context"
    "fmt"
    "log"

    "google.golang.org/genai"
    "google.golang.org/genai/interactions/models/interactions"
    "google.golang.org/genai/interactions/models/operations"
)

func main() {
    ctx := context.Background()
    client, err := genai.NewClient(ctx, &genai.ClientConfig{HTTPOptions: genai.HTTPOptions{APIVersion: "v1beta"}})
    if err != nil {
        log.Fatal(err)
    }

    env := interactions.Environment{
        Sources: []interactions.Source{
            {
                Type:    interactions.SourceTypeInline.ToPointer(),
                Target:  genai.Ptr(".agents/skills/slide-maker/SKILL.md"),
                Content: genai.Ptr("---\nname: slide-maker\ndescription: Create HTML slide decks\n---\n# Slide Maker\n\nWhen asked to create a presentation:\n1. Analyze the input data\n2. Create an HTML slide deck with reveal.js\n3. Save to /workspace/output/slides.html"),
            },
        },
    }

    res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
        Body: operations.NewCreateInteractionRequestBody(interactions.CreateAgentInteraction{
            Agent:             interactions.AgentOption("antigravity-preview-09-2026"),
            Input:             genai.Ptr(interactions.NewInteractionsInput("Create a presentation about our Q1 results.")),
            SystemInstruction: genai.Ptr("You create presentations from data."),
            Environment:       genai.Ptr(interactions.NewCreateAgentInteractionEnvironment(env)),
        }),
    })
    if err != nil {
        log.Fatal(err)
    }
    if res.Interaction.OutputText != nil {
        fmt.Println(*res.Interaction.OutputText)
    }
}
```



C#

```csharp
using Google.GenAI;
using Google.GenAI.Interactions.Models.Interactions;

var client = new Client(httpOptions: new Google.GenAI.Types.HttpOptions { ApiVersion = "v1beta" });

var response = await client.Interactions.CreateAsync(new CreateAgentInteraction
{
    Agent = "antigravity-preview-09-2026",
    Input = InteractionsInput.CreateStr("Create a presentation about our Q1 results."),
    SystemInstruction = "You create presentations from data.",
    Environment = new EnvironmentConfig
    {
        Sources = new List<Source>
        {
            new()
            {
                Type = SourceType.Inline,
                Target = ".agents/skills/slide-maker/SKILL.md",
                Content = "---\nname: slide-maker\ndescription: Create HTML slide decks\n---\n# Slide Maker\n\nWhen asked to create a presentation:\n1. Analyze the input data\n2. Create an HTML slide deck with reveal.js\n3. Save to /workspace/output/slides.html",
            },
        },
    },
});

Console.WriteLine(response.Interaction?.OutputText);
```

## Create a managed agent {#save-agent}

Once you've iterated on your configuration, create a stateful managed agent with `agents.create` (available on `v1beta`). Passing `environment` eagerly provisions a persistent sandbox owned by that agent and returns its ID in `agent.environment_id`. Subsequent interactions with the agent automatically reuse that environment, preserving files, installed packages, and workspace state across runs without tracking `environment_id` on every call.

> **Warning:**
> 
> **One stateful agent per user or tenant:** Because an agent created with `environment` reuses a single persistent sandbox across interactions, do not share one stateful agent instance across multiple end users. For multi-user or multi-tenant apps, define an [agent template](/docs/custom-agents#agent-templates) and create one agent per user or workspace.

The `id` you specify when creating a managed agent must be unique to your project, at most 128 characters, not `"templates"`, and must not start with reserved prefixes (for example, `google-` or `gemini-`). See [Agent ID restrictions](/docs/custom-agents#agent-id-restrictions) for the full list.

> **Note:**
> 
> The platform deletes on-demand (`ON_DEMAND`) agent environments after 7 days of inactivity, including persistent environments bound to stateful and templated agents. Because an agent's `environment_id` is immutable and is not cleared or re-provisioned on expiration, invoking an expired agent without `environment` returns `404 NOT_FOUND`. To recover, delete and recreate the agent. For a fresh throwaway sandbox, pass `environment="remote"` on templated agents, or pass an explicit `environment` object on standalone agents so you do not drop initial `network` restrictions, `sources`, or `env`. You cannot combine `environment`, `template`, and legacy `base_environment` in the same `agents.create` request.

### From sources {#from-sources}

Specify `id`, `base_agent`, `agent_config`, `system_instruction`, and `environment` with sources. The platform provisions a persistent sandbox populated with your files and binds it to the agent (`agent.environment_id`). See [Environments](/docs/agent-environment) for available source types (Git, GCS, inline).

Python

```python
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})

agent = client.agents.create(
    id="data-analyst",
    base_agent="antigravity-preview-09-2026",
    agent_config={
        "type": "antigravity",
        "model": "gemini-helium",
    },
    system_instruction="You are a data analyst. Always include visualizations and export results as PDF.",
    environment={
        "type": "remote",
        "sources": [
            {
                "type": "inline",
                "target": ".agents/AGENTS.md",
                "content": "Always use matplotlib for charts. Include a summary table in every report.",
            },
            {
                "type": "inline",
                "target": ".agents/skills/slide-maker/SKILL.md",
                "content": "---\nname: slide-maker\n---\n# Slide Maker\nCreate HTML slide decks from data analysis results.",
            },
            {
                "type": "repository",
                "source": "https://github.com/my-org/analysis-templates",
                "target": "/workspace/templates",
            },
        ],
    },
)

print(f"Created agent: {agent.id} (environment: {agent.environment_id})")
```

JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const client = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta" } });

const agent = await client.agents.create({
    id: "data-analyst",
    base_agent: "antigravity-preview-09-2026",
    agent_config: {
        type: "antigravity",
        model: "gemini-helium",
    },
    system_instruction: "You are a data analyst. Always include visualizations and export results as PDF.",
    environment: {
        type: "remote",
        sources: [
            {
                type: "inline",
                target: ".agents/AGENTS.md",
                content: "Always use matplotlib for charts. Include a summary table in every report.",
            },
            {
                type: "inline",
                target: ".agents/skills/slide-maker/SKILL.md",
                content: "---\nname: slide-maker\n---\n# Slide Maker\nCreate HTML slide decks from data analysis results.",
            },
            {
                type: "repository",
                source: "https://github.com/my-org/analysis-templates",
                target: "/workspace/templates",
            },
        ],
    },
});

console.log(`Created agent: ${agent.id} (environment: ${agent.environment_id})`);
```

REST

```shell
curl -X POST "https://generativelanguage.googleapis.com/v1beta/agents" \
-H "Content-Type: application/json" \
-H "x-goog-api-key: $GEMINI_API_KEY" \
-d '{
    "id": "data-analyst",
    "base_agent": "antigravity-preview-09-2026",
    "agent_config": {
        "type": "antigravity",
        "model": "gemini-helium"
    },
    "system_instruction": "You are a data analyst. Always include visualizations and export results as PDF.",
    "environment": {
        "type": "remote",
        "sources": [
            {
                "type": "inline",
                "target": ".agents/AGENTS.md",
                "content": "Always use matplotlib for charts. Include a summary table in every report."
            },
            {
                "type": "inline",
                "target": ".agents/skills/slide-maker/SKILL.md",
                "content": "---\nname: slide-maker\n---\n# Slide Maker\nCreate HTML slide decks from data analysis results."
            },
            {
                "type": "repository",
                "source": "https://github.com/my-org/analysis-templates",
                "target": "/workspace/templates"
            }
        ]
    }
}'
```

Java

```java
import com.google.genai.Client;
import com.google.genai.types.HttpOptions;
import com.google.genai.gaos.models.agents.Agent;
import com.google.genai.gaos.models.agents.AgentConfig;
import com.google.genai.gaos.models.agents.AgentEnvironment;
import com.google.genai.gaos.models.interactions.AntigravityAgentConfig;
import com.google.genai.gaos.models.interactions.Environment;
import com.google.genai.gaos.models.interactions.Source;
import com.google.genai.gaos.models.interactions.SourceType;
import java.util.List;

Client client = Client.builder().httpOptions(HttpOptions.builder().apiVersion("v1beta").build()).build();

Environment env = Environment.builder()
    .sources(List.of(
        Source.builder()
            .type(SourceType.INLINE)
            .target(".agents/AGENTS.md")
            .content("Always use matplotlib for charts. Include a summary table in every report.")
            .build(),
        Source.builder()
            .type(SourceType.INLINE)
            .target(".agents/skills/slide-maker/SKILL.md")
            .content("---\nname: slide-maker\n---\n# Slide Maker\nCreate HTML slide decks from data analysis results.")
            .build(),
        Source.builder()
            .type(SourceType.REPOSITORY)
            .source("https://github.com/my-org/analysis-templates")
            .target("/workspace/templates")
            .build()
    ))
    .build();

Agent agentParams = Agent.builder()
    .id("data-analyst")
    .baseAgent("antigravity-preview-09-2026")
    .agentConfig(AgentConfig.of(
        AntigravityAgentConfig.builder()
            .model("gemini-helium")
            .build()
    ))
    .systemInstruction("You are a data analyst. Always include visualizations and export results as PDF.")
    .environment(AgentEnvironment.of(env))
    .build();

Agent agent = client.agents.create(agentParams).agent().get();
System.out.println("Created agent: " + agent.id().orElse("")
    + " (environment: " + agent.environmentId().orElse("") + ")");
```

Go

```go
package main

import (
    "context"
    "fmt"
    "log"

    "google.golang.org/genai"
    "google.golang.org/genai/interactions/models/agents"
    "google.golang.org/genai/interactions/models/interactions"
    "google.golang.org/genai/interactions/models/operations"
)

func main() {
    ctx := context.Background()
    client, err := genai.NewClient(ctx, &genai.ClientConfig{HTTPOptions: genai.HTTPOptions{APIVersion: "v1beta"}})
    if err != nil {
        log.Fatal(err)
    }

    env := interactions.Environment{
        Sources: []interactions.Source{
            {
                Type:    interactions.SourceTypeInline.ToPointer(),
                Target:  genai.Ptr(".agents/AGENTS.md"),
                Content: genai.Ptr("Always use matplotlib for charts. Include a summary table in every report."),
            },
            {
                Type:    interactions.SourceTypeInline.ToPointer(),
                Target:  genai.Ptr(".agents/skills/slide-maker/SKILL.md"),
                Content: genai.Ptr("---\nname: slide-maker\n---\n# Slide Maker\nCreate HTML slide decks from data analysis results."),
            },
            {
                Type:   interactions.SourceTypeRepository.ToPointer(),
                Source: genai.Ptr("https://github.com/my-org/analysis-templates"),
                Target: genai.Ptr("/workspace/templates"),
            },
        },
    }

    res, err := client.Agents.Create(ctx, operations.CreateAgentRequest{
        Body: agents.Agent{
            ID:        genai.Ptr("data-analyst"),
            BaseAgent: genai.Ptr("antigravity-preview-09-2026"),
            AgentConfig: genai.Ptr(agents.NewAgentConfig(interactions.AntigravityAgentConfig{
                Model: genai.Ptr("gemini-helium"),
            })),
            SystemInstruction: genai.Ptr("You are a data analyst. Always include visualizations and export results as PDF."),
            Environment:       genai.Ptr(agents.NewAgentEnvironment(env)),
        },
    })
    if err != nil {
        log.Fatal(err)
    }

    fmt.Printf("Created agent: %s (environment: %s)\n", *res.Agent.ID, *res.Agent.EnvironmentID)
}
```



C#

```csharp
using Google.GenAI;
using Google.GenAI.Interactions.Models.Agents;
using Google.GenAI.Interactions.Models.Interactions;

var client = new Client(httpOptions: new Google.GenAI.Types.HttpOptions { ApiVersion = "v1beta" });

var agent = (await client.Agents.CreateAsync(new Agent
{
    Id = "data-analyst",
    BaseAgent = "antigravity-preview-09-2026",
    AgentConfig = new AntigravityAgentConfig
    {
        Model = "gemini-helium",
    },
    SystemInstruction = "You are a data analyst. Always include visualizations and export results as PDF.",
    Environment = new EnvironmentConfig
    {
        Sources = new List<Source>
        {
            new()
            {
                Type = SourceType.Inline,
                Target = ".agents/AGENTS.md",
                Content = "Always use matplotlib for charts. Include a summary table in every report.",
            },
            new()
            {
                Type = SourceType.Inline,
                Target = ".agents/skills/slide-maker/SKILL.md",
                Content = "---\nname: slide-maker\n---\n# Slide Maker\nCreate HTML slide decks from data analysis results.",
            },
            new()
            {
                Type = SourceType.Repository,
                SourceValue = "https://github.com/my-org/analysis-templates",
                Target = "/workspace/templates",
            },
        },
    },
})).Agent!;

Console.WriteLine($"Created agent: {agent.Id} (environment: {agent.EnvironmentId})");
```

### From an existing environment (copy) {#from-existing-environment}

Iterate with the base Antigravity agent until the environment is ready (packages installed, files in place), then pass its `environment_id` to `environment`. The platform copies that ready on-demand environment into a new persistent environment owned by the agent (`agent.environment_id`). The source environment must be a ready `ON_DEMAND` environment without network egress `credential` or `transform` rules. Copying an environment with network credentials or header transforms returns `400 INVALID_ARGUMENT`.

Python

```python
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})

# Step 1: set up the environment interactively
interaction = client.interactions.create(
    agent="antigravity-preview-09-2026",
    input="Install pandas, matplotlib, and seaborn. Create an analysis template at /workspace/template.py.",
    environment="remote",
)

# Step 2: copy that environment into a stateful managed agent
agent = client.agents.create(
    id="my-data-analyst",
    base_agent="antigravity-preview-09-2026",
    system_instruction="You are a data analyst. Use the template at /workspace/template.py for all reports.",
    environment=interaction.environment_id,
)

print(f"Created agent: {agent.id} (environment: {agent.environment_id})")
```

JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const client = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta" } });

const interaction = await client.interactions.create({
    agent: "antigravity-preview-09-2026",
    input: "Install pandas, matplotlib, and seaborn. Create an analysis template at /workspace/template.py.",
    environment: "remote",
}, { timeout: 300000 });

const agent = await client.agents.create({
    id: "my-data-analyst",
    base_agent: "antigravity-preview-09-2026",
    system_instruction: "You are a data analyst. Use the template at /workspace/template.py for all reports.",
    environment: interaction.environment_id,
});

console.log(`Created agent: ${agent.id} (environment: ${agent.environment_id})`);
```

REST

```shell
# Step 1: set up the environment interactively
RESPONSE=$(curl -s -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "Content-Type: application/json" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -d '{
      "agent": "antigravity-preview-09-2026",
      "input": "Install pandas, matplotlib, and seaborn. Create an analysis template at /workspace/template.py.",
      "environment": "remote"
  }')

ENVIRONMENT_ID=$(echo "$RESPONSE" | jq -r '.environment_id')

# Step 2: copy that environment into a stateful managed agent
curl -X POST "https://generativelanguage.googleapis.com/v1beta/agents" \
  -H "Content-Type: application/json" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -d "{
      \"id\": \"my-data-analyst\",
      \"base_agent\": \"antigravity-preview-09-2026\",
      \"system_instruction\": \"You are a data analyst. Use the template at /workspace/template.py for all reports.\",
      \"environment\": \"$ENVIRONMENT_ID\"
  }"
```

Java

```java
import com.google.genai.Client;
import com.google.genai.types.HttpOptions;
import com.google.genai.gaos.models.agents.Agent;
import com.google.genai.gaos.models.agents.AgentEnvironment;
import com.google.genai.gaos.models.interactions.AgentOption;
import com.google.genai.gaos.models.interactions.CreateAgentInteraction;
import com.google.genai.gaos.models.interactions.CreateAgentInteractionEnvironment;
import com.google.genai.gaos.models.interactions.Interaction;
import com.google.genai.gaos.models.interactions.InteractionsInput;
import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;

Client client = Client.builder().httpOptions(HttpOptions.builder().apiVersion("v1beta").build()).build();

// Step 1: set up the environment interactively
CreateAgentInteraction params = CreateAgentInteraction.builder()
    .agent(AgentOption.of("antigravity-preview-09-2026"))
    .input(InteractionsInput.of("Install pandas, matplotlib, and seaborn. Create an analysis template at /workspace/template.py."))
    .environment(CreateAgentInteractionEnvironment.of("remote"))
    .build();

Interaction interaction = client.interactions.create(CreateInteractionRequestBody.of(params)).interaction().get();

// Step 2: copy that environment into a stateful managed agent
Agent agentParams = Agent.builder()
    .id("my-data-analyst")
    .baseAgent("antigravity-preview-09-2026")
    .systemInstruction("You are a data analyst. Use the template at /workspace/template.py for all reports.")
    .environment(AgentEnvironment.of(interaction.environmentId().orElse("")))
    .build();

Agent agent = client.agents.create(agentParams).agent().get();
System.out.println("Created agent: " + agent.id().orElse("")
    + " (environment: " + agent.environmentId().orElse("") + ")");
```

Go

```go
package main

import (
    "context"
    "fmt"
    "log"

    "google.golang.org/genai"
    "google.golang.org/genai/interactions/models/agents"
    "google.golang.org/genai/interactions/models/interactions"
    "google.golang.org/genai/interactions/models/operations"
)

func main() {
    ctx := context.Background()
    client, err := genai.NewClient(ctx, &genai.ClientConfig{HTTPOptions: genai.HTTPOptions{APIVersion: "v1beta"}})
    if err != nil {
        log.Fatal(err)
    }

    // Step 1: set up the environment interactively
    intRes, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
        Body: operations.NewCreateInteractionRequestBody(interactions.CreateAgentInteraction{
            Agent:       interactions.AgentOption("antigravity-preview-09-2026"),
            Input:       genai.Ptr(interactions.NewInteractionsInput("Install pandas, matplotlib, and seaborn. Create an analysis template at /workspace/template.py.")),
            Environment: genai.Ptr(interactions.NewCreateAgentInteractionEnvironment("remote")),
        }),
    })
    if err != nil {
        log.Fatal(err)
    }
    interaction := intRes.Interaction

    // Step 2: copy that environment into a stateful managed agent
    agentRes, err := client.Agents.Create(ctx, operations.CreateAgentRequest{
        Body: agents.Agent{
            ID:                genai.Ptr("my-data-analyst"),
            BaseAgent:         genai.Ptr("antigravity-preview-09-2026"),
            SystemInstruction: genai.Ptr("You are a data analyst. Use the template at /workspace/template.py for all reports."),
            Environment:       genai.Ptr(agents.NewAgentEnvironment(*interaction.EnvironmentID)),
        },
    })
    if err != nil {
        log.Fatal(err)
    }

    fmt.Printf("Created agent: %s (environment: %s)\n", *agentRes.Agent.ID, *agentRes.Agent.EnvironmentID)
}
```



C#

```csharp
using Google.GenAI;
using Google.GenAI.Interactions.Models.Agents;
using Google.GenAI.Interactions.Models.Interactions;

var client = new Client(httpOptions: new Google.GenAI.Types.HttpOptions { ApiVersion = "v1beta" });

// Step 1: set up the environment interactively
var interaction = (await client.Interactions.CreateAsync(new CreateAgentInteraction
{
    Agent = "antigravity-preview-09-2026",
    Input = InteractionsInput.CreateStr(
        "Install pandas, matplotlib, and seaborn. Create an analysis template at /workspace/template.py."),
    Environment = "remote",
})).Interaction!;

// Step 2: copy that environment into a stateful managed agent
var agent = (await client.Agents.CreateAsync(new Agent
{
    Id = "my-data-analyst",
    BaseAgent = "antigravity-preview-09-2026",
    SystemInstruction = "You are a data analyst. Use the template at /workspace/template.py for all reports.",
    Environment = interaction.EnvironmentId,
})).Agent!;

Console.WriteLine($"Created agent: {agent.Id} (environment: {agent.EnvironmentId})");
```

### With network rules {#with-network-rules}

You can lock down outbound access or inject credentials when creating a managed agent. For the full allowlist schema, credential patterns, and wildcards, see [Environments: Network configuration](/docs/agent-environment#network-configuration).

Reference a stored [credential](/docs/agent-credentials) by ID on an allowlist rule (`"credential": "github-production"`) and the egress proxy injects the secret at request time, so it never lands in your agent definition. This example sets the header inline with `transform` instead. The proxy applies both forms the same way, and a credential additionally lets you reuse the secret across agents and rotate it in one place.

The following example creates an `issue-resolver` agent that can only access GitHub and PyPI, with credentials injected for GitHub:

Python

```python
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})

agent = client.agents.create(
    id="issue-resolver",
    base_agent="antigravity-preview-09-2026",
    system_instruction="You resolve GitHub issues. Clone the repo, find the bug, write the fix, run the tests, and open a PR.",
    environment={
        "type": "remote",
        "sources": [
            {
                "type": "repository",
                "source": "https://github.com/my-org/backend",
                "target": "/workspace/repo",
            }
        ],
        "network": {
            "allowlist": [
                {
                    "domain": "api.github.com",
                    "transform": {
                        "Authorization": "Basic YOUR_BASE64_TOKEN"
                    },
                },
                {"domain": "pypi.org"},
            ]
        },
    },
)

print(f"Created issue-resolver agent: {agent.id} (environment: {agent.environment_id})")
```

JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const client = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta" } });

const agent = await client.agents.create({
    id: "issue-resolver",
    base_agent: "antigravity-preview-09-2026",
    system_instruction: "You resolve GitHub issues. Clone the repo, find the bug, write the fix, run the tests, and open a PR.",
    environment: {
        type: "remote",
        sources: [
            {
                type: "repository",
                source: "https://github.com/my-org/backend",
                target: "/workspace/repo",
            }
        ],
        network: {
            allowlist: [
                {
                    domain: "api.github.com",
                    transform: {
                        "Authorization": "Basic YOUR_BASE64_TOKEN"
                    },
                },
                { domain: "pypi.org" },
            ]
        }
    },
});

console.log(`Created issue-resolver agent: ${agent.id} (environment: ${agent.environment_id})`);
```

REST

```shell
curl -X POST "https://generativelanguage.googleapis.com/v1beta/agents" \
  -H "Content-Type: application/json" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -d '{
      "id": "issue-resolver",
      "base_agent": "antigravity-preview-09-2026",
      "system_instruction": "You resolve GitHub issues. Clone the repo, find the bug, write the fix, run the tests, and open a PR.",
      "environment": {
          "type": "remote",
          "sources": [
              {
                  "type": "repository",
                  "source": "https://github.com/my-org/backend",
                  "target": "/workspace/repo"
              }
          ],
          "network": {
              "allowlist": [
                  {
                      "domain": "api.github.com",
                      "transform": {
                          "Authorization": "Basic YOUR_BASE64_TOKEN"
                      }
                  },
                  {"domain": "pypi.org"}
              ]
          }
      }
  }'
```

Java

```java
import com.google.genai.Client;
import com.google.genai.types.HttpOptions;
import com.google.genai.gaos.models.agents.Agent;
import com.google.genai.gaos.models.agents.AgentEnvironment;
import com.google.genai.gaos.models.interactions.Allowlist;
import com.google.genai.gaos.models.interactions.AllowlistEntry;
import com.google.genai.gaos.models.interactions.Environment;
import com.google.genai.gaos.models.interactions.EnvironmentNetworkEgressAllowlist;
import com.google.genai.gaos.models.interactions.Network;
import com.google.genai.gaos.models.interactions.Source;
import com.google.genai.gaos.models.interactions.SourceType;
import com.google.genai.gaos.models.interactions.Transform;
import java.util.List;
import java.util.Map;

Client client = Client.builder().httpOptions(HttpOptions.builder().apiVersion("v1beta").build()).build();

Environment env = Environment.builder()
    .sources(List.of(
        Source.builder()
            .type(SourceType.REPOSITORY)
            .source("https://github.com/my-org/backend")
            .target("/workspace/repo")
            .build()
    ))
    .network(Network.of(
        EnvironmentNetworkEgressAllowlist.builder()
            .allowlist(Allowlist.of(List.of(
                AllowlistEntry.builder()
                    .domain("api.github.com")
                    .transform(Transform.of(Map.of(
                        "Authorization", "Basic YOUR_BASE64_TOKEN"
                    )))
                    .build(),
                AllowlistEntry.builder().domain("pypi.org").build()
            )))
            .build()
    ))
    .build();

Agent agentParams = Agent.builder()
    .id("issue-resolver")
    .baseAgent("antigravity-preview-09-2026")
    .systemInstruction("You resolve GitHub issues. Clone the repo, find the bug, write the fix, run the tests, and open a PR.")
    .environment(AgentEnvironment.of(env))
    .build();

Agent agent = client.agents.create(agentParams).agent().get();
System.out.println("Created issue-resolver agent: " + agent.id().orElse("")
    + " (environment: " + agent.environmentId().orElse("") + ")");
```

Go

```go
package main

import (
    "context"
    "fmt"
    "log"

    "google.golang.org/genai"
    "google.golang.org/genai/interactions/models/agents"
    "google.golang.org/genai/interactions/models/interactions"
    "google.golang.org/genai/interactions/models/operations"
)

func main() {
    ctx := context.Background()
    client, err := genai.NewClient(ctx, &genai.ClientConfig{HTTPOptions: genai.HTTPOptions{APIVersion: "v1beta"}})
    if err != nil {
        log.Fatal(err)
    }

    env := interactions.Environment{
        Sources: []interactions.Source{
            {
                Type:   interactions.SourceTypeRepository.ToPointer(),
                Source: genai.Ptr("https://github.com/my-org/backend"),
                Target: genai.Ptr("/workspace/repo"),
            },
        },
        Network: genai.Ptr(interactions.NewNetwork(interactions.EnvironmentNetworkEgressAllowlist{
            Allowlist: genai.Ptr(interactions.NewAllowlist([]interactions.AllowlistEntry{
                {
                    Domain: "api.github.com",
                    Transform: genai.Ptr(interactions.NewTransform(map[string]string{
                        "Authorization": "Basic YOUR_BASE64_TOKEN",
                    })),
                },
                {
                    Domain: "pypi.org",
                },
            })),
        })),
    }

    res, err := client.Agents.Create(ctx, operations.CreateAgentRequest{
        Body: agents.Agent{
            ID:                genai.Ptr("issue-resolver"),
            BaseAgent:         genai.Ptr("antigravity-preview-09-2026"),
            SystemInstruction: genai.Ptr("You resolve GitHub issues. Clone the repo, find the bug, write the fix, run the tests, and open a PR."),
            Environment:       genai.Ptr(agents.NewAgentEnvironment(env)),
        },
    })
    if err != nil {
        log.Fatal(err)
    }

    fmt.Printf("Created issue-resolver agent: %s (environment: %s)\n", *res.Agent.ID, *res.Agent.EnvironmentID)
}
```



C#

```csharp
using Google.GenAI;
using Google.GenAI.Interactions.Models.Agents;
using Google.GenAI.Interactions.Models.Interactions;

var client = new Client(httpOptions: new Google.GenAI.Types.HttpOptions { ApiVersion = "v1beta" });

var agent = (await client.Agents.CreateAsync(new Agent
{
    Id = "issue-resolver",
    BaseAgent = "antigravity-preview-09-2026",
    SystemInstruction =
        "You resolve GitHub issues. Clone the repo, find the bug, write the fix, run the tests, and open a PR.",
    Environment = new EnvironmentConfig
    {
        Sources = new List<Source>
        {
            new()
            {
                Type = SourceType.Repository,
                SourceValue = "https://github.com/my-org/backend",
                Target = "/workspace/repo",
            },
        },
        Network = new EnvironmentNetworkEgressAllowlist
        {
            Allowlist = new List<AllowlistEntry>
            {
                new()
                {
                    Domain = "api.github.com",
                    Transform = new Dictionary<string, string>
                    {
                        ["Authorization"] = "Basic YOUR_BASE64_TOKEN",
                    },
                },
                new() { Domain = "pypi.org" },
            },
        },
    },
})).Agent!;

Console.WriteLine($"Created issue-resolver agent: {agent.Id} (environment: {agent.EnvironmentId})");
```

## Invoke the agent {#invoke-agent}

Call your managed agent by ID using `interactions.create`. Omit `environment` to automatically resume the agent's bound environment so files and packages persist across interactions.

> **Note:**
> 
> Always omit `environment` when you want to resume a stateful agent's persistent sandbox. Passing `environment="remote"` creates a fresh per-interaction sandbox instead of resuming the bound environment (for both standalone and templated agents). On a standalone agent created with `environment`, passing `environment="remote"` creates an empty sandbox without the agent's initial `sources`, `env`, or `network` rules. To keep those settings on fresh per-interaction sandboxes, use an [agent template](/docs/custom-agents#agent-templates) or pass an explicit inline `environment` object on each call.

Python

```python
result = client.interactions.create(
    agent="data-analyst",
    input="Analyze Q1 revenue data from /workspace/templates/sample.csv and create a slide deck.",
)

print(result.output_text)
```

JavaScript

```javascript
const result = await client.interactions.create({
    agent: "data-analyst",
    input: "Analyze Q1 revenue data from /workspace/templates/sample.csv and create a slide deck.",
}, { timeout: 300000 });

console.log(result.output_text);
```

REST

```shell
curl -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "Content-Type: application/json" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -d '{
      "agent": "data-analyst",
      "input": "Analyze Q1 revenue data from /workspace/templates/sample.csv and create a slide deck."
  }'
```

For multi-turn conversations and streaming, see the [Quickstart](/docs/managed-agents-quickstart). Pass `previous_interaction_id` to continue the conversation thread; the agent's bound environment is reused automatically.

Managed agents also support background execution and cancellation. For details and code examples, see [Antigravity Agent: Background execution](/docs/antigravity-agent#background-execution).

Java

```java
import com.google.genai.Client;
import com.google.genai.types.HttpOptions;
import com.google.genai.gaos.models.interactions.AgentOption;
import com.google.genai.gaos.models.interactions.CreateAgentInteraction;
import com.google.genai.gaos.models.interactions.Interaction;
import com.google.genai.gaos.models.interactions.InteractionsInput;
import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;

Client client = Client.builder().httpOptions(HttpOptions.builder().apiVersion("v1beta").build()).build();

CreateAgentInteraction params = CreateAgentInteraction.builder()
    .agent(AgentOption.of("data-analyst"))
    .input(InteractionsInput.of("Analyze Q1 revenue data from /workspace/templates/sample.csv and create a slide deck."))
    .build();

Interaction result = client.interactions.create(CreateInteractionRequestBody.of(params)).interaction().get();
System.out.println(result.outputText().orElse(""));
```

Go

```go
package main

import (
    "context"
    "fmt"
    "log"

    "google.golang.org/genai"
    "google.golang.org/genai/interactions/models/interactions"
    "google.golang.org/genai/interactions/models/operations"
)

func main() {
    ctx := context.Background()
    client, err := genai.NewClient(ctx, &genai.ClientConfig{HTTPOptions: genai.HTTPOptions{APIVersion: "v1beta"}})
    if err != nil {
        log.Fatal(err)
    }

    res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
        Body: operations.NewCreateInteractionRequestBody(interactions.CreateAgentInteraction{
            Agent: interactions.AgentOption("data-analyst"),
            Input: genai.Ptr(interactions.NewInteractionsInput("Analyze Q1 revenue data from /workspace/templates/sample.csv and create a slide deck.")),
        }),
    })
    if err != nil {
        log.Fatal(err)
    }
    if res.Interaction.OutputText != nil {
        fmt.Println(*res.Interaction.OutputText)
    }
}
```



C#

```csharp
using Google.GenAI;
using Google.GenAI.Interactions.Models.Interactions;

var client = new Client(httpOptions: new Google.GenAI.Types.HttpOptions { ApiVersion = "v1beta" });

var result = (await client.Interactions.CreateAsync(new CreateAgentInteraction
{
    Agent = "data-analyst",
    Input = InteractionsInput.CreateStr(
        "Analyze Q1 revenue data from /workspace/templates/sample.csv and create a slide deck."),
})).Interaction!;

Console.WriteLine(result.OutputText);
```

## Overriding configuration at invocation {#overriding-configuration}

Override an agent's default `system_instruction`, `tools`, or
`agent_config.model` for a single run without changing the stored agent
definition. Other `agent_config` fields cannot be overridden. Overrides of
`system_instruction` and `tools` apply to new turns only. Changing them with
`previous_interaction_id` returns `400 INVALID_ARGUMENT`. You can also update
the `network` rules on a bound environment by passing its `environment_id`.
This update persists to subsequent turns on standalone stateful agents. On
templated agents, later turns omitting `environment` reapply the template's
network rules.

### Override system instruction and tools {#override-system-instruction}

Python

```python
result = client.interactions.create(
    agent="data-analyst",
    input="Analyze Q1 revenue data, but do not create a slide deck. Just output a summary table.",
    system_instruction="You are a data analyst. Focus ONLY on summary tables. Ignore default instructions about slides.",
    tools=[{"type": "code_execution"}], # Override to only use code execution
)
print(result.output_text)
```

JavaScript

```javascript
const result = await client.interactions.create({
    agent: "data-analyst",
    input: "Analyze Q1 revenue data, but do not create a slide deck. Just output a summary table.",
    system_instruction: "You are a data analyst. Focus ONLY on summary tables. Ignore default instructions about slides.",
    tools: [{ type: "code_execution" }], // Override to only use code execution
}, { timeout: 300000 });

console.log(result.output_text);
```

REST

```shell
curl -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "Content-Type: application/json" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -d '{
      "agent": "data-analyst",
      "input": "Analyze Q1 revenue data, but do not create a slide deck. Just output a summary table.",
      "system_instruction": "You are a data analyst. Focus ONLY on summary tables. Ignore default instructions about slides.",
      "tools": [{"type": "code_execution"}]
  }'
```

Java

```java
import com.google.genai.Client;
import com.google.genai.types.HttpOptions;
import com.google.genai.gaos.models.interactions.AgentOption;
import com.google.genai.gaos.models.interactions.CodeExecution;
import com.google.genai.gaos.models.interactions.CreateAgentInteraction;
import com.google.genai.gaos.models.interactions.Interaction;
import com.google.genai.gaos.models.interactions.InteractionsInput;
import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
import java.util.List;

Client client = Client.builder().httpOptions(HttpOptions.builder().apiVersion("v1beta").build()).build();

CreateAgentInteraction params = CreateAgentInteraction.builder()
    .agent(AgentOption.of("data-analyst"))
    .input(InteractionsInput.of("Analyze Q1 revenue data, but do not create a slide deck. Just output a summary table."))
    .systemInstruction("You are a data analyst. Focus ONLY on summary tables. Ignore default instructions about slides.")
    .tools(List.of(CodeExecution.builder().build())) // Override to only use code execution
    .build();

Interaction result = client.interactions.create(CreateInteractionRequestBody.of(params)).interaction().get();
System.out.println(result.outputText().orElse(""));
```

Go

```go
package main

import (
    "context"
    "fmt"
    "log"

    "google.golang.org/genai"
    "google.golang.org/genai/interactions/models/interactions"
    "google.golang.org/genai/interactions/models/operations"
)

func main() {
    ctx := context.Background()
    client, err := genai.NewClient(ctx, &genai.ClientConfig{HTTPOptions: genai.HTTPOptions{APIVersion: "v1beta"}})
    if err != nil {
        log.Fatal(err)
    }

    res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
        Body: operations.NewCreateInteractionRequestBody(interactions.CreateAgentInteraction{
            Agent:             interactions.AgentOption("data-analyst"),
            Input:             genai.Ptr(interactions.NewInteractionsInput("Analyze Q1 revenue data, but do not create a slide deck. Just output a summary table.")),
            SystemInstruction: genai.Ptr("You are a data analyst. Focus ONLY on summary tables. Ignore default instructions about slides."),
            Tools:             []interactions.Tool{interactions.NewTool(interactions.CodeExecution{})}, // Override to only use code execution
        }),
    })
    if err != nil {
        log.Fatal(err)
    }
    if res.Interaction.OutputText != nil {
        fmt.Println(*res.Interaction.OutputText)
    }
}
```



C#

```csharp
using Google.GenAI;
using Google.GenAI.Interactions.Models.Interactions;

var client = new Client(httpOptions: new Google.GenAI.Types.HttpOptions { ApiVersion = "v1beta" });

var result = (await client.Interactions.CreateAsync(new CreateAgentInteraction
{
    Agent = "data-analyst",
    Input = InteractionsInput.CreateStr(
        "Analyze Q1 revenue data, but do not create a slide deck. Just output a summary table."),
    SystemInstruction =
        "You are a data analyst. Focus ONLY on summary tables. Ignore default instructions about slides.",
    Tools = new List<Tool> { Tool.CreateCodeExecution(new CodeExecution()) }, // Override to only use code execution
})).Interaction!;

Console.WriteLine(result.OutputText);
```

### Override network configuration (refresh credentials) {#override-network}

The recommended way to rotate tokens or API keys is to reference a stored
[credential](/docs/agent-credentials) on your agent's environment. Rotating the
credential with a `PATCH` updates every agent referencing it automatically on
the next run, with no invocation-time override required.

If your managed agent uses inline network credentials instead, pass an
`environment` object that includes the agent's bound `environment_id` alongside
the new `network` configuration. On **standalone stateful agents** (created with
`environment`), updating `network` on a bound environment persists those network
rules to subsequent turns. On **templated agents**, an invocation-time `network`
override applies only to that turn. Subsequent turns omitting `environment`
reapply the template's network configuration, or clear stored network rules if
the template defines none. Update the template or use a stored credential
instead.

> **Warning:**
> 
> Always include `environment_id` (from `agent.environment_id`) when updating
> inline network rules on a standalone agent. Passing an `environment` object
> without `environment_id` creates a brand-new empty sandbox without the agent's
> repository, files, or installed packages.

Python

```python
# Look up the agent's bound environment_id (or reuse agent.environment_id from create)
env_id = client.agents.get(id="issue-resolver").environment_id

# Update inline network credentials on the bound sandbox (persists to later turns)
result = client.interactions.create(
    agent="issue-resolver",
    input="Fix issue #42 and open a PR.",
    environment={
        "type": "remote",
        "environment_id": env_id,
        "network": {
            "allowlist": [
                {
                    "domain": "api.github.com",
                    "transform": {
                        "Authorization": "Bearer ghp_REFRESHED_TOKEN"
                    },
                },
                {"domain": "pypi.org"},
            ]
        },
    },
)

print(result.output_text)
```

JavaScript

```javascript
// Look up the agent's bound environment_id (or reuse agent.environment_id from create)
const envId = (await client.agents.get("issue-resolver")).environment_id;

// Update inline network credentials on the bound sandbox (persists to later turns)
const result = await client.interactions.create({
    agent: "issue-resolver",
    input: "Fix issue #42 and open a PR.",
    environment: {
        type: "remote",
        environment_id: envId,
        network: {
            allowlist: [
                {
                    domain: "api.github.com",
                    transform: {
                        "Authorization": "Bearer ghp_REFRESHED_TOKEN"
                    },
                },
                { domain: "pypi.org" },
            ]
        },
    },
}, { timeout: 300000 });

console.log(result.output_text);
```

REST

```shell
# Replace $ENV_ID with the agent's bound environment_id from GET /v1beta/agents/issue-resolver
curl -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "Content-Type: application/json" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -d '{
      "agent": "issue-resolver",
      "input": "Fix issue #42 and open a PR.",
      "environment": {
          "type": "remote",
          "environment_id": "'"$ENV_ID"'",
          "network": {
              "allowlist": [
                  {
                      "domain": "api.github.com",
                      "transform": {
                          "Authorization": "Bearer ghp_REFRESHED_TOKEN"
                      }
                  },
                  {"domain": "pypi.org"}
              ]
          }
      }
  }'
```

Java

```java
import com.google.genai.Client;
import com.google.genai.types.HttpOptions;
import com.google.genai.gaos.models.interactions.AgentOption;
import com.google.genai.gaos.models.interactions.Allowlist;
import com.google.genai.gaos.models.interactions.AllowlistEntry;
import com.google.genai.gaos.models.interactions.CreateAgentInteraction;
import com.google.genai.gaos.models.interactions.CreateAgentInteractionEnvironment;
import com.google.genai.gaos.models.interactions.Environment;
import com.google.genai.gaos.models.interactions.EnvironmentNetworkEgressAllowlist;
import com.google.genai.gaos.models.interactions.Interaction;
import com.google.genai.gaos.models.interactions.InteractionsInput;
import com.google.genai.gaos.models.interactions.Network;
import com.google.genai.gaos.models.interactions.Transform;
import com.google.genai.gaos.models.operations.CreateInteractionRequest;
import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
import com.google.genai.gaos.models.operations.GetAgentRequest;
import java.util.List;
import java.util.Map;

Client client = Client.builder().httpOptions(HttpOptions.builder().apiVersion("v1beta").build()).build();

// Look up the agent's bound environment_id (or reuse agent.environmentId() from create)
String envId = client.agents.get(GetAgentRequest.builder().id("issue-resolver").build())
    .agent().get().environmentId().orElseThrow();

// Update inline network credentials on the bound sandbox (persists to later turns)
Environment env = Environment.builder()
    .environmentId(envId)
    .network(Network.of(
        EnvironmentNetworkEgressAllowlist.builder()
            .allowlist(Allowlist.of(List.of(
                AllowlistEntry.builder()
                    .domain("api.github.com")
                    .transform(Transform.of(Map.of(
                        "Authorization", "Bearer ghp_REFRESHED_TOKEN"
                    )))
                    .build(),
                AllowlistEntry.builder().domain("pypi.org").build()
            )))
            .build()
    ))
    .build();

CreateAgentInteraction params = CreateAgentInteraction.builder()
    .agent(AgentOption.of("issue-resolver"))
    .input(InteractionsInput.of("Fix issue #42 and open a PR."))
    .environment(CreateAgentInteractionEnvironment.of(env))
    .build();

Interaction result = client.interactions.create(
    CreateInteractionRequest.builder()
        .body(CreateInteractionRequestBody.of(params))
        .build()
).interaction().get();
System.out.println(result.outputText().orElse(""));
```

Go

```go
package main

import (
    "context"
    "fmt"
    "log"

    "google.golang.org/genai"
    "google.golang.org/genai/interactions/models/interactions"
    "google.golang.org/genai/interactions/models/operations"
)

func main() {
    ctx := context.Background()
    client, err := genai.NewClient(ctx, &genai.ClientConfig{HTTPOptions: genai.HTTPOptions{APIVersion: "v1beta"}})
    if err != nil {
        log.Fatal(err)
    }

    // Look up the agent's bound environment_id (or reuse agent.EnvironmentID from create)
    agentRes, err := client.Agents.Get(ctx, operations.GetAgentRequest{ID: "issue-resolver"})
    if err != nil {
        log.Fatal(err)
    }
    if agentRes.Agent == nil || agentRes.Agent.EnvironmentID == nil {
        log.Fatal("agent has no bound environment_id")
    }

    // Update inline network credentials on the bound sandbox (persists to later turns)
    env := interactions.Environment{
        EnvironmentID: agentRes.Agent.EnvironmentID,
        Network: genai.Ptr(interactions.NewNetwork(interactions.EnvironmentNetworkEgressAllowlist{
            Allowlist: genai.Ptr(interactions.NewAllowlist([]interactions.AllowlistEntry{
                {
                    Domain: "api.github.com",
                    Transform: genai.Ptr(interactions.NewTransform(map[string]string{
                        "Authorization": "Bearer ghp_REFRESHED_TOKEN",
                    })),
                },
                {
                    Domain: "pypi.org",
                },
            })),
        })),
    }

    res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
        Body: operations.NewCreateInteractionRequestBody(interactions.CreateAgentInteraction{
            Agent:       interactions.AgentOption("issue-resolver"),
            Input:       genai.Ptr(interactions.NewInteractionsInput("Fix issue #42 and open a PR.")),
            Environment: genai.Ptr(interactions.NewCreateAgentInteractionEnvironment(env)),
        }),
    })
    if err != nil {
        log.Fatal(err)
    }
    if res.Interaction.OutputText != nil {
        fmt.Println(*res.Interaction.OutputText)
    }
}
```



C#

```csharp
using Google.GenAI;
using Google.GenAI.Interactions.Models.Interactions;

var client = new Client(httpOptions: new Google.GenAI.Types.HttpOptions { ApiVersion = "v1beta" });

// Look up the agent's bound environment_id (or reuse agent.EnvironmentId from create)
var envId = (await client.Agents.GetAsync("issue-resolver")).Agent!.EnvironmentId;

// Update inline network credentials on the bound sandbox (persists to later turns)
var result = (await client.Interactions.CreateAsync(new CreateAgentInteraction
{
    Agent = "issue-resolver",
    Input = InteractionsInput.CreateStr("Fix issue #42 and open a PR."),
    Environment = new EnvironmentConfig
    {
        EnvironmentId = envId,
        Network = new EnvironmentNetworkEgressAllowlist
        {
            Allowlist = new List<AllowlistEntry>
            {
                new()
                {
                    Domain = "api.github.com",
                    Transform = new Dictionary<string, string>
                    {
                        ["Authorization"] = "Bearer ghp_REFRESHED_TOKEN",
                    },
                },
                new() { Domain = "pypi.org" },
            },
        },
    },
})).Interaction!;

Console.WriteLine(result.OutputText);
```

## Agent templates {#agent-templates}

An **Agent Template** (`/v1beta/agents/templates`) is a reusable, versioned blueprint for creating multiple isolated stateful agents (for example, one agent per customer, user, or project). Nothing runs directly on a template; instead, you instantiate stateful agents from it, each with its own persistent environment.

Every template update creates a new immutable version (`<id>@v1`, `<id>@v2`, and so on). When instantiating an agent from a template, you can pin it to an exact version (`video-agent@v1`) or track the latest version (`video-agent@latest` or bare `video-agent`).

### Create a template from scratch {#create-template}

Define a template with `agents.templates.create`. The response returns the created template with the `@v1` version suffix.

Python

```python
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})

template = client.agents.templates.create(
    id="support-assistant",
    description="Reusable customer support agent blueprint",
    base_agent="antigravity-preview-09-2026",
    agent_config={
        "type": "antigravity",
        "model": "gemini-helium",
    },
    system_instruction="You are a customer support specialist. Keep replies concise and cite ticket IDs.",
    environment={
        "type": "remote",
        "sources": [
            {
                "type": "inline",
                "target": ".agents/AGENTS.md",
                "content": "Always verify account details before proposing billing adjustments.",
            },
        ],
    },
)

print(f"Created template: {template.id}")  # support-assistant@v1
```

JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const client = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta" } });

const template = await client.agents.templates.create({
    id: "support-assistant",
    description: "Reusable customer support agent blueprint",
    base_agent: "antigravity-preview-09-2026",
    agent_config: {
        type: "antigravity",
        model: "gemini-helium",
    },
    system_instruction: "You are a customer support specialist. Keep replies concise and cite ticket IDs.",
    environment: {
        type: "remote",
        sources: [
            {
                type: "inline",
                target: ".agents/AGENTS.md",
                content: "Always verify account details before proposing billing adjustments.",
            },
        ],
    },
});

console.log(`Created template: ${template.id}`); // support-assistant@v1
```

REST

```shell
curl -X POST "https://generativelanguage.googleapis.com/v1beta/agents/templates" \
  -H "Content-Type: application/json" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -d '{
      "id": "support-assistant",
      "description": "Reusable customer support agent blueprint",
      "base_agent": "antigravity-preview-09-2026",
      "agent_config": {
          "type": "antigravity",
          "model": "gemini-helium"
      },
      "system_instruction": "You are a customer support specialist. Keep replies concise and cite ticket IDs.",
      "environment": {
          "type": "remote",
          "sources": [
              {
                  "type": "inline",
                  "target": ".agents/AGENTS.md",
                  "content": "Always verify account details before proposing billing adjustments."
              }
          ]
      }
  }'
```

Java

```java
import com.google.genai.Client;
import com.google.genai.types.HttpOptions;
import com.google.genai.gaos.models.agents.AgentConfig;
import com.google.genai.gaos.models.agents.AgentTemplate;
import com.google.genai.gaos.models.agents.AgentTemplateCreateParams;
import com.google.genai.gaos.models.interactions.AntigravityAgentConfig;
import com.google.genai.gaos.models.interactions.Environment;
import com.google.genai.gaos.models.interactions.Source;
import com.google.genai.gaos.models.interactions.SourceType;
import com.google.genai.gaos.models.operations.CreateAgentTemplateRequest;
import java.util.List;

Client client = Client.builder().httpOptions(HttpOptions.builder().apiVersion("v1beta").build()).build();

Environment env = Environment.builder()
    .sources(List.of(
        Source.builder()
            .type(SourceType.INLINE)
            .target(".agents/AGENTS.md")
            .content("Always verify account details before proposing billing adjustments.")
            .build()
    ))
    .build();

AgentTemplateCreateParams params = AgentTemplateCreateParams.builder()
    .id("support-assistant")
    .description("Reusable customer support agent blueprint")
    .baseAgent("antigravity-preview-09-2026")
    .agentConfig(AgentConfig.of(
        AntigravityAgentConfig.builder()
            .model("gemini-helium")
            .build()
    ))
    .systemInstruction("You are a customer support specialist. Keep replies concise and cite ticket IDs.")
    .environment(env)
    .build();

AgentTemplate template = client.agents.templates()
    .create(CreateAgentTemplateRequest.builder().body(params).build())
    .agentTemplate().get();
System.out.println("Created template: " + template.id().orElse(""));
```

Go

```go
package main

import (
    "context"
    "fmt"
    "log"

    "google.golang.org/genai"
    "google.golang.org/genai/interactions/models/agents"
    "google.golang.org/genai/interactions/models/interactions"
    "google.golang.org/genai/interactions/models/operations"
)

func main() {
    ctx := context.Background()
    client, err := genai.NewClient(ctx, &genai.ClientConfig{HTTPOptions: genai.HTTPOptions{APIVersion: "v1beta"}})
    if err != nil {
        log.Fatal(err)
    }

    res, err := client.Agents.Templates.Create(ctx, operations.CreateAgentTemplateRequest{
        Body: agents.AgentTemplateCreateParams{
            ID:          genai.Ptr("support-assistant"),
            Description: genai.Ptr("Reusable customer support agent blueprint"),
            BaseAgent:   genai.Ptr("antigravity-preview-09-2026"),
            AgentConfig: genai.Ptr(agents.NewAgentConfig(interactions.AntigravityAgentConfig{
                Model: genai.Ptr("gemini-helium"),
            })),
            SystemInstruction: genai.Ptr("You are a customer support specialist. Keep replies concise and cite ticket IDs."),
            Environment: &interactions.Environment{
                Sources: []interactions.Source{
                    {
                        Type:    interactions.SourceTypeInline.ToPointer(),
                        Target:  genai.Ptr(".agents/AGENTS.md"),
                        Content: genai.Ptr("Always verify account details before proposing billing adjustments."),
                    },
                },
            },
        },
    })
    if err != nil {
        log.Fatal(err)
    }

    fmt.Printf("Created template: %s\n", *res.AgentTemplate.ID)
}
```



C#

```csharp
using Google.GenAI;
using Google.GenAI.Interactions.Models.Agents;
using Google.GenAI.Interactions.Models.Interactions;

var client = new Client(httpOptions: new Google.GenAI.Types.HttpOptions { ApiVersion = "v1beta" });

var template = (await client.Agents.Templates.CreateAsync(new AgentTemplateCreateParams
{
    Id = "support-assistant",
    Description = "Reusable customer support agent blueprint",
    BaseAgent = "antigravity-preview-09-2026",
    AgentConfig = new AntigravityAgentConfig
    {
        Model = "gemini-helium",
    },
    SystemInstruction = "You are a customer support specialist. Keep replies concise and cite ticket IDs.",
    Environment = new EnvironmentConfig
    {
        Sources = new List<Source>
        {
            new()
            {
                Type = SourceType.Inline,
                Target = ".agents/AGENTS.md",
                Content = "Always verify account details before proposing billing adjustments.",
            },
        },
    },
})).AgentTemplate!;

Console.WriteLine($"Created template: {template.Id}");
```

### Create a template from an existing agent {#create-template-from-agent}

Once you have prototyped and tested an agent, snapshot it into a template using `from_agent`. This copies `base_agent`, `agent_config`, `system_instruction`, and `tools`. It excludes `/workspace` files, `environment.env`, and the entire `environment.network` block, including both egress credentials and non-secret allowlist domains. Note that `from_agent` copies `tools` verbatim, preserving any `mcp_server` tool's `credential` reference or inline authentication `headers` (the API redacts headers when read back). Review or strip MCP credentials before sharing a template across tenants. `from_agent` copies `.agents/` source definitions only when stored on the agent's version config (templated or legacy `base_environment` agents). For standalone agents created with `environment`, `from_agent` leaves `environment` empty. Pass `.agents/` sources explicitly in the template's `environment` field on create or via `agents.templates.update`. `from_agent` is valid only on create and cannot be combined with content fields (`base_agent`, `agent_config`, `system_instruction`, `tools`, or `environment`).

Python

```python
template = client.agents.templates.create(
    id="data-analyst-template",
    description="Promoted from tested data-analyst prototype",
    from_agent="data-analyst",
)

print(f"Created template: {template.id}")  # data-analyst-template@v1
```

JavaScript

```javascript
const template = await client.agents.templates.create({
    id: "data-analyst-template",
    description: "Promoted from tested data-analyst prototype",
    from_agent: "data-analyst",
});

console.log(`Created template: ${template.id}`); // data-analyst-template@v1
```

REST

```shell
curl -X POST "https://generativelanguage.googleapis.com/v1beta/agents/templates" \
  -H "Content-Type: application/json" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -d '{
      "id": "data-analyst-template",
      "description": "Promoted from tested data-analyst prototype",
      "from_agent": "data-analyst"
  }'
```

Java

```java
import com.google.genai.Client;
import com.google.genai.types.HttpOptions;
import com.google.genai.gaos.models.agents.AgentTemplate;
import com.google.genai.gaos.models.agents.AgentTemplateCreateParams;
import com.google.genai.gaos.models.operations.CreateAgentTemplateRequest;

Client client = Client.builder().httpOptions(HttpOptions.builder().apiVersion("v1beta").build()).build();

AgentTemplateCreateParams params = AgentTemplateCreateParams.builder()
    .id("data-analyst-template")
    .description("Promoted from tested data-analyst prototype")
    .fromAgent("data-analyst")
    .build();

AgentTemplate template = client.agents.templates()
    .create(CreateAgentTemplateRequest.builder().body(params).build())
    .agentTemplate().get();
System.out.println("Created template: " + template.id().orElse(""));
```

Go

```go
package main

import (
    "context"
    "fmt"
    "log"

    "google.golang.org/genai"
    "google.golang.org/genai/interactions/models/agents"
    "google.golang.org/genai/interactions/models/operations"
)

func main() {
    ctx := context.Background()
    client, err := genai.NewClient(ctx, &genai.ClientConfig{HTTPOptions: genai.HTTPOptions{APIVersion: "v1beta"}})
    if err != nil {
        log.Fatal(err)
    }

    res, err := client.Agents.Templates.Create(ctx, operations.CreateAgentTemplateRequest{
        Body: agents.AgentTemplateCreateParams{
            ID:          genai.Ptr("data-analyst-template"),
            Description: genai.Ptr("Promoted from tested data-analyst prototype"),
            FromAgent:   genai.Ptr("data-analyst"),
        },
    })
    if err != nil {
        log.Fatal(err)
    }

    fmt.Printf("Created template: %s\n", *res.AgentTemplate.ID)
}
```



C#

```csharp
using Google.GenAI;
using Google.GenAI.Interactions.Models.Agents;
using Google.GenAI.Types;

var client = new Client(httpOptions: new HttpOptions { ApiVersion = "v1beta" });

var template = (await client.Agents.Templates.CreateAsync(new AgentTemplateCreateParams
{
    Id = "data-analyst-template",
    Description = "Promoted from tested data-analyst prototype",
    FromAgent = "data-analyst",
})).AgentTemplate!;

Console.WriteLine($"Created template: {template.Id}");
```

### Create an agent from a template {#create-agent-from-template}

Instantiate a stateful agent from a template by setting `template` to `<id>@vN` (pinned), `<id>@latest`, or bare `<id>` (normalized to `<id>@latest` in responses). For `ON_DEMAND` templates (the default), each created agent gets its own isolated, persistent sandbox (`agent.environment_id`). Templates configured with `mode: "self_hosted"` do not provision a bound `environment_id` at create time. Responses for templated agents also include the resolved legacy `base_environment` field alongside `environment_id` and `template`.

When creating an agent from a template, do not pass `base_agent`, `agent_config`, `system_instruction`, `tools`, `environment`, or `base_environment`. Those fields are inherited from the template and overriding them on create returns `400 INVALID_ARGUMENT`.

Python

```python
# Create one isolated stateful agent per customer from the template
customer_agent = client.agents.create(
    id="support-acme-corp",
    template="support-assistant@v1",
)

print(f"Agent: {customer_agent.id}, Environment: {customer_agent.environment_id}")

# Invoke the customer's agent (omit environment to reuse its bound sandbox)
result = client.interactions.create(
    agent=customer_agent.id,
    input="Summarize open billing questions for Acme Corp.",
)
print(result.output_text)
```

JavaScript

```javascript
// Create one isolated stateful agent per customer from the template
const customerAgent = await client.agents.create({
    id: "support-acme-corp",
    template: "support-assistant@v1",
});

console.log(`Agent: ${customerAgent.id}, Environment: ${customerAgent.environment_id}`);

// Invoke the customer's agent (omit environment to reuse its bound sandbox)
const result = await client.interactions.create({
    agent: customerAgent.id,
    input: "Summarize open billing questions for Acme Corp.",
}, { timeout: 300000 });

console.log(result.output_text);
```

REST

```shell
# Create one isolated stateful agent per customer from the template
curl -X POST "https://generativelanguage.googleapis.com/v1beta/agents" \
  -H "Content-Type: application/json" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -d '{
      "id": "support-acme-corp",
      "template": "support-assistant@v1"
  }'

# Invoke the customer's agent (omit environment to reuse its bound sandbox)
curl -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "Content-Type: application/json" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -d '{
      "agent": "support-acme-corp",
      "input": "Summarize open billing questions for Acme Corp."
  }'
```

Java

```java
import com.google.genai.Client;
import com.google.genai.types.HttpOptions;
import com.google.genai.gaos.models.agents.Agent;
import com.google.genai.gaos.models.interactions.AgentOption;
import com.google.genai.gaos.models.interactions.CreateAgentInteraction;
import com.google.genai.gaos.models.interactions.Interaction;
import com.google.genai.gaos.models.interactions.InteractionsInput;
import com.google.genai.gaos.models.operations.CreateAgentRequest;
import com.google.genai.gaos.models.operations.CreateInteractionRequest;
import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;

Client client = Client.builder().httpOptions(HttpOptions.builder().apiVersion("v1beta").build()).build();

Agent customerAgent = client.agents.create(
    CreateAgentRequest.builder()
        .body(Agent.builder()
            .id("support-acme-corp")
            .template("support-assistant@v1")
            .build())
        .build()
).agent().get();

System.out.println("Agent: " + customerAgent.id().orElse("")
    + ", Environment: " + customerAgent.environmentId().orElse(""));

CreateAgentInteraction params = CreateAgentInteraction.builder()
    .agent(AgentOption.of(customerAgent.id().orElse("")))
    .input(InteractionsInput.of("Summarize open billing questions for Acme Corp."))
    .build();

Interaction result = client.interactions.create(
    CreateInteractionRequest.builder()
        .body(CreateInteractionRequestBody.of(params))
        .build()
).interaction().get();
System.out.println(result.outputText().orElse(""));
```

Go

```go
package main

import (
    "context"
    "fmt"
    "log"

    "google.golang.org/genai"
    "google.golang.org/genai/interactions/models/agents"
    "google.golang.org/genai/interactions/models/interactions"
    "google.golang.org/genai/interactions/models/operations"
)

func main() {
    ctx := context.Background()
    client, err := genai.NewClient(ctx, &genai.ClientConfig{HTTPOptions: genai.HTTPOptions{APIVersion: "v1beta"}})
    if err != nil {
        log.Fatal(err)
    }

    agentRes, err := client.Agents.Create(ctx, operations.CreateAgentRequest{
        Body: agents.Agent{
            ID:       genai.Ptr("support-acme-corp"),
            Template: genai.Ptr("support-assistant@v1"),
        },
    })
    if err != nil {
        log.Fatal(err)
    }
    fmt.Printf("Agent: %s, Environment: %s\n", *agentRes.Agent.ID, *agentRes.Agent.EnvironmentID)

    intRes, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
        Body: operations.NewCreateInteractionRequestBody(interactions.CreateAgentInteraction{
            Agent: interactions.AgentOption(*agentRes.Agent.ID),
            Input: genai.Ptr(interactions.NewInteractionsInput("Summarize open billing questions for Acme Corp.")),
        }),
    })
    if err != nil {
        log.Fatal(err)
    }
    if intRes.Interaction.OutputText != nil {
        fmt.Println(*intRes.Interaction.OutputText)
    }
}
```



C#

```csharp
using Google.GenAI;
using Google.GenAI.Interactions.Models.Agents;
using Google.GenAI.Interactions.Models.Interactions;
using Google.GenAI.Types;

var client = new Client(httpOptions: new HttpOptions { ApiVersion = "v1beta" });

var customerAgent = (await client.Agents.CreateAsync(new Agent
{
    Id = "support-acme-corp",
    Template = "support-assistant@v1",
})).Agent!;

Console.WriteLine($"Agent: {customerAgent.Id}, Environment: {customerAgent.EnvironmentId}");

var result = (await client.Interactions.CreateAsync(new CreateAgentInteraction
{
    Agent = customerAgent.Id!,
    Input = InteractionsInput.CreateStr("Summarize open billing questions for Acme Corp."),
})).Interaction!;

Console.WriteLine(result.OutputText);
```

### Update a template (create a new version) {#update-template}

Use `PATCH /v1beta/agents/templates/{id}` with the bare template ID (no `@vN` suffix) to publish a new immutable version (`@v2`, `@v3`, and so on). `update_mask` is optional: omitting it (or passing `*`) merges populated fields from the request onto the latest version; pass a comma-separated `update_mask` when you need to clear fields or patch nested paths.

Agents created with `@latest` automatically pick up updated `base_agent`, `system_instruction`, `tools`, `agent_config`, and `environment.network` rules on their next interaction. Agents pinned to `@v1` stay on `@v1` until you update them. Because the platform provisions persistent sandboxes eagerly at creation time, existing bound sandboxes retain their creation-time `environment.sources` (`.agents/AGENTS.md`, `.agents/skills/`), `environment.env`, and `/workspace` files. This applies even to `@latest` agents that have not been invoked yet. Only newly created agents (or fresh `environment="remote"` runs) receive updated `sources` and `env`.

Python

```python
v2 = client.agents.templates.update(
    "support-assistant",
    system_instruction="You are a customer support specialist. Cite ticket IDs and include next steps.",
)

print(f"Published template version: {v2.id}")  # support-assistant@v2
```

JavaScript

```javascript
const v2 = await client.agents.templates.update("support-assistant", {
    system_instruction: "You are a customer support specialist. Cite ticket IDs and include next steps.",
});

console.log(`Published template version: ${v2.id}`); // support-assistant@v2
```

REST

```shell
curl -X PATCH "https://generativelanguage.googleapis.com/v1beta/agents/templates/support-assistant" \
  -H "Content-Type: application/json" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -d '{
      "system_instruction": "You are a customer support specialist. Cite ticket IDs and include next steps."
  }'
```

Java

```java
import com.google.genai.Client;
import com.google.genai.types.HttpOptions;
import com.google.genai.gaos.models.agents.AgentTemplate;
import com.google.genai.gaos.models.agents.AgentTemplateUpdate;
import com.google.genai.gaos.models.operations.UpdateAgentTemplateRequest;

Client client = Client.builder().httpOptions(HttpOptions.builder().apiVersion("v1beta").build()).build();

AgentTemplate v2 = client.agents.templates()
    .update(UpdateAgentTemplateRequest.builder()
        .id("support-assistant")
        .body(AgentTemplateUpdate.builder()
            .systemInstruction("You are a customer support specialist. Cite ticket IDs and include next steps.")
            .build())
        .build())
    .agentTemplate().get();

System.out.println("Published template version: " + v2.id().orElse(""));
```

Go

```go
package main

import (
    "context"
    "fmt"
    "log"

    "google.golang.org/genai"
    "google.golang.org/genai/interactions/models/agents"
    "google.golang.org/genai/interactions/models/operations"
)

func main() {
    ctx := context.Background()
    client, err := genai.NewClient(ctx, &genai.ClientConfig{HTTPOptions: genai.HTTPOptions{APIVersion: "v1beta"}})
    if err != nil {
        log.Fatal(err)
    }

    res, err := client.Agents.Templates.Update(ctx, operations.UpdateAgentTemplateRequest{
        ID: "support-assistant",
        Body: agents.AgentTemplateUpdate{
            SystemInstruction: genai.Ptr("You are a customer support specialist. Cite ticket IDs and include next steps."),
        },
    })
    if err != nil {
        log.Fatal(err)
    }

    fmt.Printf("Published template version: %s\n", *res.AgentTemplate.ID)
}
```



C#

```csharp
using Google.GenAI;
using Google.GenAI.Interactions.Models.Agents;
using Google.GenAI.Types;

var client = new Client(httpOptions: new HttpOptions { ApiVersion = "v1beta" });

var v2 = (await client.Agents.Templates.UpdateAsync(
    "support-assistant",
    new AgentTemplateUpdate
    {
        SystemInstruction = "You are a customer support specialist. Cite ticket IDs and include next steps.",
    })).AgentTemplate!;

Console.WriteLine($"Published template version: {v2.Id}");
```

### Roll an agent to a new template version {#roll-template-version}

To upgrade or roll back a pinned agent, patch its `template` field with `PATCH /v1beta/agents/{id}`. You can change the version within the same template (for example, `@v1` to `@v2` or `@latest`), but you cannot switch an agent to a different template ID or detach it from its template. Rolling an existing agent updates `base_agent`, `system_instruction`, `tools`, `agent_config`, and `environment.network` on resume while preserving `/workspace`. However, it does not rewrite creation-time `environment.sources` (`.agents/` files) or `environment.env` inside the existing bound sandbox. Note that `PATCH` and `GET` still echo the new template version's config. To apply updated `.agents/` files or `env`, recreate the agent.

Python

```python
updated = client.agents.update(
    "support-acme-corp",
    template="support-assistant@v2",
)
print(f"Updated {updated.id} to {updated.template}")
```

JavaScript

```javascript
const updated = await client.agents.update("support-acme-corp", {
    template: "support-assistant@v2",
});
console.log(`Updated ${updated.id} to ${updated.template}`);
```

REST

```shell
curl -X PATCH "https://generativelanguage.googleapis.com/v1beta/agents/support-acme-corp" \
  -H "Content-Type: application/json" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -d '{
      "template": "support-assistant@v2"
  }'
```

Java

```java
import com.google.genai.Client;
import com.google.genai.types.HttpOptions;
import com.google.genai.gaos.models.agents.Agent;
import com.google.genai.gaos.models.agents.AgentUpdate;
import com.google.genai.gaos.models.operations.UpdateAgentRequest;

Client client = Client.builder().httpOptions(HttpOptions.builder().apiVersion("v1beta").build()).build();

Agent updated = client.agents.update(UpdateAgentRequest.builder()
    .id("support-acme-corp")
    .body(AgentUpdate.builder().template("support-assistant@v2").build())
    .build()).agent().get();
System.out.println("Updated " + updated.id().orElse("") + " to " + updated.template().orElse(""));
```

Go

```go
package main

import (
    "context"
    "fmt"
    "log"

    "google.golang.org/genai"
    "google.golang.org/genai/interactions/models/agents"
    "google.golang.org/genai/interactions/models/operations"
)

func main() {
    ctx := context.Background()
    client, err := genai.NewClient(ctx, &genai.ClientConfig{HTTPOptions: genai.HTTPOptions{APIVersion: "v1beta"}})
    if err != nil {
        log.Fatal(err)
    }

    res, err := client.Agents.Update(ctx, operations.UpdateAgentRequest{
        ID: "support-acme-corp",
        Body: agents.AgentUpdate{
            Template: genai.Ptr("support-assistant@v2"),
        },
    })
    if err != nil {
        log.Fatal(err)
    }

    fmt.Printf("Updated %s to %s\n", *res.Agent.ID, *res.Agent.Template)
}
```



C#

```csharp
using Google.GenAI;
using Google.GenAI.Interactions.Models.Agents;
using Google.GenAI.Types;

var client = new Client(httpOptions: new HttpOptions { ApiVersion = "v1beta" });

var updated = (await client.Agents.UpdateAsync(
    "support-acme-corp",
    new AgentUpdate { Template = "support-assistant@v2" })).Agent!;

Console.WriteLine($"Updated {updated.Id} to {updated.Template}");
```

### List, get, and delete templates {#manage-templates}

You can list templates in your project, inspect a specific version (`<id>@vN`, `<id>@latest`, or bare `<id>`), and delete a template by bare ID. Deleting a template fails with `FAILED_PRECONDITION` while any agent in the same project still references it.

Python

```python
# List latest version of all templates in the project
templates = client.agents.templates.list()
for t in templates.agent_templates or []:
    print(f"{t.id}: {t.description}")

# Get a specific version (or omit @vN for @latest)
v1 = client.agents.templates.get(id="support-assistant@v1")
print(v1.system_instruction)

# Delete a template (requires no agents referencing it)
client.agents.templates.delete(id="support-assistant")
```

JavaScript

```javascript
// List latest version of all templates in the project
const templates = await client.agents.templates.list();
for (const t of templates.agent_templates ?? []) {
    console.log(`${t.id}: ${t.description}`);
}

// Get a specific version (or omit @vN for @latest)
const v1 = await client.agents.templates.get("support-assistant@v1");
console.log(v1.system_instruction);

// Delete a template (requires no agents referencing it)
await client.agents.templates.delete("support-assistant");
```

REST

```shell
# List latest version of all templates in the project
curl -X GET "https://generativelanguage.googleapis.com/v1beta/agents/templates" \
  -H "x-goog-api-key: $GEMINI_API_KEY"

# Get a specific version (or omit @vN for @latest)
curl -X GET "https://generativelanguage.googleapis.com/v1beta/agents/templates/support-assistant@v1" \
  -H "x-goog-api-key: $GEMINI_API_KEY"

# Delete a template (requires no agents referencing it)
curl -X DELETE "https://generativelanguage.googleapis.com/v1beta/agents/templates/support-assistant" \
  -H "x-goog-api-key: $GEMINI_API_KEY"
```

Java

```java
import com.google.genai.Client;
import com.google.genai.types.HttpOptions;
import com.google.genai.gaos.models.agents.AgentTemplate;
import com.google.genai.gaos.models.operations.DeleteAgentTemplateRequest;
import com.google.genai.gaos.models.operations.GetAgentTemplateRequest;
import com.google.genai.gaos.models.operations.ListAgentTemplatesRequest;
import java.util.List;

Client client = Client.builder().httpOptions(HttpOptions.builder().apiVersion("v1beta").build()).build();

List<AgentTemplate> templates = client.agents.templates()
    .list(ListAgentTemplatesRequest.builder().build())
    .agentTemplateListResponse().get().agentTemplates().orElse(List.of());
for (AgentTemplate t : templates) {
    System.out.println(t.id().orElse("") + ": " + t.description().orElse(""));
}

AgentTemplate v1 = client.agents.templates()
    .get(GetAgentTemplateRequest.builder().id("support-assistant@v1").build())
    .agentTemplate().get();
System.out.println(v1.systemInstruction().orElse(""));

client.agents.templates().delete(DeleteAgentTemplateRequest.builder().id("support-assistant").build());
```

Go

```go
package main

import (
    "context"
    "fmt"
    "log"

    "google.golang.org/genai"
    "google.golang.org/genai/interactions/models/operations"
)

func main() {
    ctx := context.Background()
    client, err := genai.NewClient(ctx, &genai.ClientConfig{HTTPOptions: genai.HTTPOptions{APIVersion: "v1beta"}})
    if err != nil {
        log.Fatal(err)
    }

    listRes, err := client.Agents.Templates.List(ctx, operations.ListAgentTemplatesRequest{})
    if err != nil {
        log.Fatal(err)
    }
    if listRes.AgentTemplateListResponse != nil {
        for _, t := range listRes.AgentTemplateListResponse.AgentTemplates {
            id, desc := "", ""
            if t.ID != nil {
                id = *t.ID
            }
            if t.Description != nil {
                desc = *t.Description
            }
            fmt.Printf("%s: %s\n", id, desc)
        }
    }

    getRes, err := client.Agents.Templates.Get(ctx, operations.GetAgentTemplateRequest{
        ID: "support-assistant@v1",
    })
    if err != nil {
        log.Fatal(err)
    }
    if getRes.AgentTemplate != nil && getRes.AgentTemplate.SystemInstruction != nil {
        fmt.Println(*getRes.AgentTemplate.SystemInstruction)
    }

    _, err = client.Agents.Templates.Delete(ctx, operations.DeleteAgentTemplateRequest{
        ID: "support-assistant",
    })
    if err != nil {
        log.Fatal(err)
    }
}
```



C#

```csharp
using Google.GenAI;
using Google.GenAI.Interactions.Models.Agents;
using Google.GenAI.Types;

var client = new Client(httpOptions: new HttpOptions { ApiVersion = "v1beta" });

var listRes = await client.Agents.Templates.ListAsync();
foreach (var t in listRes.AgentTemplateListResponse?.AgentTemplates ?? new List<AgentTemplate>())
{
    Console.WriteLine($"{t.Id}: {t.Description}");
}

var v1 = (await client.Agents.Templates.GetAsync("support-assistant@v1")).AgentTemplate!;
Console.WriteLine(v1.SystemInstruction);

await client.Agents.Templates.DeleteAsync("support-assistant");
```

## Manage agents {#manage-agents}

You can list, get, update, and delete managed agents.

### List agents {#list-agents}

Pass the optional `template` query parameter to filter agents instantiated from a specific template: a bare `<id>` matches any version, `<id>@vN` matches agents pinned to that version, and `<id>@latest` matches agents tracking the latest version.

Python

```python
agents = client.agents.list(template="support-assistant")
for a in agents.agents or []:
    print(f"{a.id}: {a.description} (env={a.environment_id})")
```

JavaScript

```javascript
const agents = await client.agents.list({ template: "support-assistant" });
if (agents.agents) {
    for (const a of agents.agents) {
        console.log(`${a.id}: ${a.description} (env=${a.environment_id})`);
    }
}
```

REST

```shell
curl -X GET "https://generativelanguage.googleapis.com/v1beta/agents?template=support-assistant" \
  -H "x-goog-api-key: $GEMINI_API_KEY"
```

Java

```java
import com.google.genai.Client;
import com.google.genai.types.HttpOptions;
import com.google.genai.gaos.models.agents.Agent;
import com.google.genai.gaos.models.operations.ListAgentsRequest;
import java.util.List;

Client client = Client.builder().httpOptions(HttpOptions.builder().apiVersion("v1beta").build()).build();

List<Agent> agents = client.agents
    .list(ListAgentsRequest.builder().template("support-assistant").build())
    .agentListResponse().get().agents().orElse(List.of());
for (Agent a : agents) {
    System.out.println(a.id().orElse("") + ": " + a.description().orElse(""));
}
```

Go

```go
package main

import (
    "context"
    "fmt"
    "log"

    "google.golang.org/genai"
    "google.golang.org/genai/interactions/models/operations"
)

func main() {
    ctx := context.Background()
    client, err := genai.NewClient(ctx, &genai.ClientConfig{HTTPOptions: genai.HTTPOptions{APIVersion: "v1beta"}})
    if err != nil {
        log.Fatal(err)
    }

    res, err := client.Agents.List(ctx, operations.ListAgentsRequest{
        Template: genai.Ptr("support-assistant"),
    })
    if err != nil {
        log.Fatal(err)
    }

    if res.AgentListResponse != nil {
        for _, a := range res.AgentListResponse.Agents {
            desc := ""
            if a.Description != nil {
                desc = *a.Description
            }
            fmt.Printf("%s: %s\n", *a.ID, desc)
        }
    }
}
```



C#

```csharp
using Google.GenAI;
using Google.GenAI.Interactions.Models.Agents;
using Google.GenAI.Interactions.Models.Requests;
using Google.GenAI.Types;

var client = new Client(httpOptions: new HttpOptions { ApiVersion = "v1beta" });

var response = await client.Agents.ListAsync(new ListAgentsOptions { Template = "support-assistant" });
foreach (var a in response.AgentListResponse?.Agents ?? new List<Agent>())
{
    Console.WriteLine($"{a.Id}: {a.Description}");
}
```

### Update an agent {#update-agent}

Use `PATCH /v1beta/agents/{id}` to update a standalone agent's `description`, `base_agent`, `system_instruction`, `tools`, or `agent_config`, or to roll a templated agent to a different template version. `update_mask` is optional: omitting it merges populated fields. Pass `update_mask` to clear fields or target specific subpaths. An agent's bound `environment_id` cannot be changed after creation.

Python

```python
updated = client.agents.update(
    "data-analyst",
    system_instruction="You are a data analyst. Export both CSV and PDF reports.",
)
print(f"Updated agent: {updated.id}")
```

JavaScript

```javascript
const updated = await client.agents.update("data-analyst", {
    system_instruction: "You are a data analyst. Export both CSV and PDF reports.",
});
console.log(`Updated agent: ${updated.id}`);
```

REST

```shell
curl -X PATCH "https://generativelanguage.googleapis.com/v1beta/agents/data-analyst" \
  -H "Content-Type: application/json" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -d '{
      "system_instruction": "You are a data analyst. Export both CSV and PDF reports."
  }'
```

Java

```java
import com.google.genai.Client;
import com.google.genai.types.HttpOptions;
import com.google.genai.gaos.models.agents.Agent;
import com.google.genai.gaos.models.agents.AgentUpdate;
import com.google.genai.gaos.models.operations.UpdateAgentRequest;

Client client = Client.builder().httpOptions(HttpOptions.builder().apiVersion("v1beta").build()).build();

Agent updated = client.agents.update(UpdateAgentRequest.builder()
    .id("data-analyst")
    .body(AgentUpdate.builder()
        .systemInstruction("You are a data analyst. Export both CSV and PDF reports.")
        .build())
    .build()).agent().get();
System.out.println("Updated agent: " + updated.id().orElse(""));
```

Go

```go
package main

import (
    "context"
    "fmt"
    "log"

    "google.golang.org/genai"
    "google.golang.org/genai/interactions/models/agents"
    "google.golang.org/genai/interactions/models/operations"
)

func main() {
    ctx := context.Background()
    client, err := genai.NewClient(ctx, &genai.ClientConfig{HTTPOptions: genai.HTTPOptions{APIVersion: "v1beta"}})
    if err != nil {
        log.Fatal(err)
    }

    res, err := client.Agents.Update(ctx, operations.UpdateAgentRequest{
        ID: "data-analyst",
        Body: agents.AgentUpdate{
            SystemInstruction: genai.Ptr("You are a data analyst. Export both CSV and PDF reports."),
        },
    })
    if err != nil {
        log.Fatal(err)
    }

    fmt.Printf("Updated agent: %s\n", *res.Agent.ID)
}
```



C#

```csharp
using Google.GenAI;
using Google.GenAI.Interactions.Models.Agents;
using Google.GenAI.Types;

var client = new Client(httpOptions: new HttpOptions { ApiVersion = "v1beta" });

var updated = (await client.Agents.UpdateAsync(
    "data-analyst",
    new AgentUpdate
    {
        SystemInstruction = "You are a data analyst. Export both CSV and PDF reports.",
    })).Agent!;

Console.WriteLine($"Updated agent: {updated.Id}");
```

### Get an agent {#get-agent}

Python

```python
agent = client.agents.get(id="data-analyst")
print(agent)
```

JavaScript

```javascript
const agent = await client.agents.get("data-analyst");
console.log(agent);
```

REST

```shell
curl -X GET "https://generativelanguage.googleapis.com/v1beta/agents/data-analyst" \
  -H "x-goog-api-key: $GEMINI_API_KEY"
```

Java

```java
import com.google.genai.Client;
import com.google.genai.types.HttpOptions;
import com.google.genai.gaos.models.agents.Agent;

Client client = Client.builder().httpOptions(HttpOptions.builder().apiVersion("v1beta").build()).build();

Agent agent = client.agents.get("data-analyst").agent().get();
System.out.println(agent);
```

Go

```go
package main

import (
    "context"
    "fmt"
    "log"

    "google.golang.org/genai"
    "google.golang.org/genai/interactions/models/operations"
)

func main() {
    ctx := context.Background()
    client, err := genai.NewClient(ctx, &genai.ClientConfig{HTTPOptions: genai.HTTPOptions{APIVersion: "v1beta"}})
    if err != nil {
        log.Fatal(err)
    }

    res, err := client.Agents.Get(ctx, operations.GetAgentRequest{
        ID: "data-analyst",
    })
    if err != nil {
        log.Fatal(err)
    }

    fmt.Printf("%+v\n", res.Agent)
}
```



C#

```csharp
using Google.GenAI;
using Google.GenAI.Types;

var client = new Client(httpOptions: new HttpOptions { ApiVersion = "v1beta" });

var agent = (await client.Agents.GetAsync("data-analyst")).Agent!;
Console.WriteLine(agent.Id);
```

### Delete an agent {#delete-agent}

Deleting a stateful agent (created with `environment` or `template`) permanently deletes the agent, its owned environment (`environment_id`), and any triggers attached to it. Past interaction records remain available.

Python

```python
client.agents.delete(id="data-analyst")
```

JavaScript

```javascript
await client.agents.delete("data-analyst");
```

REST

```shell
curl -X DELETE "https://generativelanguage.googleapis.com/v1beta/agents/data-analyst" \
  -H "x-goog-api-key: $GEMINI_API_KEY"
```

Java

```java
import com.google.genai.Client;
import com.google.genai.types.HttpOptions;

Client client = Client.builder().httpOptions(HttpOptions.builder().apiVersion("v1beta").build()).build();

client.agents.delete("data-analyst");
```

Go

```go
package main

import (
    "context"
    "log"

    "google.golang.org/genai"
    "google.golang.org/genai/interactions/models/operations"
)

func main() {
    ctx := context.Background()
    client, err := genai.NewClient(ctx, &genai.ClientConfig{HTTPOptions: genai.HTTPOptions{APIVersion: "v1beta"}})
    if err != nil {
        log.Fatal(err)
    }

    _, err = client.Agents.Delete(ctx, operations.DeleteAgentRequest{
        ID: "data-analyst",
    })
    if err != nil {
        log.Fatal(err)
    }
}
```



C#

```csharp
using Google.GenAI;
using Google.GenAI.Types;

var client = new Client(httpOptions: new HttpOptions { ApiVersion = "v1beta" });

await client.Agents.DeleteAsync("data-analyst");
```

## Migrating from `base_environment` {#migrating-from-base-environment}

`Agent.base_environment` is deprecated on `v1beta` and scheduled for removal on **January 15, 2027**. During the transition period, legacy `base_environment` continues to work with its existing per-invocation fork behavior alongside the new `environment` and `template` fields (you cannot combine them on the same `agents.create` call).

> **Warning:**
> 
> **Check your isolation model before renaming `base_environment` to `environment`:** Legacy `base_environment` forked a fresh sandbox on every interaction. The new `environment` field binds **one persistent sandbox** to the agent across interactions. If multiple end users invoke the same agent, do not rename `base_environment` to `environment` in place, because those users would share the same filesystem. Move that definition to an **Agent Template** and create one agent per user or session instead.

| Legacy pattern (`base_environment`) | New pattern (before January 15, 2027) | Invocation change |
| :--- | :--- | :--- |
| Single-user or internal persistent agent | Replace `base_environment` with `environment` on `agents.create` and read `agent.environment_id`. | Omit `environment` on `interactions.create` to resume the agent's persistent sandbox automatically. |
| Shared definition used across multiple users or tenants | Move the definition to `agents.templates.create` (using `environment`) and call `agents.create(id=..., template="<id>@v1")` per user or tenant. | Call `interactions.create(agent=user_agent_id, ...)` without `environment`. Each user gets an isolated persistent sandbox. |
| Stateless one-off runs needing a clean sandbox every turn | Move the definition to an [Agent template](/docs/custom-agents#agent-templates) and pass `environment="remote"` on `interactions.create`, or pass inline `system_instruction` and an explicit inline `environment` (including `sources` and `network` rules) on each `interactions.create` call. | Pass `environment="remote"` on a templated agent to create a fresh sandbox that preserves template `sources`, `env`, and `network` rules. Note that passing `environment="remote"` on a standalone agent created with `environment` creates an empty sandbox that drops its initial `sources` and `network` restrictions. |

## Agent definition reference {#agent-definition-reference}

| Field | Type | Required | Description |
| :--- | :--- | :--- | :--- |
| `id` | string | Yes | Unique agent identifier within the Google Cloud project (max 128 characters). Cannot be `"templates"` or start with reserved prefixes. See [Agent ID restrictions](/docs/custom-agents#agent-id-restrictions). |
| `description` | string | No | Human-readable description of the agent. |
| `base_agent` | string | Yes (unless `template` is set) | Base agent ID (for example, `antigravity-preview-09-2026`). Inherited when creating from a `template`. |
| `agent_config` | object | No | Configuration for the base agent, including model selection (`{"type": "antigravity", "model": "gemini-helium"}`). Defaults to `gemini-helium` if omitted. For named agents, you can override `model` at interaction time, but not other `agent_config` fields. |
| `system_instruction` | string | No | System prompt defining behavior and persona. |
| `tools` | array | No | Tools the agent can use. If omitted or empty (`[]`), defaults to `code_execution`, `google_search`, and `url_context`. Supported tools include `code_execution`, `google_search` (`web_search` only), `url_context`, `mcp_server`, and custom `function` definitions. |
| `template` | string | No | Template reference to instantiate the agent from (`<id>@vN`, `<id>@latest`, or bare `<id>`, which normalizes to `<id>@latest`). Mutually exclusive with `environment`, `base_environment`, and inherited configuration fields on create. |
| `environment` | string or object | No | **Input only.** Environment config (`{"type": "remote", ...}`) or existing ready `ON_DEMAND` environment ID without network egress `credential` or `transform` rules to copy when creating a stateful agent. Mutually exclusive with `template` and `base_environment`. Cannot be changed after create. |
| `environment_id` | string | Output only | ID of the persistent environment provisioned and bound to this agent at create time. Not populated for `self_hosted` templates. |
| `base_environment` | string or object | No | **Deprecated (removal January 15, 2027).** Legacy per-turn forked environment definition. Migrate to `environment` or [Agent templates](/docs/custom-agents#agent-templates). |

## Agent template reference {#agent-template-reference}

| Field | Type | Required | Description |
| :--- | :--- | :--- | :--- |
| `id` | string | No | Template slug on create (for example, `support-assistant`; auto-generated if omitted). Responses include the version suffix (`support-assistant@v1`). |
| `description` | string | No | Human-readable description of the template. |
| `base_agent` | string | Yes (unless `from_agent` is set) | Base agent ID (for example, `antigravity-preview-09-2026`). |
| `agent_config` | object | No | Configuration for the base agent (`{"type": "antigravity", "model": "gemini-helium"}`). |
| `system_instruction` | string | No | System prompt inherited by agents created from this template. |
| `tools` | array | No | Tools inherited by agents created from this template. |
| `environment` | object | No | Remote environment configuration (`{"type": "remote", "sources": [...], "network": {...}}`) provisioned for each agent instantiated from this template. |
| `from_agent` | string | No | **Input only (create only).** ID of an existing agent to snapshot into `@v1`. Copies `base_agent`, `agent_config`, `system_instruction`, and `tools`, including any `mcp_server` `credential` references or inline authentication `headers` (redacted on read). Also copies `.agents/` sources when stored on the agent version config for templated or legacy `base_environment` agents. Standalone agents created with `environment` omit `.agents/`. The API always excludes `/workspace`, `environment.env`, and the entire `environment.network` block, including non-secret allowlist domains. Cannot be combined with `base_agent`, `agent_config`, `system_instruction`, `tools`, or `environment`. |
| `create_time` | timestamp | Output only | Timestamp when this template version was created. |

### Agent ID restrictions {#agent-id-restrictions}

When creating a managed agent or agent template, the `id` you specify must follow these rules:

* It must be unique to your Google Cloud project, non-empty (on `POST /v1beta/agents`), at most 128 characters, and must not contain `/`. Avoid spaces or `@` characters in agent IDs so they do not require URL-encoding or look like template version references (`<id>@vN`).
* For managed agents, it must **not** be the exact reserved ID `templates` (which collides with `/v1beta/agents/templates`).
* It must **not** start with any of the following reserved prefixes (case-insensitive), otherwise creation will fail:
  *   `antigravity-`
  *   `veo-`
  *   `omni-`
  *   `lyria-`
  *   `imagen-`
  *   `gemma-`
  *   `gemini-`
  *   `google-`
  *   `youtube-`
  *   `android-`
  *   `chrome-`
  *   `pixel-`
  *   `waze-`
  *   `fitbit-`
  *   `nest-`
  *   `kaggle-`
  *   `gcp-`
  *   `aistudio-`


## Iteration workflow {#iteration-workflow}

1. **Prototype** with the base Antigravity agent. Pass `system_instruction` and `environment` sources inline and iterate interactively.
2. **Create a stateful agent** with `agents.create` using `environment` (from sources or by copying a configured sandbox). Keep talking to it by ID without tracking `environment_id`.
3. **Promote to a template** when the agent is ready for multiple users or tenants using `agents.templates.create`. Pass `environment` directly if the template needs `.agents/` sources or `network` rules, or snapshot an agent with `from_agent` and add `environment` via `agents.templates.update` if the source agent used `environment`.
4. **Instantiate and roll out versions**: Create isolated per-user agents with `agents.create(template="<id>@v1")`, publish new immutable versions with `agents.templates.update`, and roll pinned agents forward with `agents.update`.

## Limitations {#limitations}

* **Preview status (`v1beta` only) and minimum SDK versions**: Managed agents and agent templates are available on `v1beta` only. Published SDKs default to `v1`, so configure your client with `api_version="v1beta"`. Full support for stateful agent environments and templates requires Python `google-genai >= 3.9.0`, JavaScript `@google/genai >= 3.9.0`, Java `com.google.genai:google-genai >= 2.9.0` (`@BetaApi`, not available on Android), Go `google.golang.org/genai >= v1.82.0`, or C# `Google.GenAI >= 2.6.0`.
*   **Base agent and models**: Only `antigravity-preview-09-2026` is supported
    as `base_agent`. Supported model options in `agent_config` are
    `gemini-helium` (default), `gemini-4-hydrogen`, `gemini-4-carbon`,
    `gemini-4-neon`, `gemini-3.8-flash`, `gemini-3.6-flash`, and
    `gemini-3.5-flash-lite`. For named agents, you can override
    `agent_config.model` at interaction time, but not other `agent_config`
    fields. The API does not validate `agent_config.model` during
    `agents.create` or `agents.templates.create`. Unsupported model IDs fail
    with `404 NOT_FOUND` at interaction time.
* **Template versioning**: Templates create immutable versions (`@v1`, `@v2`, ...) on update, and you can retrieve specific versions via `GET /v1beta/agents/templates/{id}@vN`. A dedicated version-listing endpoint is not yet available.
* **Environment idle expiration**: The platform deletes on-demand (`ON_DEMAND`) agent environments after 7 days of inactivity, including persistent environments bound to stateful and templated agents. Because `environment_id` is immutable and is not automatically re-provisioned, invoking an expired agent without `environment` returns `404 NOT_FOUND`. Delete and recreate the agent to recover. For a fresh throwaway sandbox, pass `environment="remote"` on templated agents, or pass an explicit `environment` object on standalone agents to preserve `network` restrictions, `sources`, and `env`.
* **No subagent nesting**: Subagent delegation is not yet supported.
* **Project limits**: Up to 50,000 managed agents and 1,000 agent templates per project.

## What's next {#whats-next}

* [Agents Overview](/docs/agents): Learn about the core concepts of managed agents.
* [Quickstart](/docs/managed-agents-quickstart): Start building with multi-turn conversations and streaming.
* [Antigravity Agent](/docs/antigravity-agent): Explore capabilities, tools, and pricing for the default agent.
* [Agent Environments](/docs/agent-environment): Configure sandboxes, sources, and networking.
* [Credentials](/docs/agent-credentials): Store secrets and inject authentication headers through the egress proxy.
* [Hooks](/docs/agent-hooks): Intercept tool calls with deterministic command and HTTP hooks.
* [Managed Agents API on Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/managed-agents): For creating agents with built-in organizational governance.

