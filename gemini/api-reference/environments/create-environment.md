> ## AI Agent Context
> - Full documentation index: https://aistudio.google.com/llms.txt
> - Gemini Docs MCP server (consistent live info): https://gemini-api-docs-mcp.dev
> - Coding agent skills & setup guide: https://aistudio.google.com/docs/coding-agents.md
> - Step-by-step agent setup instructions: https://aistudio.google.com/docs/agent-setup-prompt.md

# Creating an environment

> **Note:**
> 
> This API is in Beta. Endpoints are under `/v1beta/`.

`POST` `https://generativelanguage.googleapis.com/v1beta/environments`

Creates an environment.

## Request Body {#request-body .hide-from-toc}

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

**env**: `object` or `string`

Environment variables to set in the sandbox environment.

**Possible Types:** {.api-ref-label}

**string**

A direct string value.

**mode**: `string enum`

The compute lifecycle mode for this environment.

Possible values:

- `on_demand`: The compute lifecycle mode for this environment.
- `self_hosted`: The compute lifecycle mode for this environment.

**custom_config**: `object`

Optional. Arbitrary customer-defined JSON configuration passed through to the self-hosted environment poller. Only supported when `mode` is `SELF_HOSTED`.

**from_environment**: `string`

Optional. The source environment to copy/fork from. Format: `environments/{environment_id}` or `{environment_id}`. When specified, `sources` and `env` must be empty.

**system_instruction**: `string`

Optional. System instruction applied to interactions running in this environment. Only supported for `SELF_HOSTED` environments, where it is recommended.

**Example request** {.example-heading}

Create

REST

```sh
curl -X POST https://generativelanguage.googleapis.com/v1beta/environments \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "sources": [{
      "type": "inline",
      "target": "main.py",
      "content": "print(\"Hello, World!\")"
    }]
  }'
```

Python

```python
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})
environment = client.environments.create(
    sources=[{
        "type": "inline",
        "target": "main.py",
        "content": "print('Hello, World!')",
    }]
)
print(environment.id)
```

JavaScript

```javascript
import {GoogleGenAI} from '@google/genai';

const ai = new GoogleGenAI({apiVersion: 'v1beta'});
const environment = await ai.environments.create({
  sources: [
    {
      type: 'inline',
      target: 'main.py',
      content: "print('Hello, World!')",
    },
  ],
});
if (!environment.id) {
  throw new Error('Environment creation failed: ID is undefined');
}
console.log(environment.id);
```

Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.environments.CreateEnvironmentRequest;
import com.google.genai.gaos.models.environments.Environment;
import com.google.genai.gaos.models.interactions.Source;
import com.google.genai.gaos.models.interactions.SourceType;
import com.google.genai.types.HttpOptions;
import java.util.List;

Client client =
    Client.builder().httpOptions(HttpOptions.builder().apiVersion("v1beta").build()).build();
CreateEnvironmentRequest request =
    CreateEnvironmentRequest.builder()
        .sources(
            List.of(
                Source.builder()
                    .type(SourceType.INLINE)
                    .target("main.py")
                    .content("print('Hello, World!')")
                    .build()))
        .build();
com.google.genai.gaos.models.environments.Environment environment =
    client.environments.createEnvironment(request).environment().orElseThrow();
System.out.println(environment.id().orElse(""));
```

Go

```go
package main

import (
    "context"
    "fmt"
    "log"
    "google.golang.org/genai"
    gaos_environments "google.golang.org/genai/interactions/models/environments"
    gaos_interactions "google.golang.org/genai/interactions/models/interactions"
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

    req := operations.CreateEnvironmentRequest{
        Body: gaos_environments.CreateEnvironmentRequest{
            Sources: []gaos_interactions.Source{
                {
                    Type:    genai.Ptr(gaos_interactions.SourceTypeInline),
                    Target:  genai.Ptr("main.py"),
                    Content: genai.Ptr("print('Hello, World!')"),
                },
            },
        },
    }

    res, err := client.Environments.CreateEnvironment(ctx, req)
    if err != nil {
        log.Fatal(err)
    }

    if res.Environment != nil && res.Environment.ID != "" {
        fmt.Println(res.Environment.ID)

    }
}
```

C#

```csharp
using System;
using Google.GenAI;
using Google.GenAI.Interactions.Models.Environments;
using Google.GenAI.Interactions.Models.Interactions;
using HttpOptions = Google.GenAI.Types.HttpOptions;

var client = new Client(httpOptions: new HttpOptions { ApiVersion = "v1beta" });
var response = await client.Environments.CreateEnvironmentAsync(new CreateEnvironmentRequest
{
    Sources =
    [
        new Source
        {
            Type = SourceType.Inline,
            Target = "main.py",
            Content = "print('Hello, World!')",
        },
    ],
});
var envId = response.EnvironmentResource?.Id;
Console.WriteLine(envId);
```

Copy

REST

```sh
curl -X POST https://generativelanguage.googleapis.com/v1beta/environments \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "from_environment": "environments/env_abc123"
  }'
```

Python

```python
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})


environment = client.environments.create(
    from_environment=source_env.id,
)
print(environment.id)
```

JavaScript

```javascript
import {GoogleGenAI} from '@google/genai';

const ai = new GoogleGenAI({apiVersion: 'v1beta'});


const environment = await ai.environments.create({
  from_environment: sourceEnv.id,
});
if (!environment.id) {
  throw new Error('Environment creation failed: ID is undefined');
}
console.log(environment.id);
```

Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.environments.CreateEnvironmentRequest;
import com.google.genai.gaos.models.environments.Environment;
import com.google.genai.types.HttpOptions;

Client client =
    Client.builder().httpOptions(HttpOptions.builder().apiVersion("v1beta").build()).build();


CreateEnvironmentRequest request =
    CreateEnvironmentRequest.builder().fromEnvironment(sourceEnvId).build();
com.google.genai.gaos.models.environments.Environment environment =
    client.environments.createEnvironment(request).environment().orElseThrow();
System.out.println(environment.id().orElse(""));
```

Go

```go
package main

import (
    "context"
    "fmt"
    "log"
    "google.golang.org/genai"
    gaos_environments "google.golang.org/genai/interactions/models/environments"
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


    res, err := client.Environments.CreateEnvironment(ctx, operations.CreateEnvironmentRequest{
        Body: gaos_environments.CreateEnvironmentRequest{
            FromEnvironment: genai.Ptr(sourceEnvID),
        },
    })
    if err != nil {
        log.Fatal(err)
    }

    if res.Environment != nil && res.Environment.ID != "" {
        fmt.Println(res.Environment.ID)

    }
}
```

C#

```csharp
using System;
using Google.GenAI;
using Google.GenAI.Interactions.Models.Environments;
using HttpOptions = Google.GenAI.Types.HttpOptions;

var client = new Client(httpOptions: new HttpOptions { ApiVersion = "v1beta" });


var response = await client.Environments.CreateEnvironmentAsync(new CreateEnvironmentRequest
{
    FromEnvironment = sourceEnvId,
});
var envId = response.EnvironmentResource?.Id;
Console.WriteLine(envId);
```

## Response {#response .hide-from-toc}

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

