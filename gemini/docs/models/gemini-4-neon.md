> ## AI Agent Context
> - Full documentation index: https://aistudio.google.com/llms.txt
> - Gemini Docs MCP server (consistent live info): https://gemini-api-docs-mcp.dev
> - Coding agent skills & setup guide: https://aistudio.google.com/docs/coding-agents.md
> - Step-by-step agent setup instructions: https://aistudio.google.com/docs/agent-setup-prompt.md

# Gemini Neon

Gemini Neon (`gemini-4-neon`) brings frontier-level intelligence with fast end-to-end task completion across complex software engineering, knowledge work, and science workflows, featuring a unified 1M-token context window and long decode up to 1M tokens.

[Try in Google AI Studio](https://aistudio.google.com/prompts/new_chat?model=gemini-4-neon)

> **Info:**
> 
>  Use your coding agent to migrate to Gemini Neon:
> 
> ```prompt
> Migrate this project to gemini-4-neon using https://aistudio.google.com/docs/models/gemini-4-neon.md and https://raw.githubusercontent.com/google-gemini/gemini-skills/main/skills/gemini-api-dev/SKILL.md. Ask me to confirm which files or directories to edit first.
> ```

## Documentation {#documentation}

Visit the [What's new in Gemini Neon](/docs/whats-new-gemini-4-neon) page
for full coverage of features, pricing, and migration guidance, or read [Choosing a model](/docs/choosing-a-model) to compare Neon against Carbon, Hydrogen, and Flash-Lite.

## gemini-4-neon {#gemini-4-neon}

<table>
<thead>
<tr>
<th>

Property

</th>
<th>

Description

</th>
</tr>
</thead>
<tbody>
<tr>
<th>

Model code

</th>
<th>

`gemini-4-neon`

</th>
</tr>
<tr>
<td>

Supported data types

</td>
<td>

**Inputs**
Text, Image, Video, Audio, and [Documents](/docs/document-processing) (PDF, Office, OpenDocument)

**Output**
Text

</td>
</tr>
<tr>
<td>

Token limits[[*]](/docs/tokens)

</td>
<td>

**Context window (unified input and output token limit)**
1,048,576

**Max output**
65,536 (default synchronous) / up to 1,048,576 (with [long decode](/docs/long-decode))

</td>
</tr>
<tr>
<td>

Capabilities

</td>
<td>

[**Agentic video understanding**](/docs/video-understanding#agentic-video-understanding)

Supported (defaults to static)

[**Audio generation**](/docs/speech-generation)

not-supported

[**Code execution**](/docs/code-execution)

supported

[**Computer use**](/docs/computer-use)

supported

[**Context caching**](/docs/caching)

Supported (Implicit only)

Note: Explicit caching is not supported.

[**File search**](/docs/file-search)

supported

[**Function calling**](/docs/function-calling)

supported

[**Grounding with Google Maps**](/docs/maps-grounding)

supported

[**Grounding with Google Search**](/docs/google-search)

supported

[**Image generation**](/docs/image-generation)

not-supported

[**Live API**](/docs/live-api)

not-supported

[**Structured outputs**](/docs/structured-output)

supported

[**Thinking**](/docs/thinking)

Supported (low, medium, high, xhigh)

[**Tool retrieval**](/docs/tool-retrieval)

Supported (Preview)

[**URL context**](/docs/url-context)

supported

</td>
</tr>
<tr>
<td>

Consumption options

</td>
<td>

[**Batch API**](/docs/batch-api)

supported

[**Flex inference**](/docs/flex-inference)

supported

[**Priority inference**](/docs/priority-inference)

supported

</td>
</tr>
<tr>
<td>

Versions

</td>
<td>

Read the [model version patterns](/docs/models#model-versions) for more details.

*   Stable: `gemini-4-neon`

</td>
</tr>
<tr>
<td>

Latest update

</td>
<td>

November 2026

</td>
</tr>
<tr>
<td>

Model card

</td>
<td>

[Model card](https://deepmind.google/models/model-cards/gemini-4-neon/)

</td>
</tr>
<tr>
<td>

Pricing

</td>
<td>

See [Pricing](/docs/models/gemini-4-neon#pricing) below.

</td>
</tr>
</tbody>
</table>

## Pricing {#pricing}

> **Note:**
> 
> Gemini Neon is not available on the Free tier. Every token the model processes is counted and billed, including thinking tokens and internal tool system instructions and function declarations when using grounding.

Standard

<table>
<thead>
<tr>
<th>

Feature

</th>
<th>

Free Tier

</th>
<th>

Paid Tier, per 1M tokens in USD

</th>
</tr>
</thead>
<tbody>
<tr>
<th>

Input price

</th>
<th>

Not available

</th>
<th>

$3.00

</th>
</tr>
<tr>
<td>

Output price (including thinking tokens)

</td>
<td>

Not available

</td>
<td>

$15.00

</td>
</tr>
<tr>
<td>

Context caching price

</td>
<td>

Not available

</td>
<td>

$0.15   
Implicit caching only (explicit caching is not supported).

</td>
</tr>
<tr>
<td>

Grounding with Google Search*

</td>
<td>

Not available

</td>
<td>

5,000 free search queries per month (shared across all Gemini 3 and newer models),
then $14 per 1,000 search queries (subject to a default [daily cap](/docs/pricing#pricing-for-tools) of 1,500 grounded API requests per day).

</td>
</tr>
<tr>
<td>

Grounding with Google Maps

</td>
<td>

Not available

</td>
<td>

5,000 requests per month (free, shared across all Gemini 3 and newer models), then $14 / 1,000
search queries.

</td>
</tr>
<tr>
<td>

Used to improve our products

</td>
<td>

Not available

</td>
<td>

[No](/docs/terms)

</td>
</tr>
</tbody>
</table>

* A customer-submitted request to Gemini may result in one or
more queries to Google Search. You will be charged for each individual search
query performed. See [Counting billed search
queries](/docs/google-search#counting-billed-search-queries).


Batch

<table>
<thead>
<tr>
<th>

Feature

</th>
<th>

Free Tier

</th>
<th>

Paid Tier, per 1M tokens in USD

</th>
</tr>
</thead>
<tbody>
<tr>
<th>

Input price

</th>
<th>

Not available

</th>
<th>

$1.50

</th>
</tr>
<tr>
<td>

Output price (including thinking tokens)

</td>
<td>

Not available

</td>
<td>

$7.50

</td>
</tr>
<tr>
<td>

Context caching price

</td>
<td>

Not available

</td>
<td>

$0.075   
Implicit caching only (explicit caching is not supported).

</td>
</tr>
<tr>
<td>

Used to improve our products

</td>
<td>

Not available

</td>
<td>

[No](/docs/terms)

</td>
</tr>
</tbody>
</table>

Flex

<table>
<thead>
<tr>
<th>

Feature

</th>
<th>

Free Tier

</th>
<th>

Paid Tier, per 1M tokens in USD

</th>
</tr>
</thead>
<tbody>
<tr>
<th>

Input price

</th>
<th>

Not available

</th>
<th>

$1.50

</th>
</tr>
<tr>
<td>

Output price (including thinking tokens)

</td>
<td>

Not available

</td>
<td>

$7.50

</td>
</tr>
<tr>
<td>

Context caching price

</td>
<td>

Not available

</td>
<td>

$0.075   
Implicit caching only (explicit caching is not supported).

</td>
</tr>
<tr>
<td>

Used to improve our products

</td>
<td>

Not available

</td>
<td>

[No](/docs/terms)

</td>
</tr>
</tbody>
</table>

Priority

<table>
<thead>
<tr>
<th>

Feature

</th>
<th>

Free Tier

</th>
<th>

Paid Tier, per 1M tokens in USD

</th>
</tr>
</thead>
<tbody>
<tr>
<th>

Input price

</th>
<th>

Not available

</th>
<th>

$5.40

</th>
</tr>
<tr>
<td>

Output price (including thinking tokens)

</td>
<td>

Not available

</td>
<td>

$27.00

</td>
</tr>
<tr>
<td>

Context caching price

</td>
<td>

Not available

</td>
<td>

$0.27   
Implicit caching only (explicit caching is not supported).

</td>
</tr>
<tr>
<td>

Grounding with Google Search*

</td>
<td>

Not available

</td>
<td>

5,000 free search queries per month (shared across all Gemini 3 and newer models),
then $14 per 1,000 search queries (subject to a default [daily cap](/docs/pricing#pricing-for-tools) of 1,500 grounded API requests per day).

</td>
</tr>
<tr>
<td>

Grounding with Google Maps

</td>
<td>

Not available

</td>
<td>

5,000 requests per month (free, shared across all Gemini 3 and newer models), then $14 / 1,000
search queries.

</td>
</tr>
<tr>
<td>

Used to improve our products

</td>
<td>

Not available

</td>
<td>

[No](/docs/terms)

</td>
</tr>
</tbody>
</table>

* A customer-submitted request to Gemini may result in one or
more queries to Google Search. You will be charged for each individual search
query performed. See [Counting billed search
queries](/docs/google-search#counting-billed-search-queries).


Contributor

> **Note:**
> 
> The Gemini API Contributor Tier is invite-only and gives you 50% off Standard
> token rates. In exchange, Google may use your prompts and responses on
> participating models to improve our products. Speed and reliability match
> [Standard Tier inference](/docs/optimization). If you're eligible, you'll
> receive an email invite and see a banner in Google AI Studio.

<table>
<thead>
<tr>
<th>

Feature

</th>
<th>

Free Tier

</th>
<th>

Paid Tier, per 1M tokens in USD*

</th>
</tr>
</thead>
<tbody>
<tr>
<th>

Input price

</th>
<th>

Not available

</th>
<th>

$1.50

</th>
</tr>
<tr>
<td>

Output price (including thinking tokens)

</td>
<td>

Not available

</td>
<td>

$7.50

</td>
</tr>
<tr>
<td>

Context caching price

</td>
<td>

Not available

</td>
<td>

$0.075   
Implicit caching only (explicit caching is not supported).

</td>
</tr>
<tr>
<td>

Used to improve our products

</td>
<td>

Not available

</td>
<td>

[Yes](/docs/logs-policy#contributor-tier)

</td>
</tr>
</tbody>
</table>

* Discounts and model availability are subject to change.


## Performance {#performance}

The following table compares Gemini Neon with other models across standard benchmarks. Bold values mark the highest score in each row.

<table>
<thead>
<tr>
<th>

Category

</th>
<th>

Benchmark

</th>
<th>

Gemini Neon

</th>
<th>

Claude Opus 5.5

</th>
<th>

GPT-6.2 Sol

</th>
</tr>
</thead>
<tbody>
<tr>
<th>

Capability indices

</th>
<th>

AA Index v5.0.1

</th>
<th>

**61**

</th>
<th>

59

</th>
<th>

57

</th>
</tr>
<tr>
<td></td>
<td>

Vals Index v2.2

</td>
<td>

**70.9%**

</td>
<td>

70.1%

</td>
<td>

66.1%

</td>
</tr>
<tr>
<td>

Agentic coding

</td>
<td>

CursorBench 4.1 (score)

</td>
<td>

**65.4%**

</td>
<td>

58.1%

</td>
<td>

\-

</td>
</tr>
<tr>
<td></td>
<td>

Terminal-Bench 4.1 (cheating-adjusted accuracy)

</td>
<td>

65.2%

</td>
<td>

**65.8%**

</td>
<td>

61.5%

</td>
</tr>
<tr>
<td></td>
<td>

FrontierCode 2.0 (main score)

</td>
<td>

46.2%

</td>
<td>

**47.3%**

</td>
<td>

43.8%

</td>
</tr>
<tr>
<td></td>
<td>

SWE-sweep (provider harness)

</td>
<td>

**39.0%**

</td>
<td>

10.1%

</td>
<td>

8.3%

</td>
</tr>
<tr>
<td></td>
<td>

SWE-sweep (Mini-SWE harness)

</td>
<td>

**12.8%**

</td>
<td>

3.6%

</td>
<td>

11.6%

</td>
</tr>
<tr>
<td>

Knowledge work

</td>
<td>

AutomationBench

</td>
<td>

**56.3%**

</td>
<td>

42.5%

</td>
<td>

41.3%

</td>
</tr>
<tr>
<td></td>
<td>

Agents' Last Exam v1.1

</td>
<td>

**75.8%**

</td>
<td>

71.6%

</td>
<td>

73.0%

</td>
</tr>
<tr>
<td>

Science and math

</td>
<td>

RiemannBench

</td>
<td>

**84.0%**

</td>
<td>

80.0%

</td>
<td>

80.0%

</td>
</tr>
<tr>
<td></td>
<td>

Terminal-Bench-Science 0.1

</td>
<td>

**70.5%**

</td>
<td>

63.3%

</td>
<td>

68.0%

</td>
</tr>
<tr>
<td>

Reasoning

</td>
<td>

HLE-Diamond

</td>
<td>

**71.3%**

</td>
<td>

67.9%

</td>
<td>

64.0%

</td>
</tr>
<tr>
<td>

Multimodal understanding

</td>
<td>

MKA (Climb WSR)

</td>
<td>

**56.5%**

</td>
<td>

53.0%

</td>
<td>

52.7%

</td>
</tr>
<tr>
<td></td>
<td>

Chartography

</td>
<td>

73.5%

</td>
<td>

66.3%

</td>
<td>

**75.1%**

</td>
</tr>
<tr>
<td></td>
<td>

LVBench

</td>
<td>

**89.0%**

</td>
<td>

83.7%

</td>
<td>

87.6%

</td>
</tr>
<tr>
<td>

Long context

</td>
<td>

GraphWalks (256k to 1M, BFS F1)

</td>
<td>

**95.2%**

</td>
<td>

66.8%

</td>
<td>

80.1%

</td>
</tr>
<tr>
<td>

Cybersecurity

</td>
<td>

CWE-Bench v2

</td>
<td>

**70.7%**

</td>
<td>

67.1%

</td>
<td>

66.0%

</td>
</tr>
<tr>
<td></td>
<td>

SEC-bench Pro

</td>
<td>

**90.5%**

</td>
<td>

\-

</td>
<td>

88.3%

</td>
</tr>
<tr>
<td></td>
<td>

WebExploitBench v1.2

</td>
<td>

**51.3%**

</td>
<td>

37.1%

</td>
<td>

\-

</td>
</tr>
</tbody>
</table>

Cybersecurity benchmark results reflect performance when accessed through the [Fairwind Program](https://deepmind.google/fairwind-program/) rather than the standard public endpoint. See the [Gemini Neon evaluation methodology](https://deepmind.google/models/evals-methodology/gemini-4-neon) for details.

