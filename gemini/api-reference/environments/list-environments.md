> ## AI Agent Context
> - Full documentation index: https://aistudio.google.com/llms.txt
> - Gemini Docs MCP server (consistent live info): https://gemini-api-docs-mcp.dev
> - Coding agent skills & setup guide: https://aistudio.google.com/docs/coding-agents.md
> - Step-by-step agent setup instructions: https://aistudio.google.com/docs/agent-setup-prompt.md

# Listing environments

> **Note:**
> 
> This API is in Beta. Endpoints are under `/v1beta/`.

`GET` `https://generativelanguage.googleapis.com/v1beta/environments`

Lists environments.

## Parameters {#parameters .hide-from-toc}

**mode**: `string enum`

Optional. Filter environments by compute lifecycle mode.

Possible values:

- `on_demand`
- `self_hosted`

**page_size**: `integer`

Optional. Maximum number of environments to return. If unspecified, defaults to 50. Maximum is 1000.

**page_token**: `string`

Optional. Pagination token.

**Example request** {.example-heading}

REST

```sh
curl -X GET https://generativelanguage.googleapis.com/v1beta/environments \
  -H "x-goog-api-key: $GEMINI_API_KEY"
```

Python

```python
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})
response = client.environments.list()
for environment in response.environments or []:
  print(environment.id)
```

JavaScript

```javascript
import {GoogleGenAI} from '@google/genai';

const ai = new GoogleGenAI({apiVersion: 'v1beta'});
const response = await ai.environments.list();
for (const env of response.environments ?? []) {
  console.log(env.id);
}
```

Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.environments.Environment;
import com.google.genai.gaos.models.operations.ListEnvironmentsResponse;
import com.google.genai.types.HttpOptions;
import java.util.List;

Client client =
    Client.builder().httpOptions(HttpOptions.builder().apiVersion("v1beta").build()).build();
ListEnvironmentsResponse response = client.environments.listEnvironmentsDirect();
for (com.google.genai.gaos.models.environments.Environment env :
    response.listEnvironmentsResponse().flatMap(res -> res.environments()).orElse(List.of())) {
  System.out.println(env.id().orElse(""));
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
    client, err := genai.NewClient(ctx, &genai.ClientConfig{
        HTTPOptions: genai.HTTPOptions{APIVersion: "v1beta"},
    })
    if err != nil {
        log.Fatal(err)
    }

    res, err := client.Environments.ListEnvironments(ctx, operations.ListEnvironmentsRequest{})
    if err != nil {
        log.Fatal(err)
    }

    if res.ListEnvironmentsResponse != nil {
        for _, env := range res.ListEnvironmentsResponse.Environments {
            if env.ID != "" {
                fmt.Println(env.ID)
            }
        }
    }
}
```

C#

```csharp
using System;
using Google.GenAI;
using HttpOptions = Google.GenAI.Types.HttpOptions;

var client = new Client(httpOptions: new HttpOptions { ApiVersion = "v1beta" });
var response = await client.Environments.ListEnvironmentsAsync();
foreach (var environment in response.ListEnvironmentsResponseValue?.Environments ?? [])
{
    Console.WriteLine(environment.Id);
}
```

## Response {#response .hide-from-toc}

**environments**: [`Environment`](/api-reference/environments/list-environments#Resource:Environment) `array`

Environments belonging to the provided project.

**next_page_token**: `string`

Pagination token.

## Resources {#resources .hide-from-toc}

### Environment {#Resource:Environment .hide-from-toc}

An execution environment for an agent.

**Properties:**

**id**: required `string`

Output only. The ID of the environment.

**sources**: `Source array`

Sources to be mounted into the environment.

**type**: `string enum`

Possible values:

- `gcs`: A Cloud Storage bucket.
- `inline`: Inline content.
- `repository`: A generic repository. The protocol prefix in the source URL identifies the provider (e.g., github://, gcs://).

**source**: `string`

The source of the environment. For Cloud Storage, this is the Cloud Storage path. For GitHub, this is the GitHub path.

**target**: `string`

Where the source should appear in the environment.

**content**: `string`

The inline content if `type` is `INLINE`.

**encoding**: `string`

Optional encoding for inline content (e.g. `base64`).

**created**: `string`

Output only. The time at which the environment was created in ISO 8601 format (YYYY-MM-DDThh:mm:ssZ).

**updated**: `string`

Output only. The time at which the environment was last updated in ISO 8601 format (YYYY-MM-DDThh:mm:ssZ).

**last_accessed**: `string`

Output only. The time at which the environment was last accessed in ISO 8601 format (YYYY-MM-DDThh:mm:ssZ).

**status**: `string enum`

Output only. The status of the environment container.

Possible values:

- `active`: Output only. The status of the environment container.
- `expired`: Output only. The status of the environment container.

**network**: `EnvironmentNetworkEgressAllowlist` or `string enum`

Network configuration for the environment.

**Possible Types:** {.api-ref-label}

**EnvironmentNetworkEgressAllowlist**

Network egress configuration for the environment.

**allowlist**: `EgressRule array` or `string enum`

List of allowed domains and their configurations. Set to `"disabled"` to block all network egress.

**Possible Types:** {.api-ref-label}

**EgressRule array**

A single domain allowlist rule with optional header injection.

**domain**: required `string`

Domain to allow outbound requests to. Supports wildcards (e.g. '*.googleapis.com'). Use '*' to allow all domains.

**transform**: `object`

Headers to inject into requests matching this rule. Key: header name (e.g., "Authorization"). Value: header value (e.g., "Bearer your-token").

**credential**: `string`

Optional. Reference to a server-managed Credential resource by ID.

**string enum**

Possible values:

- `disabled`: All network egress is blocked.

**string enum**

Possible values:

- `disabled`: All network egress is blocked.

**file_count**: `string`

Output only. The number of files in the environment, output only.

**size_bytes**: `string`

Output only. The total size of the environment files in bytes, output only.

**mode**: `string enum`

Output only. The compute lifecycle mode for this environment.

Possible values:

- `on_demand`: Output only. The compute lifecycle mode for this environment.
- `self_hosted`: Output only. The compute lifecycle mode for this environment.

**custom_config**: `object`

Output only. Arbitrary customer-defined JSON configuration passed through to the self-hosted environment poller. Only populated for `self_hosted` environments when configured.

**environment_key**: `string`

Output only. Secret token generated upon environment creation for self_hosted environments. Used by the self-hosted sandbox daemon to authenticate polling and streaming requests. Only returned when the environment is created; omitted when getting or listing environments later.

