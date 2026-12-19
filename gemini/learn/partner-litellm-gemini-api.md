> ## AI Agent Context
> - Full documentation index: https://aistudio.google.com/llms.txt
> - Gemini Docs MCP server (consistent live info): https://gemini-api-docs-mcp.dev
> - Coding agent skills & setup guide: https://aistudio.google.com/docs/coding-agents.md
> - Step-by-step agent setup instructions: https://aistudio.google.com/docs/agent-setup-prompt.md

# Using LiteLLM with the Gemini API

### About this guide {#about-this-guide}

Co-authored by Google DeepMind and [LiteLLM](https://docs.litellm.ai) ([BerriAI](https://berri.ai)), maintainers of the open-source [LiteLLM](https://github.com/BerriAI/litellm) AI gateway and Python SDK.

Start building with Gemini — Generate a Gemini API key in two clicks on the free-of-cost tier. — [Get API key](/apikey)

### Before you start {#before-you-start}

* A Gemini API key
* Python 3.10+ (for the SDK)
* Docker (for the gateway)
* A Postgres database

Related guides

[LiteLLM Gemini provider docs](https://docs.litellm.ai/docs/providers/gemini) — Thinking, grounding, caching, and multimodal input

[LiteLLM on GitHub](https://github.com/BerriAI/litellm) — BerriAI/litellm open-source repository

[Computer use with Gemini and Cua Driver](/learn/partner-cua-computer-use-gemini) — Operate real desktop apps with background agents

## Overview {#overview}

LiteLLM is an open-source AI gateway that sits between your apps and the Gemini API. It gives you:

* **A key and budget for each app.** Your Gemini API keys stay safe, because apps never see them.
* **Spend tracking** for each request and each app.
* **More than one Gemini API key** behind one model name, so you can scale with your traffic.
* **Automatic fallback** to a second model, so requests keep working.

LiteLLM also has a Python SDK. We will start with the SDK to see the call format. Then we will run the gateway.

### What you need {#what-you-need}

* A Gemini API key from [Google AI Studio](/apikey).
* Python 3.10 or later, for the SDK.
* Docker and a Postgres database, for the gateway.

## Part 1: Try LiteLLM in two minutes {#part-1-try-litellm-in-two-minutes}

### 1. Install the SDK and set your key {#install-the-sdk-and-set-your-key}

Install the SDK and set your key:

```bash
uv add litellm   # or: pip install litellm
export GEMINI_API_KEY="your-ai-studio-key"
```

### 2. Call Gemini {#call-gemini}

Then call Gemini. The `gemini/` prefix tells LiteLLM to use your AI Studio key. LiteLLM uses the same call format for each provider, so you can change models with one line.

```python
from litellm import completion

response = completion(
    model="gemini/gemini-4-neon",
    messages=[{"role": "user", "content": "Summarize the CAP theorem in two sentences."}],
)

print(response.choices[0].message.content)
```

The SDK works well for one script. When more than one app uses Gemini, run the gateway. You set it up one time, and all your apps get the gateway features above.

## Part 2: Run a gateway for your team {#part-2-run-a-gateway-for-your-team}

Here is the example for the rest of this guide. Your team has three apps on Gemini: a support bot, a docs search tool, and a coding agent. Each step below fixes one problem these apps have.

The gateway reads a file named `config.yaml`. This file lists your models and keys. Steps 1 and 2 build this file. Step 3 starts the gateway with it.

### 1. Scale with more than one API key {#1-scale-with-more-than-one-api-key}

Each AI Studio project has its own [rate limits](/docs/rate-limits). As your three apps grow, you can spread their traffic across keys from more than one project.

Make a second key in a different AI Studio project. Then give both keys the same model name in `config.yaml`:

```yaml
# config.yaml
model_list:
  - model_name: gemini-4-neon
    litellm_params:
      model: gemini/gemini-4-neon
      api_key: os.environ/GEMINI_API_KEY_1
      rpm: 1000   # requests per minute for this project
  - model_name: gemini-4-neon
    litellm_params:
      model: gemini/gemini-4-neon
      api_key: os.environ/GEMINI_API_KEY_2
      rpm: 500
```

Your apps call `gemini-4-neon`. LiteLLM selects a key for each request and sends more requests to the key with the higher `rpm`. LiteLLM uses `rpm` only to divide traffic. It does not stop requests at that number.

![Three apps call one LiteLLM model name, gemini-4-neon. LiteLLM sends approximately two of three requests to key 1 in project A (rpm 1000) and one of three to key 2 in project B (rpm 500)](https://www.gstatic.com/cloud-cms/1b9d847122aba7185c7e28d53f81cd67.png)

If one key reaches its limit, LiteLLM pauses that key and sends the request to the other key. Refer to [load balancing](https://docs.litellm.ai/docs/proxy/load_balancing) and [routing](https://docs.litellm.ai/docs/routing).

### 2. Keep apps working when a model fails {#2-keep-apps-working-when-a-model-fails}

A backup model keeps your users served during busy moments, such as a product launch.

Add a fallback model. Add these lines to the end of `config.yaml`:

```yaml
  - model_name: gemini-3.8-flash
    litellm_params:
      model: gemini/gemini-3.8-flash
      api_key: os.environ/GEMINI_API_KEY_1

router_settings:
  num_retries: 2
  fallbacks: [{"gemini-4-neon": ["gemini-3.8-flash"]}]
```

If `gemini-4-neon` is still busy after two retries, LiteLLM sends the request to `gemini-3.8-flash`. Your apps do not change. Refer to [fallbacks](https://docs.litellm.ai/docs/proxy/reliability).

![A request for gemini-4-neon reaches a rate limit. LiteLLM tries again, then sends the request to gemini-3.8-flash, which sends the response](https://www.gstatic.com/cloud-cms/7c2355c0b9a4027efe12b02111641734.png)

### 3. Start the gateway {#3-start-the-gateway}

Start the gateway with your `config.yaml`. The gateway keeps virtual keys and spend data in Postgres, so set `DATABASE_URL`. The admin key is your admin password for the gateway. Make sure to choose a strong value for the admin key.

```bash
export GEMINI_API_KEY_1="your-first-ai-studio-key"
export GEMINI_API_KEY_2="your-second-ai-studio-key"
export LITELLM_MASTER_KEY="sk-<paste-a-long-random-key>"

docker run -d \
  -v $(pwd)/config.yaml:/app/config.yaml \
  -e GEMINI_API_KEY_1=$GEMINI_API_KEY_1 \
  -e GEMINI_API_KEY_2=$GEMINI_API_KEY_2 \
  -e LITELLM_MASTER_KEY=$LITELLM_MASTER_KEY \
  -e DATABASE_URL=postgresql://<user>:<password>@<host>:5432/<dbname> \
  -p 127.0.0.1:4000:4000 \
  docker.litellm.ai/berriai/litellm:latest \
  --config /app/config.yaml
```

The gateway now runs at `http://localhost:4000`.

**Prefer a UI?** The [LiteLLM quickstart](https://docs.litellm.ai/docs/proxy/docker_quick_start) starts the gateway and a Postgres database. Download and inspect `quickstart.sh` before running it (or follow the Docker Compose setup in the linked docs):

```bash
curl -fsSLO https://raw.githubusercontent.com/BerriAI/litellm/main/litellm/scripts/quickstart.sh
# Inspect quickstart.sh before executing:
sh quickstart.sh
```

The quickstart does not read `config.yaml`. You add models and keys in the Admin UI instead.

### 4. Give each app its own budget {#4-give-each-app-its-own-budget}

With a key for each app, you can see which app spends the most and set a limit for each one. A bug in the coding agent cannot use your full monthly budget. Also, your real API key stays in one place.

Make one virtual key for each app. Each key has its own budget and its own list of models:

```bash
curl -X POST http://localhost:4000/key/generate \
  -H "Authorization: Bearer $LITELLM_MASTER_KEY" \
  -H "Content-Type: application/json" \
  -d '{"key_alias": "support-bot", "models": ["gemini-4-neon", "gemini-3.8-flash"], "max_budget": 50, "budget_duration": "30d"}'
```

The support bot can now call only `gemini-4-neon` and its fallback. When its spend goes over $50, LiteLLM stops its requests. The spend resets every 30 days. Do this for each app. Refer to [virtual keys](https://docs.litellm.ai/docs/proxy/virtual_keys) and [budgets](https://docs.litellm.ai/docs/proxy/users).

![Two virtual keys. support-bot used $31.20 of a $50 budget for 30 days. docs-search is at its $20 budget. LiteLLM records the spend of each key and sends requests to gemini-4-neon in AI Studio](https://www.gstatic.com/cloud-cms/24113483d389ff90aa07d330505a205a.png)

### 5. Send a request through the gateway {#5-send-a-request-through-the-gateway}

Point your app at the gateway and use its virtual key:

```bash
curl -i http://localhost:4000/v1/chat/completions \
  -H "Authorization: Bearer sk-<the key from step 4>" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemini-4-neon",
    "messages": [{"role": "user", "content": "Summarize the CAP theorem in two sentences."}]
  }'
```

The gateway uses the standard Chat Completions format, so most existing SDKs and tools work with it as they are. The `x-litellm-response-cost` header shows the cost of the request in US dollars. Refer to [spend tracking](https://docs.litellm.ai/docs/proxy/cost_tracking).

## Next steps {#next-steps}

* **Gemini features in LiteLLM** (thinking, grounding with Google Search, context caching, audio, video and PDF input): the [Gemini provider page](https://docs.litellm.ai/docs/providers/gemini).
* **Use a gateway with Google SDKs:** the [Google GenAI SDK tutorial](https://docs.litellm.ai/docs/tutorials/google_genai_sdk).
* **Native Gemini API endpoints with virtual keys and spend tracking:** [Google AI Studio pass-through](https://docs.litellm.ai/docs/pass_through/google_ai_studio).
* **Gemini Enterprise Agent Platform:** to add it under the same model name, refer to the [Gemini Enterprise Agent Platform provider page](https://docs.litellm.ai/docs/providers/vertex).

Start building with Gemini and LiteLLM — Get a Gemini API key in Google AI Studio and put a LiteLLM gateway in front of your apps in minutes. — [Get API key](/apikey)

