> ## AI Agent Context
> - Full documentation index: https://aistudio.google.com/llms.txt
> - Gemini Docs MCP server (consistent live info): https://gemini-api-docs-mcp.dev
> - Coding agent skills & setup guide: https://aistudio.google.com/docs/coding-agents.md
> - Step-by-step agent setup instructions: https://aistudio.google.com/docs/agent-setup-prompt.md

# Veo 2.0

{% callout type="warning" %}
  This model was [shut down](/docs/deprecations) on **June 30, 2026**; migrate to [Gemini Omni Flash](/docs/models/gemini-omni-flash) (`gemini-omni-1.2-flash`) or the GA models available through the [Gemini Enterprise Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/veo/3-1-generate) to avoid service interruptions.

{% /callout %}

Our robust and reliable stable video generation model, providing consistent
performance for production-ready workflows. Veo 2.0 is best for standard 1080p
content creation, social media assets, and high-volume video tasks that
prioritize reliable character consistency and predictable sub-second generation
speeds.

## Documentation  {% id="documentation" %}

Visit the [Video generation](/docs/video) page for full coverage of
features and capabilities.

## veo-2.0-generate-001  {% id="veo-20-generate-001" %}

{% table variant="model" %}
  * Property
  * Description

  ---

  *     {% section class="model-property" %}
  {% icon name="id_card" /%}Model code

    {% /section %}

  * **Gemini API**
    `veo-2.0-generate-001`

  ---

  *     {% section class="model-property" %}
  {% icon name="save" /%}Supported data types

    {% /section %}

  *     **Input** Text, image

    **Output** Video


  ---

  *     {% section class="model-property" %}
  {% icon name="token_auto" /%}Limits

    {% /section %}

  *     **Text input** N/A

    **Image input** Any image resolution and aspect ratio up to 20MB file size

    **Output video** Up to 2


  ---

  *     {% section class="model-property" %}
  {% icon name="calendar_month" /%}Latest update

    {% /section %}

  * April 2025
{% /table %}

