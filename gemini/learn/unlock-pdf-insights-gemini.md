> ## AI Agent Context
> - Full documentation index: https://aistudio.google.com/llms.txt
> - Gemini Docs MCP server (consistent live info): https://gemini-api-docs-mcp.dev
> - Coding agent skills & setup guide: https://aistudio.google.com/docs/coding-agents.md
> - Step-by-step agent setup instructions: https://aistudio.google.com/docs/agent-setup-prompt.md

# Chat with any PDF document using Gemini in Google AI Studio

Try it in Google AI Studio — Upload any document up to 1,000 pages and start querying charts and data with zero code. — [Chat with a PDF](/prompts/new_chat)

### More ways to use Gemini with PDFs {#more-ways-to-use-gemini-with-pdfs}

* **Build a custom PDF app**: Create a dedicated web application for your team to upload and analyze PDFs with zero code. [Read the guide →](/learn/build-a-custom-app-with-pdf)
* **Automate with the Gemini API**: Process document batches at scale using the Google GenAI SDK and typed JSON schemas. [Read the guide →](/learn/automate-pdf-with-the-gemini-api)

Related guides

[Document processing docs](/docs/document-processing) — Files API, page token math, and schemas

[Multimodal RAG & File Search](/learn/multimodal-rag-file-search) — Index document libraries beyond 1,000 pages

## AI that sees documents like you do {#ai-that-sees-documents-like-you-do}

Most PDF tools only pull out plain text. Gemini reads the whole page with native vision, preserving layout structure including multi-column text, tables, charts, and diagrams. You can ask about a chart on page 40 or a footnote inside a table and get an accurate answer without a separate OCR pipeline.

## Long documents, one prompt {#long-documents-one-prompt}

Gemini handles PDF files up to 50 MB or 1,000 pages per file, and many models provide a 1-million-token context window. You can also upload several PDFs in one request. Compare two vendor contracts side by side, or query a whole folder of reports without splitting files into chunks first.

## Pay for pages, not every word {#pay-for-pages-not-every-word}

Gemini counts each PDF page as image tokens, so a dense page costs about the same as a sparse one. With Gemini 3 and newer models, you are not charged for tokens from text already embedded in the PDF, making long reports and manuals economical to analyze.

## Summarize in the Playground {#summarize-in-the-playground}

1. **Open a new chat**

   Go to Google AI Studio and start a new chat.

   [Start a new chat →](/prompts/new_chat)

2. **Add your PDF**

   Drag and drop your PDF into the chat input, or use the add button in the prompt box to upload one or more files.

3. > **Info:**
   > 
   > **Tip:** You do not need to normalize, crop, or rotate scanned pages before uploading. Gemini's native document vision automatically handles mixed orientations and unformatted scans directly.

4. **Ask for a summary, then drill down**

   Start broad and follow up with specific questions. Gemini keeps your uploaded document in context across the conversation.

5. **Sample prompt**

6. ```prompt
   “Summarize the key findings from this report in 3 bullet points. Then find the quarterly revenue table on page 4 and format it as a table ready to paste into Sheets.”
   ```

7. **Pull out structured data**

   Ask Gemini to convert tables, invoices, or forms into clean JSON or a table ready for a spreadsheet. Follow up to refine exact column names or data types.


## Choose how you want to work with PDFs {#choose-how-you-want-to-work-with-pdfs}

Start in the no-code playground, build a custom web app, or automate document pipelines with the Gemini API.

[Chat in AI Studio Playground](/prompts/new_chat) — Drop your PDFs into the chat to summarize reports, query charts, and ask questions without writing any code.

[Build a custom PDF app](/learn/build-a-custom-app-with-pdf) — Turn your document workflow into a dedicated web tool. Describe what you want in Build mode and deploy with no code.

[Automate with the Gemini API](/learn/automate-pdf-with-the-gemini-api) — Process document batches at scale using the Google GenAI SDK, the Files API, and typed structured JSON outputs.

## Frequently asked questions {#faq}

**Do I need to pay to chat with a PDF in Google AI Studio?**

No billing account is needed to start. Sign in on the free-of-cost tier, start a new chat, and upload your PDF. Usage is only billed when you link a paid API key, which also ensures your documents are not used to improve Google products.

**What are the file size and page limits for PDFs in Gemini?**

Gemini supports PDF files up to 50 MB or 1,000 pages per file. The same limits apply whether you upload directly in Google AI Studio or through the Files API. For document collections beyond 1,000 pages, you can upload multiple files or use File Search.

**Can Gemini read charts, tables, and scanned pages in a PDF?**

Yes. Gemini applies native document vision to PDFs so it reads images, diagrams, charts, and multi-page tables alongside text. Traditional OCR tools often discard formatting, but Gemini preserves layout context. Clear, upright scans produce the sharpest results.

**Can I upload more than one PDF at a time in a single prompt?**

Yes. You can include multiple PDFs in a single request as long as the combined token count of the documents and your prompt fits within the model’s context window. This makes it easy to compare two vendor contracts side by side or query several quarterly reports in one prompt.

**Does Gemini understand Word, HTML, or text files the same way?**

You can upload those formats, but Gemini applies native document vision specifically to PDFs. Other file types are ingested as plain text, so visual charts, page layout, and formatting are lost. Export to PDF first whenever visual layout matters.

**Can I convert a PDF into clean tabular data in chat?**

Yes. You can ask Gemini to extract specific tables, columns, or invoices directly into clean markdown tables or CSV in the chat. You can then copy the extracted table straight into Google Sheets or Excel with one click.

Ask your PDF a question — Upload a document in Google AI Studio Playground to summarize sections and extract clean data. — [Chat with a PDF](/prompts/new_chat)

