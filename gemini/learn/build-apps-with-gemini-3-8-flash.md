> ## AI Agent Context
> - Full documentation index: https://aistudio.google.com/llms.txt
> - Gemini Docs MCP server (consistent live info): https://gemini-api-docs-mcp.dev
> - Coding agent skills & setup guide: https://aistudio.google.com/docs/coding-agents.md
> - Step-by-step agent setup instructions: https://aistudio.google.com/docs/agent-setup-prompt.md

# Build apps with Gemini 3.8 Flash

[Open in Build](/apps)

Documentation and Resources

[Gemini 3.8 Flash Docs](/docs/latest-model) — Developer docs for Gemini 3.8 Flash

[Gemini 3.8 Flash Model Card](https://deepmind.google/models/model-cards/gemini-3-8-flash) — Model specs and capabilities

[Sync your apps with GitHub](/learn/sync-your-ai-studio-apps-with-github) — Guide to keep AI Studio and GitHub synced.

Gemini 3.8 Flash just launched, bringing noticeable improvements to both output quality and the overall builder experience in Google AI Studio. From sharper first implementations to more reliable edits and code, building apps with Gemini is easier than ever.

Let’s put the latest model to the test and show off where it shines with 3 different apps you can build, customize, and publish in minutes.

Ready to build with Gemini 3.8 Flash? — [Build with Gemini 3.8 Flash](/apps)

## Quick tips for builders {#quick-tips-for-builders}

* **Use reference images**: The model is great at design adherence. Upload a screenshot or image alongside your prompt to give the app the look and feel you want.
* **Ask for rich interactions:** 3.8 Flash excels at complex math, physics and 3D. Ask for interactive controls, physics simulations, animations, and dynamic charts.
* **Build with the Google Workspace integrations**: Leverage the integrations within AI Studio for Google Sheets, Docs, Drive, etc to benefit from 3.8 Flash’s ability to perform analysis across domains.

## 3 apps to try with 3.8 Flash {#3-apps-to-try-with-3-8-flash}

Copy any prompt or app below into [AI Studio Build](/apps) to try Gemini 3.8 Flash yourself.

### 1. SVG Icon Generator {#1-svg-icon-generator}

Build an app that generates SVG icon sets of your style and choosing. Create complete, cohesive sets of icons as standalone SVGs and download them. Upload an image style reference and see Gemini 3.8 Flash use it to create the new icon set.

[https://www.gstatic.com/cloud-cms/e43b90e9f1cdf68004a0b33d0fe5e11b.mp4](https://www.gstatic.com/cloud-cms/e43b90e9f1cdf68004a0b33d0fe5e11b.mp4)

[Run prompt in AI Studio](/apps?prompt=Build%20an%20SVG%20icon%20studio%20with%20a%20warm%20sketchpad%20aesthetic.%20Let%20me%20type%20any%20theme%20like%20%27smart%20home%27%20or%20%27coffee%20shop%27%20and%20generate%2012%20high%20quality%20matching%20icons%20using%20Gemini%203.8%20Flash.%20Include%20sliders%20to%20adjust%20stroke%20width%20and%20colors,%20plus%20a%20button%20to%20download%20the%20SVGs.%20Minimalist%20design,%20with%20hand%20drawn%20sketch%20animations,%20no%20extra%20buttons.&e=0) Build it yourself from scratch

```prompt
Build an SVG icon studio with a warm sketchpad aesthetic. Let me type any theme like 'smart home' or 'coffee shop' and generate 12 matching high quality icons using Gemini 3.8 Flash. Include sliders to adjust stroke width and colors, plus a button to download the SVGs. Minimalist design, with hand drawn sketch animations, no extra buttons.
```

### 2. Interactive dashboards {#2-interactive-dashboards}

Gemini 3.8 Flash excels at interactive components and design adherence. Making it a great option for creating interactive apps from screenshots. Feed it a screenshot or design image and see your idea become a real working app.

1. **Save a screenshot or design image**

   Right click the image on the right and select "Copy image" or use your own.

   ![Save a screenshot or design image](https://www.gstatic.com/cloud-cms/b85441867885fb2cc197ce25d0b10566.png)
2. **Open Build mode and describe your app**

   Go to [aistudio.google.com/build](/apps) and describe your app.

   [Click here to use example prompt.](/apps?prompt=Turn%20this%20site%20into%20reality%20exactly%20how%20it%20is%20with%20interactive%20components%2C%20widgets%20and%20all%20sidebar%20tabs%20as%20working%20pages.)

   ![Open Build mode and describe your app](https://www.gstatic.com/cloud-cms/8ba39722d841b3c3a15269b8c93ded06.png)
3. **Upload or paste reference image**

   Upload image with the "+" button or paste image directly from clipboard into the prompt box.

   ![Upload or paste reference image](https://www.gstatic.com/cloud-cms/b9f6c40dff9d651863d61a1ccf6c3f42.png)
4. **Gemini builds the app**

   Click "Build" and Gemini Flash 3.8 will start building the app based on the reference image.

   ![Gemini builds the app](https://www.gstatic.com/cloud-cms/275b2e10595502b1fbd8cef9b94b8060.png)
5. **Click around**

   Explore the different pages or hover over the chat to see the interactive elements.

   ![Click around](https://www.gstatic.com/cloud-cms/a42f56328aea1c82408a60d09c7bc5fd.png)
6. **Make it real**

   Ask Gemini to connect workspace integrations like Google Calendar and Google Tasks to feed real data to your app.

   ![Make it real](https://www.gstatic.com/cloud-cms/22d03890aa86c7f6d595d7a7543df29a.png)
7. **Publish, share and use your app anywhere**

   Enjoy using your app, share it with friends or publish it for anyone to use.

   ![Publish, share and use your app anywhere](https://www.gstatic.com/cloud-cms/2a0e6a0e22d07eb1c0d68f20e669ad01.png)

### 3. Agentic Data Analyst {#3-agentic-data-analyst}

You can bring the power of agents into your apps with [Gemini Managed Agents](/docs/custom-agents). Just include "Add a Gemini Managed Agent for X" to your prompt and AI Studio will do the rest. Your app will then have its own agent that can reason and execute code, perfect for a wide range of task like data analysis. Managed agents are now powered by Gemini 3.8 Flash as the default model!

[Remix our agent](/apps/bundled/ai-data-analyst?showAssistant=true) — Upload a file and ask any question to get immediate insights from your data with the help of Gemini Managed Agents.

## Try Gemini 3.8 Flash today {#try-gemini-3-8-flash-today}

Gemini 3.8 Flash is available today for all Google AI Studio users:

1. Try the model in [Google AI Studio Playground](/prompts/new_chat?model=gemini-3.8-flash).
2. Build apps with Gemini 3.8 Flash in [AI Studio Build](/apps)
3. Build agents powered by 3.8 Flash with [Gemini Managed Agents](/prompts/new_chat?model=antigravity-preview-05-2026)
4. Share your feedback!

Let us know what you build or any feedback on the model by tagging [**@GoogleAIStudio on X**](https://x.com/GoogleAIStudio) or sharing on the [**Google AI Developer Forum**](https://discuss.ai.google.dev/)!

