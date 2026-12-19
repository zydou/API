> ## AI Agent Context
> - Full documentation index: https://aistudio.google.com/llms.txt
> - Gemini Docs MCP server (consistent live info): https://gemini-api-docs-mcp.dev
> - Coding agent skills & setup guide: https://aistudio.google.com/docs/coding-agents.md
> - Step-by-step agent setup instructions: https://aistudio.google.com/docs/agent-setup-prompt.md

# Build a custom web app to analyze PDFs in Google AI Studio

Try Build mode in AI Studio — Describe the PDF tool you want in plain English and test it live with no code. — [Open Build mode](/apps)

### More ways to use Gemini with PDFs {#more-ways-to-use-gemini-with-pdfs}

* **Chat in AI Studio Playground**: Drop PDFs into chat to summarize reports, query charts, and ask questions with no code. [Read the guide →](/learn/unlock-pdf-insights-gemini)
* **Automate with the Gemini API**: Process document batches at scale using the Google GenAI SDK and typed JSON schemas. [Read the guide →](/learn/automate-pdf-with-the-gemini-api)

Related guides

[Document processing docs](/docs/document-processing) — Page limits, native vision, and token math

[Structured outputs docs](/docs/structured-output) — Define clean JSON schemas for extracted tables

[AI app builder guide](/learn/ai-app-builder) — Build custom web apps from prompts with no code

## Turn repeatable PDF work into a web app {#turn-repeatable-pdf-work-into-a-web-app}

When your team runs the same review on every invoice, contract, or report, a custom web app saves steps. Add a file upload area, action buttons, and clean summary views built around your exact workflow.

## Describe what you want in plain English {#describe-what-you-want-in-plain-english}

Open Build mode in Google AI Studio and describe your tool. Ask for an invoice checker, a research paper reader, or a side-by-side contract viewer. Build mode creates the interface and connects Gemini vision to read charts, tables, and scans.

## Consistent tables every time {#consistent-tables-every-time}

Tell Build mode the exact columns or fields your app should pull from each PDF. Your app returns the same clean table or spreadsheet download on every upload, with no manual copy-pasting.

## Build a PDF app in Build mode {#build-a-pdf-app-in-build-mode}

1. **Open Build mode**

   Go to Google AI Studio and open Build mode to start from a prompt.

   [Open Build mode →](/apps)

2. **Describe your PDF app**

   State what PDFs users will upload, which fields to pull out, and how results should look.

3. **Sample prompt for Build mode (click Copy to copy to clipboard)**

4. ```prompt
   “Build a web app for reviewing commercial leases. Let users upload a lease PDF, pull the rent schedule, square footage, renewal dates, and security deposit into a clean table, highlight non-standard maintenance clauses, and add a Download CSV button.”
   ```

5. **Test and refine with real PDFs**

   Drop multi-page PDFs into the live preview to check how your app handles tables, charts, and scanned pages. Follow up in chat to adjust columns or add filters.

6. **Publish or share your app**

   Publish your app to a public link so teammates can use it right away, or save the code to GitHub to customize it further.


> **Info:**
> 
> **Attach a sample PDF:** Include one or two real PDFs directly in your Build mode prompt. Seeing an actual invoice or contract layout helps Gemini design exact table columns on the first try.

## Choose how you want to work with PDFs {#choose-how-you-want-to-work-with-pdfs}

Start in the no-code playground, build a custom web app, or automate document pipelines with the Gemini API.

[Chat in AI Studio Playground](/learn/unlock-pdf-insights-gemini) — Drop your PDFs into the chat to summarize reports, query charts, and ask questions without writing any code.

[Build a custom PDF app](/apps) — Turn your document workflow into a dedicated web tool. Describe what you want in Build mode and deploy with no code.

[Automate with the Gemini API](/learn/automate-pdf-with-the-gemini-api) — Process document batches at scale using the Google GenAI SDK, the Files API, and typed structured JSON outputs.

## Frequently asked questions {#faq}

**Do I need coding experience to build a PDF app?**

No. Describe the upload box, summary view, and output columns you want in plain English, and Google AI Studio builds the working web app for you. To change anything, follow up in chat with a prompt like “Add a button to download the table as CSV.”

**What are the PDF file size and page limits in built apps?**

Gemini supports PDF files up to 50 MB or 1,000 pages per file. You can also let users upload multiple PDFs at once, such as comparing two vendor contracts side by side, as long as the documents fit within the model's context window.

**Can I share my PDF app or export the code?**

Yes. Publish your app to a public link so teammates can use it right away, or save the code to GitHub whenever you want to host it yourself, add custom branding, or connect an external database.

**Do I need to pay to build a PDF app in Google AI Studio?**

No billing account is needed to start. You can build and test PDF apps in Google AI Studio on the free-of-cost tier, and link a paid API key later when you publish an app for wider use.

**Can my PDF app export extracted tables to spreadsheets?**

Yes. Ask Build mode to display pulled fields in a clean table with a one-click CSV download button. Try prompting “Pull every invoice line item into a table and add a Download CSV button for Google Sheets.”

**How does my app handle tilted or scanned PDF pages?**

Apps built with Gemini use native document vision rather than plain-text OCR, reading charts, multi-column pages, and rotated scans directly. Teammates can drop raw scans straight into your app without cropping or rotating pages beforehand.

Turn your PDF workflow into a web app — Open Build mode in Google AI Studio and describe the document tool you want to create. — [Open Build mode](/apps)

