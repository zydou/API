> ## AI Agent Context
> - Full documentation index: https://aistudio.google.com/llms.txt
> - Gemini Docs MCP server (consistent live info): https://gemini-api-docs-mcp.dev
> - Coding agent skills & setup guide: https://aistudio.google.com/docs/coding-agents.md
> - Step-by-step agent setup instructions: https://aistudio.google.com/docs/agent-setup-prompt.md

# How to build an app from a single mockup or sketch

Try the finished app — [Open in AI Studio](https://aistudio.google.com/app/apps/bundled/my_closet_final_step)

### Prerequisites {#prerequisites}

* A Google AI Studio account
* A sketch of an app, tool, or piece of software that you want to create

### How Sketch-to-App Works {#how-sketch-to-app-works}

* **Multimodal Vision**: Gemini recognizes drawn boxes, buttons, and galleries from a photo.
* **Automatic Asset Mapping**: Drop in a folder of images and Gemini wires them into the UI.
* **Live Tool Calling**: Connects weather APIs and virtual try-on image editing automatically.

[How to build an app from a drawing](https://www.youtube.com/watch?v=b1Pvt072wKQ)

1. **Upload your sketch to the Build tab**

   The process begins with a photo of your idea. When you upload a layout sketch to the Build tab, the Gemini model powering Google AI Studio uses multimodal vision to interpret shapes as functional elements. Behind the scenes, the model identifies circles as buttons and boxes as image galleries, instantly generating the React components and layout structure for your app.

   ![Upload your sketch to the Build tab](https://www.gstatic.com/cloud-cms/5e60d69ba81c9cd86cae8d2f35d7ec09.png)
2. **Map images to your drawn placeholders**

   To move from a demo to a personalized tool, you may need to populate the app with your own data. By dragging a folder of images - in this example, that’s the pictures of your clothes - into the sidebar, the model analyzes the content of each file. It automatically generates metadata (like "denim jacket") and maps these files to the code so your interface is instantly populated with your real clothing inventory.

3. **Add intelligent logic and tool use**

   Depending on the use case, apps that are informed by contextual logic can be extra helpful. When you describe a behavior like "suggest an outfit based on the weather," the Antigravity Agent identifies this as a request for external data. On the backend, it generates Function Calling logic: the app requests your location, sends a request to a weather API, and writes a filter function to match the temperature to the outfit options that are most suitable for the real-world environment and weather..

4. > **Info:**
   > 
   > **What is an API?** Think of an API (Application Programming Interface) as a digital waiter. Your app (the customer) tells the API what it needs, like weather data. The API goes to the database (the kitchen) and brings that information back to your app instantly. Your app uses a secret API Key to prove it has permission to access this data safely.

5. **Enable AI image editing**

   The final layer adds advanced features like virtual try-on. By leveraging a specialized image model, your app gains the ability to edit photos/outfits in real-time. Gemini writes the bridge that sends your photo and your clothing selection to the app, which then re-renders the image to show you wearing the new outfit.


> **Info:**
> 
> **How to get the best results from turning a drawing into an app**
> 
> * **Sketch with clarity:** Start by drawing your app’s layout on paper, focusing on major sections like headers, footers, and sidebars
> * **Upload a high-quality photo:** Take a high-quality, straight-on photo of your sketch in a well-lit area to minimize any distortion
> * **Describe and refine in chat:** In the Build mode input box, provide a detailed description of what you want to build, including the app's primary purpose and desired color scheme

## Frequently asked questions {#faq}

**Do I need to know how to code to use Google AI Studio?**

No. Google AI Studio’s build mode allows for vibe coding meaning you simply describe or sketch what you want the app to do using natural language. Google AI Studio acts as your developer, writing the React and Node.js code for you behind the scenes.

**Can I use my own images and data?**

Yes. You can drag and drop your own images, documents, and files directly into the AI Studio workspace. AI Studio will automatically tag, organize, and integrate your assets into the functional app.

**What makes this different from just chatting with an AI chatbot?**

While standard AI chatbots give you text answers, AI Studio's Antigravity Agent actually builds software. When you ask it to check the weather or edit a photo, it writes "Function Calling" logic (the waiter analogy we shared above) and connects to live APIs to create a working, interactive application.

**Can Google AI Studio digitize a drawing?**

Yes. The Gemini model powering Google AI Studio can instantly transform hand-drawn sketches into polished images or functional code. In Google AI Studio, the model uses multimodal vision to recognize your drawn shapes,like buttons or galleries, and automatically generates the React components to build your app.

Ready to build? — Start turning your ideas into applications today. — [Open AI Studio](https://aistudio.google.com/app/apps)

