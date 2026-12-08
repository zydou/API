> ## AI Agent Context
> - Full documentation index: https://aistudio.google.com/llms.txt
> - Gemini Docs MCP server (consistent live info): https://gemini-api-docs-mcp.dev
> - Coding agent skills & setup guide: https://aistudio.google.com/docs/coding-agents.md
> - Step-by-step agent setup instructions: https://aistudio.google.com/docs/agent-setup-prompt.md

# Deep Research Max preview

Maximum comprehensiveness for automated context gathering and synthesis. Deep
Research Max is optimized for long-running, accuracy-critical investigations
that synthesize complex information from hundreds of public web sources and
private workspace data into comprehensive, cited reports. It supports
collaborative planning, visualization, MCP servers, and File Search.

## Documentation  {% id="documentation" %}

Visit the [Deep Research](/docs/deep-research) page for full coverage
of features and capabilities.

## deep-research-max-preview-04-2026  {% id="deep-research-max-preview-04-2026" %}

{% table variant="model" %}
  * Property
  * Description

  ---

  *     {% section class="model-property" %}
  {% icon name="id_card" /%}Agent code

    {% /section %}

  * **Interactions API**
    `deep-research-max-preview-04-2026`

  ---

  *     {% section class="model-property" %}
  {% icon name="save" /%}Supported data types

    {% /section %}

  * **Input**
    Text, Image, PDF, Audio, Video
    **Output**
    Text (Cited Reports), Images

  ---

  *     {% section class="model-property" %}
  {% icon name="token_auto" /%}Token limits[[*]](/docs/tokens)

    {% /section %}

  * **Input context window**
    1,048,576
    **Output token limit**
    65,536

  ---

  *     {% section class="model-property" %}
  {% icon name="123" /%}Versions

    {% /section %}

  * Read the [model version patterns](/docs/models#model-versions) for more details.
    Preview: `deep-research-max-preview-04-2026`

  ---

  *     {% section class="model-property" %}
  {% icon name="calendar_month" /%}Latest update

    {% /section %}

  * April 2026

  ---

  *     {% section class="model-property" %}
  {% icon name="paid" /%}Pricing

    {% /section %}

  * See [Pricing](/docs/models/deep-research-max-preview-04-2026#pricing) below.
{% /table %}

## Pricing  {% id="pricing" %}

{% table %}
  * Feature
  * Model
  * Tools

  ---

  * [Gemini Deep Research agent](/docs/deep-research)
  * All model inference is charged at standard Gemini list rates, including
    input,    
    output, and intermediate input / reasoning tokens generated during agentic    
    loops.
  * Tool usage fees apply per existing pricing structure, maintaining standard   
    distinctions for Search Grounding (retrieved tokens excluded) versus    
    Url_context / File Search (retrieved tokens included in all other tools).

  ---

  * [Managed agents in Gemini API](/docs/agents)
  * All model inference is charged at standard Gemini list rates, including
    input,    
    output, and intermediate input / reasoning tokens generated during agentic    
    loops.
  * Environment compute (CPU, memory, sandbox execution) is not billed during
    the preview period.

  ---

  * [Antigravity Agent](/docs/antigravity-agent)
  * All model inference is charged at standard Gemini list rates, including
    input,    
    output, and intermediate input / reasoning tokens generated during agentic    
    loops.
  * Environment compute (CPU, memory, sandbox execution) is not billed during
    the    
    preview period.
{% /table %}

