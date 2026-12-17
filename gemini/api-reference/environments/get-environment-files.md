> ## AI Agent Context
> - Full documentation index: https://aistudio.google.com/llms.txt
> - Gemini Docs MCP server (consistent live info): https://gemini-api-docs-mcp.dev
> - Coding agent skills & setup guide: https://aistudio.google.com/docs/coding-agents.md
> - Step-by-step agent setup instructions: https://aistudio.google.com/docs/agent-setup-prompt.md

# Getting environment files

> **Note:**
> 
> This API is in Beta. Endpoints are under `/v1beta/`.

`GET` `https://generativelanguage.googleapis.com/v1beta/environments/{environment}/files/{path}`

Retrieves file metadata or directory contents from an environment's snapshot. To download file content, use the download URL returned in the response.

## Parameters {#parameters .hide-from-toc}

**page_size**: `integer`

Optional. Maximum number of entries to return per page (for directory listing).

**page_token**: `string`

Optional. Pagination token for directory listing.

**recursive**: `boolean`

Optional. If true and the path is a directory, recursively lists all files.

**Example request** {.example-heading}

List Files

REST

```sh
curl -X GET 'https://generativelanguage.googleapis.com/v1beta/environments/env_abc123/files/src' \
  -H "x-goog-api-key: $GEMINI_API_KEY"
```

Python

```python
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})


response = client.environments.files.list(
    environment=created.id,
    path="src",
)
for file in response.files or []:
  print(file.name, file.type, file.size_bytes)
```

JavaScript

```javascript
import {GoogleGenAI} from '@google/genai';

const ai = new GoogleGenAI({apiVersion: 'v1beta'});


const response = await ai.environments.files.list({
  environment: created.id,
  path: 'src',
});
for (const file of response.files ?? []) {
  console.log(file.name, file.type, file.size_bytes);
}
```

Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.environments.EnvironmentFile;
import com.google.genai.gaos.models.environments.GetEnvironmentFilesResponse;
import com.google.genai.gaos.models.operations.GetEnvironmentFilesRequest;
import com.google.genai.types.HttpOptions;
import java.util.List;

Client client =
    Client.builder().httpOptions(HttpOptions.builder().apiVersion("v1beta").build()).build();


com.google.genai.gaos.models.operations.GetEnvironmentFilesResponse response =
    client
        .environments
        .files()
        .list(GetEnvironmentFilesRequest.builder().environment(envId).path("src").build());
GetEnvironmentFilesResponse filesResponse =
    response.getEnvironmentFilesResponse().orElseThrow();
for (EnvironmentFile file : filesResponse.files().orElse(List.of())) {
  System.out.println(
      file.name().orElse("")
          + " "
          + file.type().map(Object::toString).orElse("")
          + " "
          + file.sizeBytes().orElse(""));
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


    res, err := client.Environments.Files.List(ctx, operations.GetEnvironmentFilesRequest{
        Environment: envID,
        Path:        "src",
    })
    if err != nil {
        log.Fatal(err)
    }

    if res.GetEnvironmentFilesResponse != nil {
        for _, file := range res.GetEnvironmentFilesResponse.Files {
            name := ""
            if file.Name != nil {
                name = *file.Name
            }
            fileType := ""
            if file.Type != nil {
                fileType = string(*file.Type)
            }
            var size int64
            if file.SizeBytes != nil {
                size = *file.SizeBytes
            }
            fmt.Println(name, fileType, size)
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


var response = await client.Environments.Files.ListAsync(
    envId,
    new() { Path = "src" });
foreach (var file in response.GetEnvironmentFilesResponseValue?.Files ?? [])
{
    Console.WriteLine($"{file.Name} {file.Type} {file.SizeBytes}");
}
```

Get File

REST

```sh
curl -X GET 'https://generativelanguage.googleapis.com/v1beta/environments/env_abc123/files/main.py' \
  -H "x-goog-api-key: $GEMINI_API_KEY"
```

Python

```python
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})


response = client.environments.files.get(
    environment=created.id,
    path="main.py",
)
for file in response.files or []:
  print(file.name, file.size_bytes)
```

JavaScript

```javascript
import {GoogleGenAI} from '@google/genai';

const ai = new GoogleGenAI({apiVersion: 'v1beta'});


const response = await ai.environments.files.list({
  environment: created.id,
  path: 'main.py',
});
for (const file of response.files ?? []) {
  console.log(file.name, file.size_bytes);
}
```

Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.environments.EnvironmentFile;
import com.google.genai.gaos.models.environments.GetEnvironmentFilesResponse;
import com.google.genai.gaos.models.operations.GetEnvironmentFilesRequest;
import com.google.genai.types.HttpOptions;
import java.util.List;

Client client =
    Client.builder().httpOptions(HttpOptions.builder().apiVersion("v1beta").build()).build();


com.google.genai.gaos.models.operations.GetEnvironmentFilesResponse response =
    client
        .environments
        .files()
        .list(GetEnvironmentFilesRequest.builder().environment(envId).path("main.py").build());
GetEnvironmentFilesResponse filesResponse =
    response.getEnvironmentFilesResponse().orElseThrow();
for (EnvironmentFile file : filesResponse.files().orElse(List.of())) {
  System.out.println(file.name().orElse("") + " " + file.sizeBytes().orElse(""));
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


    res, err := client.Environments.Files.List(ctx, operations.GetEnvironmentFilesRequest{
        Environment: envID,
        Path:        "main.py",
    })
    if err != nil {
        log.Fatal(err)
    }

    if res.GetEnvironmentFilesResponse != nil {
        for _, file := range res.GetEnvironmentFilesResponse.Files {
            name := ""
            if file.Name != nil {
                name = *file.Name
            }
            var size int64
            if file.SizeBytes != nil {
                size = *file.SizeBytes
            }
            fmt.Println(name, size)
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


var response = await client.Environments.Files.ListAsync(
    envId,
    new() { Path = "main.py" });
foreach (var file in response.GetEnvironmentFilesResponseValue?.Files ?? [])
{
    Console.WriteLine($"{file.Name} {file.SizeBytes}");
}
```

Download File

REST

```sh
curl -X GET 'https://generativelanguage.googleapis.com/v1beta/environments/env_abc123/files/src/main.py?alt=media' \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  --output main.py
```

Python

```python
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})


content = client.environments.files.download(
    environment=created.id,
    path="src/main.py",
)
print(content.decode("utf-8"))
```

C#

```csharp
using System;
using System.Text;
using Google.GenAI;
using HttpOptions = Google.GenAI.Types.HttpOptions;

var client = new Client(httpOptions: new HttpOptions { ApiVersion = "v1beta" });


byte[] content = await client.Environments.Files.DownloadAsync(envId, "src/main.py");
Console.WriteLine(Encoding.UTF8.GetString(content));
```

## Response {#response .hide-from-toc}

**files**: `EnvironmentFile array`

If the requested path is a directory, this contains its contents. If the requested path is a file, this contains a single entry with the file's metadata. If alt=media was specified, this is empty (content is served via `blob`).

**name**: `string`

Output only. The name of the file or directory (e.g., "main.py" or "src").

**path**: `string`

Output only. The full relative path within the environment (e.g., "workspace/src/main.py").

**type**: `string enum`

Output only. The type of the entry.

Possible values:

- `file`: A regular file.
- `directory`: A directory.

**size_bytes**: `string`

Output only. The size of the file/directory in bytes. NOLINT

**mime_type**: `string`

Output only. The MIME type of the file (e.g., "text/python", "image/png"). Empty for directories. NOLINT

**created**: `string`

Output only. The creation time of the file/directory.

**modified**: `string`

Output only. The modification time of the file/directory.

**next_page_token**: `string`

Pagination token for directory listing. NOLINT

