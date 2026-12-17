> ## AI Agent Context
> - Full documentation index: https://aistudio.google.com/llms.txt
> - Gemini Docs MCP server (consistent live info): https://gemini-api-docs-mcp.dev
> - Coding agent skills & setup guide: https://aistudio.google.com/docs/coding-agents.md
> - Step-by-step agent setup instructions: https://aistudio.google.com/docs/agent-setup-prompt.md

# Deleting an interaction

> **Note:**
> 
> You are viewing the beta version of the Interactions API. Endpoints are under `/v1beta/`. The stable [v1 version](/api-reference/interactions-api/delete-interaction?api-version=v1) is also available.

`DELETE` `https://generativelanguage.googleapis.com/v1beta/interactions/{id}`

Deletes the interaction by id.

## Parameters {#parameters .hide-from-toc}

**api_version**: required `string`

API version for request routing.

**id**: required `string`

The unique identifier of the interaction to delete.

**interactionsId**: required `string`

The name of the interaction to delete.

**Example request** {.example-heading}

REST

```sh
curl -X DELETE "https://generativelanguage.googleapis.com/v1beta/interactions/$INTERACTION_ID" \
  -H "x-goog-api-key: $GEMINI_API_KEY"
```

Python

```python
from google import genai

client = genai.Client()


client.interactions.delete(id=created.id)
print("Interaction deleted successfully.")
```

JavaScript

```javascript
import {GoogleGenAI} from '@google/genai';

const ai = new GoogleGenAI({});


await ai.interactions.delete(created.id);
console.log('Interaction deleted successfully.');
```

Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.interactions.Interaction;

Client client = new Client();


client.interactions.delete(interactionId);
System.out.println("Interaction deleted successfully.");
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
    client, err := genai.NewClient(ctx, nil)
    if err != nil {
        log.Fatal(err)
    }


    req := operations.DeleteInteractionRequest{
        ID: interactionID,
    }

    _, err = client.Interactions.Delete(
        ctx,
        req,
    )
    if err != nil {
        log.Fatal(err)
    }

    fmt.Println("Interaction deleted successfully.")
}
```

C#

```csharp
using System;
using Google.GenAI;

var client = new Client();


await client.Interactions.DeleteAsync(interactionId);
Console.WriteLine("Interaction deleted successfully.");
```

## Response {#response .hide-from-toc}

Empty response.

