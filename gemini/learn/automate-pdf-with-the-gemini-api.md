> ## AI Agent Context
> - Full documentation index: https://aistudio.google.com/llms.txt
> - Gemini Docs MCP server (consistent live info): https://gemini-api-docs-mcp.dev
> - Coding agent skills & setup guide: https://aistudio.google.com/docs/coding-agents.md
> - Step-by-step agent setup instructions: https://aistudio.google.com/docs/agent-setup-prompt.md

# Automate PDF processing with the Gemini API

Get your Gemini API key — Test inline PDF extraction and structured outputs on the free-of-cost tier. — [Get API key](https://aistudio.google.com/app/apikey)

### More ways to use Gemini with PDFs {#more-ways-to-use-gemini-with-pdfs}

* **Chat in AI Studio Playground**: Drop PDFs into chat to summarize reports, query charts, and ask questions with no code. [Read the guide →](/learn/unlock-pdf-insights-gemini)
* **Build a custom PDF app**: Create a dedicated web app for your team to upload and review PDFs with no code. [Read the guide →](/learn/build-a-custom-app-with-pdf)

Related guides

[Document processing docs](/docs/document-processing) — Inline bytes, page tokens, and multi-PDF calls

[Files API documentation](/docs/files) — Upload PDFs up to 50 MB with 48-hour storage

[Batch API documentation](/docs/batch-api) — Asynchronous jobs at 50% of standard cost

[Structured outputs docs](/docs/structured-output) — Pydantic and Zod JSON schemas for extraction

## Skip brittle OCR pipelines {#skip-brittle-ocr-pipelines}

Traditional OCR stacks flatten PDFs into plain text and drop layout context. Gemini reads every page with native vision, keeping multi-column text, tables, charts, diagrams, and footnotes intact in a single API call.

## Pass small PDFs inline, upload larger files once {#pass-small-pdfs-inline-upload-larger-files-once}

You do not need the Files API for every request. When a PDF is under 20 MB and used once, pass the bytes inline to save an upload call. Use the Files API for PDFs from 20 MB to 50 MB (up to 1,000 pages) or when querying the same file across multiple turns. Uploaded files stay stored at no cost for 48 hours.

## Predictable page-token accounting {#predictable-page-token-accounting}

Gemini meters each PDF page as image tokens (258 tokens per page) rather than billing per word. With Gemini 3 and newer models, text already embedded in the PDF carries no extra token charge, keeping dense filings and manuals economical to process.

**Extract typed JSON from a PDF with the Google GenAI SDK**

Python (inline)

```python
from pathlib import Path
from google import genai
from google.genai import types
from pydantic import BaseModel, Field

client = genai.Client()

class InvoiceData(BaseModel):
    vendor_name: str
    invoice_number: str
    total_amount: float
    line_items: list[str] = Field(description="Individual billed items")

# Pass single-call PDFs under 20 MB directly inline (no Files API needed)
pdf_bytes = Path("quarterly_invoice.pdf").read_bytes()

response = client.models.generate_content(
    model="gemini-3.8-flash",
    contents=[
        types.Part.from_bytes(data=pdf_bytes, mime_type="application/pdf"),
        "Extract the invoice details and line items.",
    ],
    config={
        "response_mime_type": "application/json",
        "response_json_schema": InvoiceData.model_json_schema(),
    },
)
invoice = InvoiceData.model_validate_json(response.text)
print(invoice)
```

Python (Files API)

```python
from google import genai
from pydantic import BaseModel, Field

client = genai.Client()

class InvoiceData(BaseModel):
    vendor_name: str
    invoice_number: str
    total_amount: float
    line_items: list[str] = Field(description="Individual billed items")

# Use the Files API for PDFs from 20 MB to 50 MB or multi-turn queries
pdf_file = client.files.upload(file="annual_vendor_invoices.pdf")

response = client.models.generate_content(
    model="gemini-3.8-flash",
    contents=[
        pdf_file,
        "Extract the invoice details and line items.",
    ],
    config={
        "response_mime_type": "application/json",
        "response_json_schema": InvoiceData.model_json_schema(),
    },
)
invoice = InvoiceData.model_validate_json(response.text)
print(invoice)
```

TypeScript

```typescript
import { GoogleGenAI, createPartFromUri } from "@google/genai";
import { z } from "zod";

const ai = new GoogleGenAI({});

const invoiceSchema = z.object({
  vendorName: z.string(),
  invoiceNumber: z.string(),
  totalAmount: z.number(),
  lineItems: z.array(z.string()).describe("Individual billed items"),
});

// Upload PDFs > 20 MB or reused across turns via the Files API
// (For single-call PDFs < 20 MB, pass base64 inlineData instead)
const file = await ai.files.upload({
  file: "quarterly_invoice.pdf",
  config: { mimeType: "application/pdf" },
});

const response = await ai.models.generateContent({
  model: "gemini-3.8-flash",
  contents: [
    createPartFromUri(file.uri!, file.mimeType!),
    "Extract the invoice details and line items.",
  ],
  config: {
    responseMimeType: "application/json",
    responseJsonSchema: z.toJSONSchema(invoiceSchema),
  },
});

const invoice = invoiceSchema.parse(JSON.parse(response.text!));
console.log(invoice);
```

## Automate with the Gemini API {#automate-with-the-gemini-api}

1. **Get an API key**

   In Google AI Studio, create an API key and set it as GEMINI_API_KEY in your environment.

   [Get an API key →](https://aistudio.google.com/app/apikey)

2. **Pass bytes inline or upload with the Files API**

   For single-call PDFs under 20 MB, pass raw bytes inline without an extra upload request. For PDFs from 20 MB to 50 MB (up to 1,000 pages) or multi-turn queries, upload once with the Files API and reuse the URI for 48 hours at no cost.

   [Read the Files API docs →](/docs/files)

3. > **Info:**
   > 
   > **Skip OCR preprocessing:** You do not need to deskew, crop, or rotate scanned PDFs before sending them. Gemini's native document vision reads tilted scans, handwritten notes, and dense tables directly.

4. **Define a JSON output schema**

   Pass a Pydantic model in Python or a Zod schema in TypeScript so Gemini returns predictable JSON keys and types.

5. **Run extraction and parse the JSON**

   Send your PDF and prompt to receive schema-validated JSON ready for your database or downstream job.


## Choose how you want to work with PDFs {#choose-how-you-want-to-work-with-pdfs}

Start in the no-code playground, build a custom web app, or automate document pipelines with the Gemini API.

[Chat in AI Studio Playground](/learn/unlock-pdf-insights-gemini) — Drop your PDFs into the chat to summarize reports, query charts, and ask questions without writing any code.

[Build a custom PDF app](/learn/build-a-custom-app-with-pdf) — Turn your document workflow into a dedicated web tool. Describe what you want in Build mode and deploy with no code.

[Automate with the Gemini API](/docs/document-processing) — Process document batches at scale using the Google GenAI SDK, the Files API, and typed structured JSON outputs.

## Frequently asked questions {#faq}

**When should I pass PDF bytes inline versus using the Files API?**

Pass raw PDF bytes inline when your file is under 20 MB and you only need it for a single request, saving an upload round-trip. Use the Files API for larger PDFs from 20 MB to 50 MB (up to 1,000 pages) or when querying the same file across multiple requests for 48 hours at no cost.

**What are the maximum PDF size and page limits in the Gemini API?**

The Gemini API supports PDF files up to 50 MB or 1,000 pages per file across both inline requests and Files API uploads. For document collections beyond 1,000 pages, you can pass multiple PDFs in one request or index your library with File Search.

**Can I enforce a JSON schema on extracted PDF data?**

Yes. Pass a Pydantic model in Python or a Zod schema in TypeScript when configuring structured outputs. Gemini formats its response to match your exact fields and data types, returning clean JSON with no markdown wrappers to strip out.

**Do I need an OCR or deskewing step before sending scanned PDFs?**

No preprocessing step is required. Gemini reads PDFs with native document vision, handling tilted scans, multi-column text, charts, and tables directly without an external OCR or cropping pipeline. Clear, legible scans produce the sharpest extraction results.

**Can I compare multiple PDFs in a single API call?**

Yes. Include multiple inline PDF parts or Files API references in one request as long as the combined tokens fit within the model's context window. Many Gemini models support a 1-million-token window, making it straightforward to compare vendor contracts or quarterly filings.

**Is there a free-of-cost tier for testing PDF extraction?**

Yes. Create an API key in Google AI Studio to prototype PDF extraction on the free-of-cost tier without adding a payment method. Link a Cloud Billing account when you are ready for higher production rate limits or asynchronous Batch API jobs priced at 50% of the standard cost.

Start automating your PDF workflows — Create a Gemini API key in Google AI Studio and extract clean structured JSON from your documents. — [Get an API key](https://aistudio.google.com/app/apikey)

