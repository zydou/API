> ## AI Agent Context
> - Full documentation index: https://aistudio.google.com/llms.txt
> - Gemini Docs MCP server (consistent live info): https://gemini-api-docs-mcp.dev
> - Coding agent skills & setup guide: https://aistudio.google.com/docs/coding-agents.md
> - Step-by-step agent setup instructions: https://aistudio.google.com/docs/agent-setup-prompt.md

# Market research agent with Gemini and the AI SDK by Vercel

The [AI SDK by Vercel](https://ai-sdk.dev) is a powerful open-source library for
building AI-powered applications, user interfaces, and agents in TypeScript.

This guide will walk you through building a Node.js application with TypeScript
that uses the AI SDK to connect with the Gemini API via the [Google Generative AI Provider](https://ai-sdk.dev/providers/ai-sdk-providers/google) and perform automated market trend analysis. The final
application will:

1. Use Gemini with Google Search to research current market trends.
2. Extract structured data from the research to generate charts.
3. Combine the research and charts into a professional HTML report and save it as a PDF.

## Prerequisites  {% id="prerequisites" %}

To complete this guide, you'll need:

- A Gemini API key. You can create one for free in [Google AI Studio](https://aistudio.google.com/apikey).
- [Node.js](https://nodejs.org/en/download) version 18 or later.
- A package manager, such as `npm`, `pnpm`, or `yarn`.

{% callout type="note" %}
  While this guide focuses on a Node.js environment, the AI SDK is
  also fully compatible with browser-based frameworks like [Next.js](https://nextjs.org/).

{% /callout %}

## Set up your application  {% id="setup" %}

First, create a new directory for your project and initialize it.

{% tabs %}
  {% tab label="npm" %}
  ```posix-terminal
  mkdir market-trend-app
  
  cd market-trend-app
  
  npm init -y
  ```

  {% /tab %}

  {% tab label="pnpm" %}
  ```posix-terminal
  mkdir market-trend-app
  
  cd market-trend-app
  
  pnpm init
  ```

  {% /tab %}

  {% tab label="yarn" %}
  ```posix-terminal
  mkdir market-trend-app
  
  cd market-trend-app
  
  yarn init -y
  ```

  {% /tab %}

{% /tabs %}

### Install dependencies  {% id="install-dependencies" %}

Next, install the AI SDK, the Google Generative AI provider, and other
necessary dependencies.

{% tabs %}
  {% tab label="npm" %}
  ```posix-terminal
  npm install ai @ai-sdk/google zod
  
  npm install -D @types/node tsx typescript && npx tsc --init
  ```

  To prevent a TypeScript compiler error, comment out the following line in
    the generated `tsconfig.json`:

  ```json
  //"verbatimModuleSyntax": true,
  ```

  {% /tab %}

  {% tab label="pnpm" %}
  ```posix-terminal
  pnpm add ai @ai-sdk/google zod
  
  pnpm add -D @types/node tsx typescript
  ```

  {% /tab %}

  {% tab label="yarn" %}
  ```posix-terminal
  yarn add ai @ai-sdk/google zod
  
  yarn add -D @types/node tsx typescript && yarn tsc --init
  ```

  To prevent a TypeScript compiler error, comment out the following line in
    the generated `tsconfig.json`:

  ```json
  //"verbatimModuleSyntax": true,
  ```

  {% /tab %}

{% /tabs %}

This application will also use the third-party packages [Puppeteer](https://pptr.dev/)
and [Chart.js](https://www.chartjs.org) for rendering charts and
creating a PDF:

{% tabs %}
  {% tab label="npm" %}
  ```posix-terminal
  npm install puppeteer chart.js
  
  npm install -D @types/chart.js
  ```

  {% /tab %}

  {% tab label="pnpm" %}
  ```posix-terminal
  pnpm add puppeteer chart.js
  
  pnpm add -D @types/chart.js
  ```

  {% /tab %}

  {% tab label="yarn" %}
  ```posix-terminal
  yarn add puppeteer chart.js
  
  yarn add -D @types/chart.js
  ```

  {% /tab %}

{% /tabs %}

The `puppeteer` package requires running a script to download the Chromium
browser. Your package manager may ask for approval, so ensure you approve the
script when prompted.

### Configure your API key  {% id="set-up-api-key" %}

Set the `GOOGLE_GENERATIVE_AI_API_KEY` environment variable with your Gemini API
key. The Google Generative AI Provider automatically looks for your API key in
this environment variable.

{% tabs %}
  {% tab label="MacOS/Linux" %}
  ```posix-terminal
  export GOOGLE_GENERATIVE_AI_API_KEY="YOUR_API_KEY_HERE"
  ```

  {% /tab %}

  {% tab label="Powershell" %}
  ```posix-terminal
  setx GOOGLE_GENERATIVE_AI_API_KEY "YOUR_API_KEY_HERE"
  ```

  {% /tab %}

{% /tabs %}

## Create your application  {% id="create-application" %}

Now, let's create the main file for our application. Create a new file named
`main.ts` in your project directory. You'll build up the logic in this file
step-by-step.

For a quick test to ensure everything is set up correctly, add the following
code to `main.ts`. This basic example uses `generateText` to get a simple
response from Gemini.

```ts
import { google } from "@ai-sdk/google";
import { generateText } from "ai";

async function main() {
  const { text } = await generateText({
    model: google("gemini-4-hydrogen"),
    prompt: 'What is plant-based milk?',
  });

  console.log(text);
}

main().catch(console.error);
```

Before adding more complexity, run this script to verify that your environment
is configured correctly. Run the following command in your terminal:

{% tabs %}
  {% tab label="npm" %}
  ```posix-terminal
  npx tsc && node main.js
  ```

  {% /tab %}

  {% tab label="pnpm" %}
  ```posix-terminal
  pnpm tsx main.ts
  ```

  {% /tab %}

  {% tab label="yarn" %}
  ```posix-terminal
  yarn tsc && node main.js
  ```

  {% /tab %}

{% /tabs %}

If everything is set up correctly, you'll see Gemini's response printed to the
console.

## Perform market research with Google Search  {% id="market-research" %}

To get up-to-date information, you can enable the
[Google Search](/docs/google-search) tool for Gemini. When this tool
is active, the model can search the web to answer the prompt and will return
the sources it used.

Replace the content of `main.ts` with the following code to perform the first
step of our analysis.

```ts
import { google } from "@ai-sdk/google";
import { generateText } from "ai";

async function main() {
  // Step 1: Search market trends
  const { text: marketTrends, sources } = await generateText({
    model: google("gemini-4-hydrogen"),
    tools: {
      google_search: google.tools.googleSearch({}),
    },
    prompt: `Search the web for market trends for plant-based milk in North America for 2024-2025.
          I need to know the market size, key players and their market share, and primary consumer drivers.
          `,
  });

  console.log("Market trends found:\n", marketTrends);
  // To see the sources, uncomment the following line:
  // console.log("Sources:\n", sources);
}

main().catch(console.error);
```

## Extract chart data  {% id="extract-chart-data" %}

Next, let's process the research text to extract structured data suitable for
charts. Use the AI SDK's `generateObject` function along with a `zod`
schema to define the exact data structure.

Also create a helper function to convert this structured data into a
configuration that `Chart.js` can understand.

Add the following code to `main.ts`. Note the new imports and the added
"Step 2".

```ts
import { google } from "@ai-sdk/google";
import { generateText, generateObject } from "ai";
import { z } from "zod/v4";
import { ChartConfiguration } from "chart.js";

// Helper function to create Chart.js configurations
function createChartConfig({labels, data, label, type, colors,}: {
  labels: string[];
  data: number[];
  label: string;
  type: "bar" | "line";
  colors: string[];
}): ChartConfiguration {
  return {
    type: type,
    data: {
      labels: labels,
      datasets: [
        {
          label: label,
          data: data,
          borderWidth: 1,
          ...(type === "bar" && { backgroundColor: colors }),
          ...(type === "line" && colors.length > 0 && { borderColor: colors[0] }),
        },
      ],
    },
    options: {
      animation: { duration: 0 }, // Disable animations for static PDF rendering
    },
  };
}

async function main() {
  // Step 1: Search market trends
  const { text: marketTrends, sources } = await generateText({
    model: google("gemini-4-hydrogen"),
    tools: {
      google_search: google.tools.googleSearch({}),
    },
    prompt: `Search the web for market trends for plant-based milk in North America for 2024-2025.
          I need to know the market size, key players and their market share, and primary consumer drivers.
          `,
  });

  console.log("Market trends found.");

  // Step 2: Extract chart data
  const { object: chartData } = await generateObject({
    model: google("gemini-4-hydrogen"),
    schema: z.object({
      chartConfigurations: z
        .array(
          z.object({
            type: z.enum(["bar", "line"]).describe('The type of chart to generate. Either "bar" or "line"',),
            labels: z.array(z.string()).describe("A list of chart labels"),
            data: z.array(z.number()).describe("A list of the chart data"),
            label: z.string().describe("A label for the chart"),
            colors: z.array(z.string()).describe('A list of colors to use for the chart, e.g. "rgba(255, 99, 132, 0.8)"',),
          }),
        )
        .describe("A list of chart configurations"),
    }),
    prompt: `Given the following market trends text, come up with a list of 1-3 meaningful bar or line charts
    and generate chart data.

Market Trends:
${marketTrends}
`,
  });

  const chartConfigs = chartData.chartConfigurations.map(createChartConfig);

  console.log("Chart configurations generated.");
}

main().catch(console.error);
```

## Generate the final report  {% id="generate-report" %}

In the final step, instruct Gemini to act as an expert report writer.
Provide it with the market research, the chart configurations, and a clear
set of instructions for building an HTML report. Then, use
[Puppeteer](https://pptr.dev/) to render this HTML and save it as a PDF.

Add the final `puppeteer` import and "Step 3" to your `main.ts` file.

```ts
// ... (imports from previous step)
import puppeteer from "puppeteer";

// ... (createChartConfig helper function from previous step)

async function main() {
  // ... (Step 1 and 2 from previous step)

  // Step 3: Generate the final HTML report and save it as a PDF
  const { text: htmlReport } = await generateText({
    model: google("gemini-3.8-flash"),
    prompt: `You are an expert financial analyst and report writer.
    Your task is to generate a comprehensive market analysis report in HTML format.

    **Instructions:**

    1. Write a full HTML document.
    2. Use the provided "Market Trends" text to write the main body of the report. Structure it with clear headings and paragraphs.
    3. Incorporate the provided "Chart Configurations" to visualize the data. For each chart, you MUST create a unique <canvas> element and a corresponding <script> block to render it using Chart.js.
    4. Reference the "Sources" at the end of the report.
    5. Do not include any placeholder data; use only the information provided.
    6. Return only the raw HTML code.

    **Chart Rendering Snippet:**
    Include this script in the head of the HTML: <script src="path/to/chart.js"></script>
    For each chart, use a structure like below, ensuring the canvas 'id' is unique for each chart, and apply the correspinding config:

    ---

      <canvas id="chart1"></canvas>

    <script>
      new Chart(document.getElementById('chart1'), config);
    </script>
    ---
    (For the second chart, use 'chart2' and the corresponding config, and so on.)

    **Data:**

    - Market Trends: ${marketTrends}
    - Chart Configurations: ${JSON.stringify(chartConfigs)}
    - Sources: ${JSON.stringify(sources)}
    `,
  });

  // LLMs may wrap the HTML in a markdown code block, so strip it.
  const finalHtml = htmlReport.replace(/^```html\n/, "").replace(/\n```$/, "");

  const browser = await puppeteer.launch();
  const page = await browser.newPage();
  await page.setContent(finalHtml);
  await page.pdf({ path: "report.pdf", format: "A4" });
  await browser.close();

  console.log("\nReport generated successfully: report.pdf");
}

main().catch(console.error);
```

## Run your application  {% id="run-application" %}

You are now ready to run the application. Execute the following command in
your terminal:

{% tabs %}
  {% tab label="npm" %}
  ```posix-terminal
    npx tsc && node main.js
  ```

  {% /tab %}

  {% tab label="pnpm" %}
  ```posix-terminal
    pnpm tsx main.ts
  ```

  {% /tab %}

  {% tab label="yarn" %}
  ```posix-terminal
    yarn tsc && node main.js
  ```

  {% /tab %}

{% /tabs %}

You will see logging in your terminal as the script executes each step.
Once complete, a `report.pdf` file containing your market analysis will be
created in your project directory.

Below, you'll see the first two pages of an example PDF report:

![](https://www.gstatic.com/cloud-cms/de0e149c306983299c3574163c2f9ed3.jpg)

## Further resources  {% id="further-resources" %}

For more information about building with Gemini and the AI SDK,
explore these resources:

- [AI SDK docs](https://ai-sdk.dev/docs)
- [AI SDK Google Generative AI docs](https://ai-sdk.dev/providers/ai-sdk-providers/google)
- [AI SDK cookbook: Get Started with Gemini](https://ai-sdk.dev/cookbook/guides/gemini)

