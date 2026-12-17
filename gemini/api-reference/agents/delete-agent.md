> ## AI Agent Context
> - Full documentation index: https://aistudio.google.com/llms.txt
> - Gemini Docs MCP server (consistent live info): https://gemini-api-docs-mcp.dev
> - Coding agent skills & setup guide: https://aistudio.google.com/docs/coding-agents.md
> - Step-by-step agent setup instructions: https://aistudio.google.com/docs/agent-setup-prompt.md

# Deleting an agent

> **Note:**
> 
> This API is in Beta. Endpoints are under `/v1beta/`.

`DELETE` `https://generativelanguage.googleapis.com/v1beta/agents/{agentsId}`

Deletes an Agent.

## Parameters {#parameters .hide-from-toc}

**agentsId**: required `string`

The name of the agent to delete.

**Example request** {.example-heading}

REST

```sh
curl -X DELETE https://generativelanguage.googleapis.com/v1beta/agents/ag_abc123 \
  -H "x-goog-api-key: $GEMINI_API_KEY"
```

Python

```python
import uuid
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})


client.agents.delete(agent_id)
print("Agent deleted successfully.")
```

JavaScript

```javascript
import {GoogleGenAI} from '@google/genai';

const ai = new GoogleGenAI({apiVersion: 'v1beta'});


await ai.agents.delete(agentId);
console.log('Agent deleted successfully.');
```

Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.agents.Agent;
import com.google.genai.types.HttpOptions;

Client client =
    Client.builder().httpOptions(HttpOptions.builder().apiVersion("v1beta").build()).build();


client.agents.delete(agentId);
System.out.println("Agent deleted successfully.");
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
    client, err := genai.NewClient(ctx, &genai.ClientConfig{
        HTTPOptions: genai.HTTPOptions{APIVersion: "v1beta"},
    })
    if err != nil {
        log.Fatal(err)
    }


    _, err = client.Agents.Delete(ctx, operations.DeleteAgentRequest{ID: agentID})
    if err != nil {
        log.Fatal(err)
    }
    fmt.Println("Agent deleted successfully.")
}
```

C#

```csharp
using System;
using Google.GenAI;
using Google.GenAI.Interactions.Models.Agents;
using HttpOptions = Google.GenAI.Types.HttpOptions;

var client = new Client(httpOptions: new HttpOptions { ApiVersion = "v1beta" });


await client.Agents.DeleteAsync(agentId);
Console.WriteLine("Agent deleted successfully.");
```

## Response {#response .hide-from-toc}

