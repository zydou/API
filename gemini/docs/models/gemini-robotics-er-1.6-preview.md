> ## AI Agent Context
> - Full documentation index: https://aistudio.google.com/llms.txt
> - Gemini Docs MCP server (consistent live info): https://gemini-api-docs-mcp.dev
> - Coding agent skills & setup guide: https://aistudio.google.com/docs/coding-agents.md
> - Step-by-step agent setup instructions: https://aistudio.google.com/docs/agent-setup-prompt.md

# Gemini Robotics ER 1.6

{% callout type="note" %}
  This version is deprecated. Migrate to
  [Gemini Robotics ER 2](/docs/models/gemini-robotics-er-2-preview)
  (`gemini-robotics-er-2-preview`). See the [deprecations](/docs/deprecations)
  page for details.

{% /callout %}

Gemini Robotics ER 1.6 is a vision-language model (VLM) that brings Gemini's
agentic capabilities to robotics. It's designed for advanced reasoning in the
physical world, allowing robots to interpret complex visual data, perform
spatial reasoning, and plan actions from natural language commands.

## Documentation  {% id="documentation" %}

Visit the [Robotics](/docs/robotics-overview) page for full coverage
of features and capabilities.

## gemini-robotics-er-1.6-preview  {% id="gemini-robotics-er-16-preview" %}

{% table variant="model" %}
  * Property
  * Description

  ---

  *     {% section class="model-property" %}
  {% icon name="id_card" /%}Model code

    {% /section %}

  * `gemini-robotics-er-1.6-preview`

  ---

  *     {% section class="model-property" %}
  {% icon name="save" /%}Supported data types

    {% /section %}

  * **Inputs**
    Text, images, video, audio
    **Output**
    Text

  ---

  *     {% section class="model-property" %}
  {% icon name="token_auto" /%}Token limits[[*]](/docs/tokens)

    {% /section %}

  * **Input token limit**
    131,072
    **Output token limit**
    65,536

  ---

  *     {% section class="model-property" %}
  {% icon name="handyman" /%}Capabilities

    {% /section %}

  *     {% section class="three-column-grid" %}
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

  *     {% section class="model-property" %}
  {% icon name="speed" /%}Consumption options

    {% /section %}

  *     {% section class="three-column-grid" %}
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

  *     {% section class="model-property" %}
  {% icon name="123" /%}Versions

    {% /section %}

  * Read the [model version patterns](/docs/models#model-versions) for more details.
    Shut down: `gemini-robotics-er-1.6-preview`

  ---

  *     {% section class="model-property" %}
  {% icon name="calendar_month" /%}Latest update

    {% /section %}

  * December 2025

  ---

  *     {% section class="model-property" %}
  {% icon name="cognition_2" /%}Knowledge cutoff

    {% /section %}

  * January 2025
{% /table %}

