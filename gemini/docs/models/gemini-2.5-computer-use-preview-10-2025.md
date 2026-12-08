> ## AI Agent Context
> - Full documentation index: https://aistudio.google.com/llms.txt
> - Gemini Docs MCP server (consistent live info): https://gemini-api-docs-mcp.dev
> - Coding agent skills & setup guide: https://aistudio.google.com/docs/coding-agents.md
> - Step-by-step agent setup instructions: https://aistudio.google.com/docs/agent-setup-prompt.md

# Gemini 2.5 computer use model

{% callout type="warning" %}
  This model was [shut down](/docs/deprecations) on **July 28, 2026**; migrate to
  [Gemini 3.8 Flash](/docs/models/gemini-3.8-flash) or other
  [Gemini 3](/docs/models#gemini-3) models with built-in
  [computer use](/docs/computer-use) support to avoid service interruptions.

{% /callout %}

An agentic capability model designed for direct interface interaction, allowing
Gemini to perceive and navigate digital environments. Gemini 2.5 Computer Use is
best for browser automation, multi-step software tasks, and UI testing that
requires visual reasoning and precise cursor control.

## Documentation  {% id="documentation" %}

Visit the [Computer use](/docs/computer-use) page for full coverage
of features and capabilities.

## gemini-2.5-computer-use-preview-10-2025  {% id="gemini-25-computer-use-preview-10-2025" %}

{% table variant="model" %}
  * Property
  * Description

  ---

  *     {% section class="model-property" %}
  {% icon name="id_card" /%}Model code

    {% /section %}

  * **Gemini API**
    `gemini-2.5-computer-use-preview-10-2025`

  ---

  *     {% section class="model-property" %}
  {% icon name="save" /%}Supported data types

    {% /section %}

  * **Input**
    Image, text
    **Output**
    Text

  ---

  *     {% section class="model-property" %}
  {% icon name="token_auto" /%}Token limits[[*]](/docs/tokens)

    {% /section %}

  * **Input token limit**
    128,000
    **Output token limit**
    64,000

  ---

  *     {% section class="model-property" %}
  {% icon name="123" /%}Versions

    {% /section %}

  * Read the [model version patterns](/docs/models#model-versions) for more details.
    Shut down: `gemini-2.5-computer-use-preview-10-2025`

  ---

  *     {% section class="model-property" %}
  {% icon name="calendar_month" /%}Latest update

    {% /section %}

  * October 2025
{% /table %}

