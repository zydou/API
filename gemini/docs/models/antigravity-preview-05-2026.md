> ## AI Agent Context
> - Full documentation index: https://aistudio.google.com/llms.txt
> - Gemini Docs MCP server (consistent live info): https://gemini-api-docs-mcp.dev
> - Coding agent skills & setup guide: https://aistudio.google.com/docs/coding-agents.md
> - Step-by-step agent setup instructions: https://aistudio.google.com/docs/agent-setup-prompt.md

# Antigravity preview

{% callout type="warning" %}
  `antigravity-preview-05-2026` is [deprecated](/docs/deprecations#managed-agents) and will be shut down on October 5, 2026. Migrate to [`antigravity-preview-09-2026`](/docs/models/antigravity-preview-09-2026).

{% /callout %}

A powerful general-purpose managed agent designed for autonomous, multi-step
workflows. This model plans, reasons, runs code, manages files, and searches the
web inside a secure, isolated Linux sandbox hosted by Google.

## Documentation  {% id="documentation" %}

Visit the [Antigravity Agent](/docs/antigravity-agent) page for full
coverage of features, capabilities, and code samples.

## antigravity-preview-05-2026  {% id="antigravity-preview-05-2026" %}

{% table variant="model" %}
  * Property
  * Description

  ---

  *     {% section class="model-property" %}
  {% icon name="id_card" /%}Agent code

    {% /section %}

  * **Interactions API**
    `antigravity-preview-05-2026`

  ---

  *     {% section class="model-property" %}
  {% icon name="save" /%}Supported data types

    {% /section %}

  * **Input**
    Text, Image
    **Output**
    Text

  ---

  *     {% section class="model-property" %}
  {% icon name="token_auto" /%}Token limits[[*]](/docs/tokens)

    {% /section %}

  * **Input context window**
    1,048,576 (compacted at ~135k)
    **Output token limit**
    65,536

  ---

  *     {% section class="model-property" %}
  {% icon name="123" /%}Versions

    {% /section %}

  * Read the [model version patterns](/docs/models#model-versions) for more details.
    Preview: `antigravity-preview-05-2026`

  ---

  *     {% section class="model-property" %}
  {% icon name="calendar_month" /%}Latest update

    {% /section %}

  * May 2026
{% /table %}

