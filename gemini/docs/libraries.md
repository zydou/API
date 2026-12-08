> ## AI Agent Context
> - Full documentation index: https://aistudio.google.com/llms.txt
> - Gemini Docs MCP server (consistent live info): https://gemini-api-docs-mcp.dev
> - Coding agent skills & setup guide: https://aistudio.google.com/docs/coding-agents.md
> - Step-by-step agent setup instructions: https://aistudio.google.com/docs/agent-setup-prompt.md

# Gemini API libraries

When building with the Gemini API, we recommend using the **Google GenAI SDK**.
These are the official, production-ready libraries that we develop and maintain
for the most popular languages. They are in [General Availability](/docs/libraries#new-libraries) and used in all our official
documentation and examples.

{% callout type="note" %}
  Note: If you're using one of our legacy libraries, we strongly recommend you
  [migrate](/docs/migrate) to the Google GenAI SDK. Review the
  [legacy libraries](/docs/libraries#previous-sdks) section for more
  information. If you're using an AI coding assistant, install the
  [Gemini API development skill](/docs/coding-agents) to give your
  agent access to the latest documentation and best practices.

{% /callout %}

If you're new to the Gemini API, follow our [Get started guide](/docs/get-started) to get started.

## Language support and installation  {% id="install" %}

The Google GenAI SDK is available for the Python, JavaScript/TypeScript, Go and
Java languages. You can install each language's library using package managers,
or visit their GitHub repos for further engagement:

{% tabs %}
  {% tab label="Python" %}
  * Library: [`google-genai`](https://pypi.org/project/google-genai)

  * GitHub Repository: [googleapis/python-genai](https://github.com/googleapis/python-genai)

  * Installation: `pip install google-genai`


  {% /tab %}

  {% tab label="JavaScript" %}
  * Library: [`@google/genai`](https://www.npmjs.com/package/@google/genai)

  * GitHub Repository: [googleapis/js-genai](https://github.com/googleapis/js-genai)

  * Installation: `npm install @google/genai`


  {% /tab %}

  {% tab label="Go" %}
  * Library: [`google.golang.org/genai`](https://pkg.go.dev/google.golang.org/genai)

  * GitHub Repository: [googleapis/go-genai](https://github.com/googleapis/go-genai)

  * Installation: `go get google.golang.org/genai`


  {% /tab %}

  {% tab label="Java" %}
  * Library: `google-genai`

  * GitHub Repository: [googleapis/java-genai](https://github.com/googleapis/java-genai)

  * Installation: If you're using Maven, add the following to your dependencies:

    ```xml
    <dependencies>
      <dependency>
        <groupId>com.google.genai</groupId>
        <artifactId>google-genai</artifactId>
        <version>1.0.0</version>
      </dependency>
    </dependencies>
    ```


  {% /tab %}

  {% tab label=C# (.NET) %}
  * Library: `Google.GenAI`

  * GitHub Repository: [googleapis/dotnet-genai](https://googleapis.github.io/dotnet-genai/)

  * Installation: `dotnet add package Google.GenAI`


  {% /tab %}

{% /tabs %}

{% callout type="note" %}
  For shell scripts, CI pipelines, and local coding agents that do not need an SDK
  dependency, use the [Gemini API CLI](/docs/cli) (`gemini-api`).

{% /callout %}

## General availability  {% id="new-libraries" %}

As of May 2025, the Google GenAI SDK has reached General Availability (GA)
across all supported platforms and are the recommended libraries to access the
Gemini API. They are stable, fully supported for production use, and are
actively maintained. They provide access to the latest features, and offer the
best performance working with Gemini.

If you're using one of our legacy libraries,
we strongly recommend you migrate so that you can access the latest features and
get the best performance working with Gemini. Review the [legacy libraries](/docs/libraries#previous-sdks) section for more information.

## Legacy libraries and migration  {% id="previous-sdks" %}

If you are using one of our legacy libraries, we recommend that you
[migrate to the new libraries](/docs/migrate).

The legacy libraries don't provide access to recent features (such as
[Live API](/docs/live-api) and [Veo](/docs/video)) and are
deprecated as of November 30th, 2025.

Each legacy library's support status varies, detailed in the following table:

| Language | Legacy library | Support status | Recommended library |
| :--- | :--- | :--- | :--- |
| **Python** | [`google-generativeai`](https://github.com/google-gemini/deprecated-generative-ai-python) | Not actively maintained | [`google-genai`](https://github.com/googleapis/python-genai) |
| **JavaScript/TypeScript** | [`@google/generativeai`](https://github.com/google-gemini/generative-ai-js) | Not actively maintained | [`@google/genai`](https://github.com/googleapis/js-genai) |
| **Go** | [`google.golang.org/generative-ai`](https://github.com/google/generative-ai-go) | Not actively maintained | [`google.golang.org/genai`](https://github.com/googleapis/go-genai) |
| **Dart and Flutter** | [`google_generative_ai`](https://pub.dev/packages/google_generative_ai/install) | Not actively maintained | Use [Genkit Dart](https://genkit.dev/docs/dart/get-started/) or [Firebase AI Logic](https://pub.dev/packages/firebase_ai) |
| **Swift** | [`generative-ai-swift`](https://github.com/google/generative-ai-swift) | Not actively maintained | Use [Firebase AI Logic](https://firebase.google.com/products/firebase-ai-logic) |
| **Android** | [`generative-ai-android`](https://github.com/google-gemini/generative-ai-android) | Not actively maintained | Use [Firebase AI Logic](https://firebase.google.com/products/firebase-ai-logic) |

**Note for Java developers:** There was no legacy Google-provided Java SDK for
the Gemini API, so no migration from a previous Google library is required. You
can start directly with the new library in the
[Language support and installation](/docs/libraries#install) section.

