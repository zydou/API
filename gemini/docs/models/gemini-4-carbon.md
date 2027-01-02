> ## AI Agent Context
> - Full documentation index: https://aistudio.google.com/llms.txt
> - Gemini Docs MCP server (consistent live info): https://gemini-api-docs-mcp.dev
> - Coding agent skills & setup guide: https://aistudio.google.com/docs/coding-agents.md
> - Step-by-step agent setup instructions: https://aistudio.google.com/docs/agent-setup-prompt.md

# Gemini Carbon

Gemini Carbon (`gemini-4-carbon`) is our most capable reasoning model, built for complex software engineering, mathematical and scientific problem solving, high factual accuracy, autonomous multi-step agents, and long decode up to 1M tokens.

[Try in Google AI Studio](https://aistudio.google.com/prompts/new_chat?model=gemini-4-carbon)

> **Info:**
> 
>  Use your coding agent to migrate to Gemini Carbon:
> 
> ```prompt
> Migrate this project to gemini-4-carbon using https://aistudio.google.com/docs/models/gemini-4-carbon.md and https://raw.githubusercontent.com/google-gemini/gemini-skills/main/skills/gemini-api-dev/SKILL.md. Ask me to confirm which files or directories to edit first.
> ```

## Documentation {#documentation}

Visit the [What's new in Gemini Carbon](/docs/whats-new-gemini-4-carbon) page
for full coverage of features, API changes, and migration guidance, or read [Choosing a model](/docs/choosing-a-model) to compare Carbon against Neon, Hydrogen, and Flash-Lite.

## gemini-4-carbon {#gemini-4-carbon}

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

`gemini-4-carbon`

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

Supported (low, medium, high)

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

*   Stable: `gemini-4-carbon`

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

[Model card](https://deepmind.google/models/model-cards/gemini-4-carbon/)

</td>
</tr>
<tr>
<td>

Pricing

</td>
<td>

See [Pricing](/docs/models/gemini-4-carbon#pricing) below.

</td>
</tr>
</tbody>
</table>

## Pricing {#pricing}

> **Note:**
> 
> Gemini Carbon is not available on the Free tier. Every token the model processes is counted and billed, including thinking tokens and internal tool system instructions and function declarations when using grounding.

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

$4.00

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

$20.00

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

$0.20   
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

$2.00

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

$10.00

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

$0.10   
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

$2.00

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

$10.00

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

$0.10   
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

$7.20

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

$36.00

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

$0.36   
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

$2.00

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

$10.00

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

$0.10   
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

The following table compares Gemini Carbon with other models across standard benchmarks. Bold values mark the highest score in each row.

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

Gemini Carbon

</th>
<th>

GPT-6 Astra

</th>
<th>

Claude Opus 5.5

</th>
<th>

Claude Fable 5.1

</th>
</tr>
</thead>
<tbody>
<tr>
<th>

General capabilities

</th>
<th>

AA Index v5.0

</th>
<th>

**59**

</th>
<th>

57

</th>
<th>

58

</th>
<th>

49

</th>
</tr>
<tr>
<td></td>
<td>

Vals Index v2.2

</td>
<td>

**70.4%**

</td>
<td>

65.0%

</td>
<td>

70.2%

</td>
<td>

\-

</td>
</tr>
<tr>
<td>

Agentic coding

</td>
<td>

SWE-sweep (mini-SWE)

</td>
<td>

**9.6%**

</td>
<td>

9.5%

</td>
<td>

3.6%

</td>
<td>

2.9%

</td>
</tr>
<tr>
<td></td>
<td>

FrontierSWE 2

</td>
<td>

61.2%

</td>
<td>

**65.5%**

</td>
<td>

62.3%

</td>
<td>

56.3%

</td>
</tr>
<tr>
<td></td>
<td>

Terminal-Bench 4.0 (AA)

</td>
<td>

**65.2%**

</td>
<td>

59.1%

</td>
<td>

59.6%

</td>
<td>

52.0%

</td>
</tr>
<tr>
<td>

Computer use

</td>
<td>

Agents' Last Exam v1.1 (score)

</td>
<td>

**77.4%**

</td>
<td>

73.1%

</td>
<td>

71.6%

</td>
<td>

\-

</td>
</tr>
<tr>
<td></td>
<td>

OSWorld-2.1 (offline subset)

</td>
<td>

81.5%

</td>
<td>

80.9%

</td>
<td>

**87.2%**

</td>
<td>

76.8%

</td>
</tr>
<tr>
<td>

Knowledge work

</td>
<td>

AutomationBench (Zapier)

</td>
<td>

**53.9%**

</td>
<td>

41.4%

</td>
<td>

42.5%

</td>
<td>

31.4%

</td>
</tr>
<tr>
<td></td>
<td>

Vending-Bench 2 (bank balance, USD)

</td>
<td>

**$16,484**

</td>
<td>

$15,515

</td>
<td>

$9,235

</td>
<td>

$5,422

</td>
</tr>
<tr>
<td>

Multimodal understanding

</td>
<td>

Chartography

</td>
<td>

**72.5%**

</td>
<td>

71.0%

</td>
<td>

66.3%

</td>
<td>

46.2%

</td>
</tr>
<tr>
<td></td>
<td>

Blueprint-Bench 2 (similarity score)

</td>
<td>

**58.6%**

</td>
<td>

49.7%

</td>
<td>

51.2%

</td>
<td>

41.9%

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

**96.2%**

</td>
<td>

71.8%

</td>
<td>

66.8%

</td>
<td>

65.0%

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

**80.0%**

</td>
<td>

72.0%

</td>
<td>

69.6%

</td>
<td>

65.6%

</td>
</tr>
<tr>
<td></td>
<td>

Terminal-Bench-Science 0.1 (AA)

</td>
<td>

**64.8%**

</td>
<td>

63.3%

</td>
<td>

59.0%

</td>
<td>

43.3%

</td>
</tr>
<tr>
<td>

Cybersecurity

</td>
<td>

CWE-bench

</td>
<td>

**71.0%**

</td>
<td>

68.0%

</td>
<td>

67.0%

</td>
<td>

58.0%

</td>
</tr>
<tr>
<td></td>
<td>

ExploitGym

</td>
<td>

**54.8%**

</td>
<td>

42.4%

</td>
<td>

34.5%

</td>
<td>

\-

</td>
</tr>
<tr>
<td></td>
<td>

SEC-bench Pro

</td>
<td>

**88.2%**

</td>
<td>

85.4%

</td>
<td>

\-

</td>
<td>

\-

</td>
</tr>
</tbody>
</table>

Cybersecurity benchmark results reflect performance when accessed through the [Fairwind Program](https://deepmind.google/fairwind-program/) rather than the standard public endpoint. See the [Gemini Carbon evaluation methodology](https://deepmind.google/models/evals-methodology/gemini-4-carbon) for details.

