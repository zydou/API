> ## AI Agent Context
> - Full documentation index: https://aistudio.google.com/llms.txt
> - Gemini Docs MCP server (consistent live info): https://gemini-api-docs-mcp.dev
> - Coding agent skills & setup guide: https://aistudio.google.com/docs/coding-agents.md
> - Step-by-step agent setup instructions: https://aistudio.google.com/docs/agent-setup-prompt.md

# Gemini Robotics ER 2

Gemini Robotics ER 2 is a vision-language model (VLM) for robotics that
accepts text, image, video, and audio input. It supports spatial reasoning,
video understanding, agentic code execution, multi-step tool
orchestration, and multi-robot coordination.

{% button href="https://aistudio.google.com/prompts/new_chat?model=gemini-robotics-er-2-preview" variant="ais" %}Try in Google AI Studio{% /button %}

## Documentation

Visit the [Robotics](/docs/robotics-overview) page for full coverage
of features and capabilities.

## gemini-robotics-er-2-preview  {% id="gemini-robotics-er-2-preview" %}

{% tabs %}
  {% tab title="Gemini Robotics ER 2 Preview" %}
  {% table %}
  * Property
  * Description

  ---

  *   {% section class="model-property" %}
  {% icon name="id_card" /%}Model code

  {% /section %}

  * `gemini-robotics-er-2-preview`

  ---

  *   {% section class="model-property" %}
  {% icon name="save" /%}Supported data types

  {% /section %}

  *   **Inputs** Text, images, video, audio

  **Output** Text


  ---

  *   {% section class="model-property" %}
  {% icon name="token_auto" /%}Token limits[[*]](/docs/tokens)

  {% /section %}

  *   **Input token limit** 131,072

  **Output token limit** 65,536


  ---

  *   {% section class="model-property" %}
  {% icon name="handyman" /%}Capabilities

  {% /section %}

  *   {% section class="three-column-grid" %}
  {% section %}
  [**Audio generation**](/docs/speech-generation) Not supported

  {% /section %}

  {% section %}
  [**Code execution**](/docs/code-execution) Supported

  {% /section %}

  {% section %}
  [**Computer use**](/docs/computer-use) Supported

  {% /section %}

  {% section %}
  [**Context caching**](/docs/caching) Supported

  {% /section %}

  {% section %}
  [**File search**](/docs/file-search) Supported

  {% /section %}

  {% section %}
  [**Function calling**](/docs/function-calling) Supported

  {% /section %}

  {% section %}
  [**Grounding with Google Maps**](/docs/maps-grounding) Supported

  {% /section %}

  {% section %}
  [**Grounding with Google Search**](/docs/google-search) Supported

  {% /section %}

  {% section %}
  [**Image generation**](/docs/image-generation) Not supported

  {% /section %}

  {% section %}
  [**Live API**](/docs/live-api) Not supported

  {% /section %}

  {% section %}
  [**Structured outputs**](/docs/structured-output) Supported

  {% /section %}

  {% section %}
  [**Thinking**](/docs/thinking) Supported

  {% /section %}

  {% section %}
  [**URL context**](/docs/url-context) Supported

  {% /section %}

  {% /section %}


  ---

  *   {% section class="model-property" %}
  {% icon name="speed" /%}Consumption options

  {% /section %}

  *   {% section class="three-column-grid" %}
  {% section %}
  [**Batch API**](/docs/batch-api) Supported

  {% /section %}

  {% section %}
  [**Flex inference**](/docs/flex-inference) Not supported

  {% /section %}

  {% section %}
  [**Priority inference**](/docs/priority-inference) Not supported

  {% /section %}

  {% /section %}


  ---

  *   {% section class="model-property" %}
  {% icon name="123" /%}Versions

  {% /section %}

  * Read the [model version patterns](/docs/models#model-versions) for more details.
  Preview: `gemini-robotics-er-2-preview`

  ---

  *   {% section class="model-property" %}
  {% icon name="calendar_month" /%}Latest update

  {% /section %}

  * July 2026

  ---

  *   {% section class="model-property" %}
  {% icon name="id_card" /%}Model card

  {% /section %}

  * [Model card](https://deepmind.google/models/model-cards/gemini-robotics-er-2/)

  ---

  *   {% section class="model-property" %}
  {% icon name="paid" /%}Pricing

  {% /section %}

  * See the Pricing section on this page.
  {% /table %}

  {% /tab %}

  {% tab title="Gemini Robotics ER 2 Streaming Preview" %}
  {% table %}
  * Property
  * Description

  ---

  *   {% section class="model-property" %}
  {% icon name="id_card" /%}Model code

  {% /section %}

  * `gemini-robotics-er-2-streaming-preview`

  ---

  *   {% section class="model-property" %}
  {% icon name="save" /%}Supported data types

  {% /section %}

  *   **Inputs** Text, images, video, audio

  **Output** Text


  ---

  *   {% section class="model-property" %}
  {% icon name="token_auto" /%}Token limits[[*]](/docs/tokens)

  {% /section %}

  *   **Input token limit** 131,072

  **Output token limit** 65,536


  ---

  *   {% section class="model-property" %}
  {% icon name="handyman" /%}Capabilities

  {% /section %}

  *   {% section class="three-column-grid" %}
  {% section %}
  [**Audio generation**](/docs/speech-generation) Not supported

  {% /section %}

  {% section %}
  [**Code execution**](/docs/code-execution) Not supported

  {% /section %}

  {% section %}
  [**Computer use**](/docs/computer-use) Not supported

  {% /section %}

  {% section %}
  [**Context caching**](/docs/caching) Not supported

  {% /section %}

  {% section %}
  [**File search**](/docs/file-search) Not supported

  {% /section %}

  {% section %}
  [**Function calling**](/docs/function-calling) Supported

  {% /section %}

  {% section %}
  [**Grounding with Google Maps**](/docs/maps-grounding) Not supported

  {% /section %}

  {% section %}
  [**Grounding with Google Search**](/docs/google-search) Supported

  {% /section %}

  {% section %}
  [**Image generation**](/docs/image-generation) Not supported

  {% /section %}

  {% section %}
  [**Live API**](/docs/live-api) Supported

  {% /section %}

  {% section %}
  [**Structured outputs**](/docs/structured-output) Not supported

  {% /section %}

  {% section %}
  [**Thinking**](/docs/thinking) Supported

  {% /section %}

  {% section %}
  [**URL context**](/docs/url-context) Not supported

  {% /section %}

  {% /section %}


  ---

  *   {% section class="model-property" %}
  {% icon name="speed" /%}Consumption options

  {% /section %}

  *   {% section class="three-column-grid" %}
  {% section %}
  [**Batch API**](/docs/batch-api) Not supported

  {% /section %}

  {% section %}
  [**Flex inference**](/docs/flex-inference) Not supported

  {% /section %}

  {% section %}
  [**Priority inference**](/docs/priority-inference) Not supported

  {% /section %}

  {% /section %}


  ---

  *   {% section class="model-property" %}
  {% icon name="123" /%}Versions

  {% /section %}

  * Read the [model version patterns](/docs/models#model-versions) for more details.
  Preview: `gemini-robotics-er-2-streaming-preview`

  ---

  *   {% section class="model-property" %}
  {% icon name="calendar_month" /%}Latest update

  {% /section %}

  * July 2026

  ---

  *   {% section class="model-property" %}
  {% icon name="id_card" /%}Model card

  {% /section %}

  * [Model card](https://deepmind.google/models/model-cards/gemini-robotics-er-2/)

  ---

  *   {% section class="model-property" %}
  {% icon name="paid" /%}Pricing

  {% /section %}

  * See the Pricing section on this page.
  {% /table %}

  {% /tab %}

  {% tab title="Gemini Robotics ER 1.6 Preview" %}
  {% table %}
  * Property
  * Description

  ---

  *   {% section class="model-property" %}
  {% icon name="id_card" /%}Model code

  {% /section %}

  * `gemini-robotics-er-1.6-preview`

  ---

  *   {% section class="model-property" %}
  {% icon name="save" /%}Supported data types

  {% /section %}

  *   **Inputs** Text, images, video, audio

  **Output** Text


  ---

  *   {% section class="model-property" %}
  {% icon name="token_auto" /%}Token limits[[*]](/docs/tokens)

  {% /section %}

  *   **Input token limit** 131,072

  **Output token limit** 65,536


  ---

  *   {% section class="model-property" %}
  {% icon name="handyman" /%}Capabilities

  {% /section %}

  *   {% section class="three-column-grid" %}
  {% section %}
  [**Audio generation**](/docs/speech-generation) Not supported

  {% /section %}

  {% section %}
  [**Code execution**](/docs/code-execution) Supported

  {% /section %}

  {% section %}
  [**Computer use**](/docs/computer-use) Supported

  {% /section %}

  {% section %}
  [**Context caching**](/docs/caching) Supported

  {% /section %}

  {% section %}
  [**File search**](/docs/file-search) Supported

  {% /section %}

  {% section %}
  [**Function calling**](/docs/function-calling) Supported

  {% /section %}

  {% section %}
  [**Grounding with Google Maps**](/docs/maps-grounding) Supported

  {% /section %}

  {% section %}
  [**Grounding with Google Search**](/docs/google-search) Supported

  {% /section %}

  {% section %}
  [**Image generation**](/docs/image-generation) Not supported

  {% /section %}

  {% section %}
  [**Live API**](/docs/live-api) Not supported

  {% /section %}

  {% section %}
  [**Structured outputs**](/docs/structured-output) Supported

  {% /section %}

  {% section %}
  [**Thinking**](/docs/thinking) Supported

  {% /section %}

  {% section %}
  [**URL context**](/docs/url-context) Supported

  {% /section %}

  {% /section %}


  ---

  *   {% section class="model-property" %}
  {% icon name="speed" /%}Consumption options

  {% /section %}

  *   {% section class="three-column-grid" %}
  {% section %}
  [**Batch API**](/docs/batch-api) Supported

  {% /section %}

  {% section %}
  [**Flex inference**](/docs/flex-inference) Supported

  {% /section %}

  {% section %}
  [**Priority inference**](/docs/priority-inference) Supported

  {% /section %}

  {% /section %}


  ---

  *   {% section class="model-property" %}
  {% icon name="123" /%}Versions

  {% /section %}

  * Read the [model version patterns](/docs/models#model-versions) for more details.
  Shut down: `gemini-robotics-er-1.6-preview`

  ---

  *   {% section class="model-property" %}
  {% icon name="calendar_month" /%}Latest update

  {% /section %}

  * December 2025

  ---

  *   {% section class="model-property" %}
  {% icon name="cognition_2" /%}Knowledge cutoff

  {% /section %}

  * January 2025
  {% /table %}

  {% /tab %}

{% /tabs %}

## Pricing  {% id="pricing" %}

{% tabs %}
  {% tab title="Standard" %}
  {% table %}
  * Feature
  * Free Tier
  * Paid Tier, per 1M tokens in USD

  ---

  * Input price
  * Free of charge
  * $1.00 (text / image / video / audio) through December 31, 2026. \\
  $2.00 (text / image / video / audio) starting January 1, 2027.

  ---

  * Output price (including thinking tokens)
  * Free of charge
  * $5.00 through December 31, 2026. \\
  $10.00 starting January 1, 2027.

  ---

  * Context caching price
  * Not available
  * $0.10 through December 31, 2026. \\
  $0.20 starting January 1, 2027. \\
  $0.50 / 1,000,000 tokens per hour (storage price) through December 31, 2026. \\
  $1.00 / 1,000,000 tokens per hour (storage price) starting January 1, 2027.

  ---

  * Grounding with Google Search
  * Not available
  * 5,000 free search requests per month (shared across all Gemini 3 and newer models), then $14 per 1,000 requests (subject to a [daily cap](/docs/pricing#pricing-for-tools) of 1,500 requests per day).

  ---

  * Used to improve our products
  * [Yes](/docs/terms)
  * [No](/docs/terms)
  {% /table %}

  {% /tab %}

  {% tab title="Batch" %}
  {% table %}
  * Feature
  * Free Tier
  * Paid Tier, per 1M tokens in USD

  ---

  * Input price
  * Not available
  * $0.50 (text / image / video / audio) through December 31, 2026. \\
  $1.00 (text / image / video / audio) starting January 1, 2027.

  ---

  * Output price (including thinking tokens)
  * Not available
  * $2.50 through December 31, 2026. \\
  $5.00 starting January 1, 2027.

  ---

  * Context caching price
  * Not available
  * $0.05 through December 31, 2026. \\
  $0.10 starting January 1, 2027. \\
  $0.50 / 1,000,000 tokens per hour (storage price) through December 31, 2026. \\
  $1.00 / 1,000,000 tokens per hour (storage price) starting January 1, 2027.

  ---

  * Grounding with Google Search
  * Not available
  * 5,000 free search requests per month (shared across all Gemini 3 and newer models), then $14 per 1,000 requests (subject to a [daily cap](/docs/pricing#pricing-for-tools) of 1,500 requests per day).

  ---

  * Used to improve our products
  * [Yes](/docs/terms)
  * [No](/docs/terms)
  {% /table %}

  {% /tab %}

{% /tabs %}

