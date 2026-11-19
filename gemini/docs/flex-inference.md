> ## AI Agent Context
> - Full documentation index: https://aistudio.google.com/llms.txt
> - Gemini Docs MCP server (consistent live info): https://gemini-api-docs-mcp.dev
> - Coding agent skills & setup guide: https://aistudio.google.com/docs/coding-agents.md

# Flex inference

{% callout type="note" %}
  This feature is in [preview](/docs/models#preview).

{% /callout %}

The Gemini Flex API is an inference tier that offers a 50% cost reduction
compared to standard rates, in exchange for variable latency and best-effort
availability. It's designed for latency-tolerant workloads that require
synchronous processing but don't need the real-time performance of the standard
API.

## How to use Flex  {% id="how-to-use-flex" %}

To use the Flex tier, specify the `service_tier` as `flex` in your request. By
default, requests use the standard tier if this field is omitted.

{% tabs %}
  {% tab label="Python" %}
  ```python
  from google import genai
  
  client = genai.Client()
  
  interaction = client.interactions.create(
      model="gemini-4-hydrogen",
      input="Analyze this dataset for trends...",
      service_tier='flex'
  )
  print(interaction.output_text)
  ```

  {% /tab %}

  {% tab label="JavaScript" %}
  ```javascript
  import { GoogleGenAI } from '@google/genai';
  
  const client = new GoogleGenAI({});
  
  async function main() {
      const interaction = await client.interactions.create({
          model: 'gemini-4-hydrogen',
          input: 'Analyze this dataset for trends...',
          service_tier: 'flex'
      });
      console.log(interaction.output_text);
  }
  await main();
  ```

  {% /tab %}

  {% tab label="Java" %}
  ```java
  import com.google.genai.Client;
  import com.google.genai.gaos.models.interactions.CreateModelInteraction;
  import com.google.genai.gaos.models.interactions.Interaction;
  import com.google.genai.gaos.models.interactions.InteractionsInput;
  import com.google.genai.gaos.models.interactions.Model;
  import com.google.genai.gaos.models.interactions.ServiceTier;
  import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
  
  Client client = new Client();
  
  CreateModelInteraction params =
      CreateModelInteraction.builder()
          .model(Model.of("gemini-4-hydrogen"))
          .input(InteractionsInput.of("Analyze this dataset for trends..."))
          .serviceTier(ServiceTier.FLEX)
          .build();
  
  Interaction interaction =
      client.interactions.create(CreateInteractionRequestBody.of(params)).interaction().get();
  
  System.out.println(interaction.outputText().orElse(""));
  ```

  {% /tab %}

  {% tab label="Go" %}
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
      client, err := genai.NewClient(ctx, nil)
      if err != nil {
          log.Fatal(err)
      }
  
      res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
          Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
              Model:       interactions.Model("gemini-4-hydrogen"),
              Input:       interactions.NewInteractionsInput("Analyze this dataset for trends..."),
              ServiceTier: interactions.ServiceTierFlex.ToPointer(),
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

  {% /tab %}

  {% tab label="REST" %}
  ```shell
  curl -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
    -H "Content-Type: application/json" \
    -H "x-goog-api-key: $GEMINI_API_KEY" \
    -H "Api-Revision: 2026-05-20" \
    -d '{
        "model": "gemini-4-hydrogen",
        "input": "Analyze this dataset for trends...",
        "service_tier": "flex"
    }'
  ```

  {% /tab %}

{% /tabs %}

## How Flex inference works  {% id="how-it-works" %}

Gemini Flex inference bridges the gap between the standard API and the 24-hour
turnaround of the [Batch API](/docs/batch-api). It utilizes off-peak,
"sheddable" compute capacity to provide a cost-effective solution for background
tasks and sequential workflows.

| Feature | Flex | Priority | Standard | Batch |
| :--- | :--- | :--- | :--- | :--- |
| **Pricing** | 50% discount | 75-100% more than Standard | Full price | 50% discount |
| **Latency** | Minutes (1-15 min target) | Low (Seconds) | Seconds to minutes | Up to 24 hours |
| **Reliability** | Best-effort (Sheddable) | High (Non-sheddable) | High / Medium-high | High (for throughput) |
| **Interface** | Synchronous | Synchronous | Synchronous | Asynchronous |

### Key benefits  {% id="benefits" %}

* **Cost efficiency**: Substantial savings for non-production evals, background agents, and data enrichment.
* **Low friction**: Simply add a single parameter to your existing requests.
* **Synchronous workflows**: Ideal for sequential API chains where the next request depends on the output of the previous one, making it more flexible than Batch for agentic workflows.

### Use cases  {% id="use-cases" %}

* **Offline evaluations**: Running "LLM-as-a-judge" regression tests or leaderboards.
* **Background agents**: Sequential tasks like CRM updates, profile building, or content moderation where minutes of delay are acceptable.
* **Budget-constrained research**: Academic experiments that require high token volume on a limited budget.

### Rate limits  {% id="quota" %}

Flex inference traffic counts towards your general [rate limits](https://aistudio.google.com/rate-limit); it doesn't
offer extended rate limits like the [Batch API](/docs/batch-api).

### Sheddable capacity  {% id="capacity" %}

Flex traffic is treated with lower priority. If there is a spike in
standard traffic, Flex requests may be preempted or evicted to ensure capacity
for high-priority users. If you're looking for high-priority inference, check
[Priority inference](/docs/priority-inference)

### Error codes  {% id="error-codes" %}

When Flex capacity is unavailable or the system is congested, the API will
return standard error codes:

* **503 Service Unavailable**: The system is currently at capacity.
* **429 Too Many Requests**: Rate limits or resource exhaustion.

### Client responsibility  {% id="client" %}

* **No server-side fallback**: To prevent unexpected charges, the system won't
  automatically upgrade a Flex request to the Standard tier if Flex capacity is
  full.

* **Retries**: You must implement your own client-side retry logic with
  exponential backoff.

* **Timeouts**: Because Flex requests may sit in a queue, we recommend
  increasing client-side timeouts to 10 minutes or more to avoid premature
  connection closure.


## Adjust timeout windows  {% id="timeout" %}

You can configure per-request timeouts for the REST API and client libraries.
Always ensure your client-side timeout covers the intended server patience
window (e.g., 600s+ for Flex wait queues). The SDKs expect timeout values in
milliseconds.

### Per-request timeouts  {% id="per-request-timeout" %}

{% tabs %}
  {% tab label="Python" %}
  ```python
  from google import genai
  
  client = genai.Client(http_options={"timeout": 900000})
  
  interaction = client.interactions.create(
      model="gemini-4-hydrogen",
      input="why is the sky blue?",
      service_tier="flex",
  )
  ```

  {% /tab %}

  {% tab label="JavaScript" %}
  ```javascript
  import { GoogleGenAI } from '@google/genai';
  
  const client = new GoogleGenAI({});
  
  async function main() {
      const interaction = await client.interactions.create({
          model: "gemini-4-hydrogen",
          input: "why is the sky blue?",
          service_tier: "flex",
      }, {timeout: 900000});
  }
  
  await main();
  ```

  {% /tab %}

  {% tab label="Java" %}
  ```java
  import com.google.genai.Client;
  import com.google.genai.gaos.models.interactions.CreateModelInteraction;
  import com.google.genai.gaos.models.interactions.Interaction;
  import com.google.genai.gaos.models.interactions.InteractionsInput;
  import com.google.genai.gaos.models.interactions.Model;
  import com.google.genai.gaos.models.interactions.ServiceTier;
  import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
  import com.google.genai.types.HttpOptions;
  
  Client client =
      Client.builder()
          .httpOptions(HttpOptions.builder().timeout(900000).build())
          .build();
  
  CreateModelInteraction params =
      CreateModelInteraction.builder()
          .model(Model.of("gemini-4-hydrogen"))
          .input(InteractionsInput.of("why is the sky blue?"))
          .serviceTier(ServiceTier.FLEX)
          .build();
  
  Interaction interaction =
      client.interactions.create(CreateInteractionRequestBody.of(params)).interaction().get();
  ```

  {% /tab %}

  {% tab label="Go" %}
  ```go
  package main
  
  import (
      "context"
      "log"
      "time"
  
      "google.golang.org/genai"
      "google.golang.org/genai/interactions/models/interactions"
      "google.golang.org/genai/interactions/models/operations"
  )
  
  func main() {
      ctx := context.Background()
      client, err := genai.NewClient(ctx, &genai.ClientConfig{
          HTTPOptions: genai.HTTPOptions{
              Timeout: genai.Ptr(15 * time.Minute),
          },
      })
      if err != nil {
          log.Fatal(err)
      }
  
      res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
          Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
              Model:       interactions.Model("gemini-4-hydrogen"),
              Input:       interactions.NewInteractionsInput("why is the sky blue?"),
              ServiceTier: interactions.ServiceTierFlex.ToPointer(),
          }),
      })
      if err != nil {
          log.Fatal(err)
      }
      _ = res
  }
  ```

  {% /tab %}

{% /tabs %}

## Implement retries  {% id="retries" %}

Because Flex is sheddable and fails with 503 errors, here is an example of
optionally implementing retry logic to continue with failed requests:

{% tabs %}
  {% tab label="Python" %}
  ```python
  import time
  from google import genai
  
  client = genai.Client()
  
  def call_with_retry(max_retries=3, base_delay=5):
      for attempt in range(max_retries):
          try:
              return client.interactions.create(
                  model="gemini-4-hydrogen",
                  input="Analyze this batch statement.",
                  service_tier="flex",
              )
          except Exception as e:
              if attempt < max_retries - 1:
                  delay = base_delay * (2 ** attempt) # Exponential Backoff
                  print(f"Flex busy, retrying in {delay}s...")
                  time.sleep(delay)
              else:
                  print("Flex exhausted, falling back to Standard...")
                  return client.interactions.create(
                      model="gemini-4-hydrogen",
                      input="Analyze this batch statement."
                  )
  
  interaction = call_with_retry()
  print(interaction.output_text)
  ```

  {% /tab %}

  {% tab label="JavaScript" %}
  ```javascript
  import { GoogleGenAI } from '@google/genai';
  
  const ai = new GoogleGenAI({});
  
  async function sleep(ms = 1000) {
    return new Promise(resolve => setTimeout(resolve, ms));
  }
  
  async function callWithRetry(maxRetries = 3, baseDelay = 5) {
    for (let attempt = 0; attempt < maxRetries; attempt++) {
      try {
        console.log(`Attempt ${attempt + 1}: Calling Flex tier...`);
        const interaction = await ai.interactions.create({
          model: "gemini-4-hydrogen",
          input: "Analyze this batch statement.",
          service_tier: 'flex',
        });
        return interaction;
      } catch (e) {
        if (attempt < maxRetries - 1) {
          const delay = baseDelay * (2 ** attempt);
          console.log(`Flex busy, retrying in ${delay}s...`);
          await sleep(delay * 1000);
        } else {
          console.log("Flex exhausted, falling back to Standard...");
          return await ai.interactions.create({
            model: "gemini-4-hydrogen",
            input: "Analyze this batch statement.",
          });
        }
      }
    }
    throw new Error("Failed to complete request with retry.");
  }
  
  async function main() {
      const interaction = await callWithRetry();
      console.log(interaction.output_text);
  }
  
  await main();
  ```

  {% /tab %}

  {% tab label="Java" %}
  ```java
  import com.google.genai.Client;
  import com.google.genai.gaos.models.interactions.CreateModelInteraction;
  import com.google.genai.gaos.models.interactions.Interaction;
  import com.google.genai.gaos.models.interactions.InteractionsInput;
  import com.google.genai.gaos.models.interactions.Model;
  import com.google.genai.gaos.models.interactions.ServiceTier;
  import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
  
  Client client = new Client();
  
  int maxRetries = 3;
  int baseDelay = 5;
  Interaction interaction = null;
  
  for (int attempt = 0; attempt < maxRetries; attempt++) {
    try {
      CreateModelInteraction flexParams =
          CreateModelInteraction.builder()
              .model(Model.of("gemini-4-hydrogen"))
              .input(InteractionsInput.of("Analyze this batch statement."))
              .serviceTier(ServiceTier.FLEX)
              .build();
      interaction =
          client.interactions.create(CreateInteractionRequestBody.of(flexParams)).interaction().get();
      break;
    } catch (Exception e) {
      if (attempt < maxRetries - 1) {
        int delay = baseDelay * (1 << attempt); // Exponential Backoff
        System.out.println("Flex busy, retrying in " + delay + "s...");
        Thread.sleep(delay * 1000L);
      } else {
        System.out.println("Flex exhausted, falling back to Standard...");
        CreateModelInteraction standardParams =
            CreateModelInteraction.builder()
                .model(Model.of("gemini-4-hydrogen"))
                .input(InteractionsInput.of("Analyze this batch statement."))
                .build();
        interaction =
            client
                .interactions
                .create(CreateInteractionRequestBody.of(standardParams))
                .interaction()
                .get();
      }
    }
  }
  
  if (interaction != null) {
    System.out.println(interaction.outputText().orElse(""));
  }
  ```

  {% /tab %}

  {% tab label="Go" %}
  ```go
  package main
  
  import (
      "context"
      "fmt"
      "log"
      "time"
  
      "google.golang.org/genai"
      "google.golang.org/genai/interactions/models/interactions"
      "google.golang.org/genai/interactions/models/operations"
  )
  
  func main() {
      ctx := context.Background()
      client, err := genai.NewClient(ctx, nil)
      if err != nil {
          log.Fatal(err)
      }
  
      maxRetries := 3
      baseDelay := 5
      var interaction *interactions.Interaction
  
      for attempt := 0; attempt < maxRetries; attempt++ {
          res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
              Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
                  Model:       interactions.Model("gemini-4-hydrogen"),
                  Input:       interactions.NewInteractionsInput("Analyze this batch statement."),
                  ServiceTier: interactions.ServiceTierFlex.ToPointer(),
              }),
          })
          if err == nil {
              interaction = res.Interaction
              break
          }
  
          if attempt < maxRetries-1 {
              delay := baseDelay * (1 << attempt) // Exponential Backoff
              fmt.Printf("Flex busy, retrying in %ds...\n", delay)
              time.Sleep(time.Duration(delay) * time.Second)
          } else {
              fmt.Println("Flex exhausted, falling back to Standard...")
              stdRes, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
                  Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
                      Model: interactions.Model("gemini-4-hydrogen"),
                      Input: interactions.NewInteractionsInput("Analyze this batch statement."),
                  }),
              })
              if err != nil {
                  log.Fatal(err)
              }
              interaction = stdRes.Interaction
          }
      }
  
      if interaction != nil && interaction.OutputText != nil {
          fmt.Println(*interaction.OutputText)
      }
  }
  ```

  {% /tab %}

{% /tabs %}

## Pricing  {% id="pricing" %}

Flex inference is priced at 50% of the [standard API](/docs/pricing)
and billed per token.

## Supported models  {% id="supported-models" %}

The following models support Flex inference:

| Model | Flex inference |
| --- | :---: |
| [Gemini 4 Carbon](/docs/models/gemini-4-carbon) | ✔️ |
| [Gemini 4 Argon](/docs/models/gemini-4-argon) | ✔️ |
| [Gemini 4 Neon](/docs/models/gemini-4-neon) | ✔️ |
| [Gemini 4 Hydrogen](/docs/models/gemini-4-hydrogen) | ✔️ |
| [Gemini 3.8 Flash](/docs/models/gemini-3.8-flash) | ✔️ |
| [Gemini 3.6 Flash](/docs/models/gemini-3.6-flash) | ✔️ |
| [Gemini 3.5 Flash-Lite](/docs/models/gemini-3.5-flash-lite) | ✔️ |
| [Gemini 3.1 Flash-Lite](/docs/models/gemini-3.1-flash-lite) | ✔️ |
| [Gemini 3.1 Pro Preview](/docs/models/gemini-3.1-pro-preview) | ✔️ |
| [Gemini 3 Flash Preview](/docs/models/gemini-3-flash-preview) | ✔️ |
| [Gemini 2.5 Pro](/docs/models/gemini-2.5-pro) | ✔️ |
| [Gemini 2.5 Flash](/docs/models/gemini-2.5-flash) | ✔️ |
| [Gemini 2.5 Flash-Lite](/docs/models/gemini-2.5-flash-lite) | ✔️ |

## What's next  {% id="whats-next" %}

* [Priority inference](/docs/priority-inference) for ultra-low latency.
* [Tokens](/docs/tokens): Understand tokens.

