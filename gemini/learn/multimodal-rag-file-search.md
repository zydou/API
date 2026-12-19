> ## AI Agent Context
> - Full documentation index: https://aistudio.google.com/llms.txt
> - Gemini Docs MCP server (consistent live info): https://gemini-api-docs-mcp.dev
> - Coding agent skills & setup guide: https://aistudio.google.com/docs/coding-agents.md
> - Step-by-step agent setup instructions: https://aistudio.google.com/docs/agent-setup-prompt.md

# Multimodal RAG with the Gemini API File Search Tool

Google AI Studio — Get a Gemini API key and start building multimodal RAG apps with File Search. — [Get API key](/apikey)

Resources

[File Search Documentation](/docs/file-search) — Complete API reference and guides

[Quickstart Notebook](/docs/file-search) — Interactive Colab walkthrough

[Python SDK](https://pypi.org/project/google-genai/) — pip install -U google-genai

## What is File Search? {#what-is-file-search}

File Search is the Gemini API's built-in RAG tool. When you upload your documents, the API takes care of the heavy lifting: chunking, embedding, indexing, and retrieval. At query time, pass a `file_search` tool alongside your prompt, and the model automatically retrieves relevant chunks from your data to generate a grounded response.

## Compared to rolling your own RAG pipeline, File Search offers {#compared-to-rolling-your-own-rag-pipeline-file-search-offers}

Fully Managed — No vector databases to provision or embedding pipeline to maintain.

Cost-Effective — Storage and query-time embeddings are free. You only pay for the initial indexing embeddings and the standard Gemini input/output tokens.

Built-in Citations — Every response includes grounding metadata that links the answer to specific documents and pages. For multimodal stores, citations also include downloadable image references.

Native Image Search — With the gemini-embedding-2 model, images are embedded directly rather than relying on OCR, enabling true visual retrieval.

## Step 1: Create a File Search Store {#step-1-create-a-file-search-store}

A File Search Store is a persistent container for your document embeddings. Think of it as a managed vector database scoped to a project.

To enable multimodal search over images, specify **gemini-embedding-2** as the embedding model. This parameter is optional; if omitted, the store defaults to gemini-embedding-001, which is cost-optimized for text-only workloads.

To use the new features, make sure to install the latest Python SDK: `pip install -U google-genai`.

**Create a multimodal store**

```python
from google import genai
from google.genai import types

client = genai.Client()

# Create a multimodal store with gemini-embedding-2
# Omit embedding_model to use the default text-only model
file_search_store = client.file_search_stores.create(
    config={
        "display_name": "product-catalog",
        "embedding_model": "models/gemini-embedding-2"
    }
)
print(f"Created store: {file_search_store.name}")
```

## Step 2: Upload Documents and Images {#step-2-upload-documents-and-images}

The simplest path is the `upload_to_file_search_store` method, which uploads and indexes a file in one step. With gemini-embedding-2, this works for both documents and images.

<table>
<thead>
<tr>
<th>

Embedding Model

</th>
<th>

Best For

</th>
</tr>
</thead>
<tbody>
<tr>
<th>

`gemini-embedding-001` (default)

</th>
<th>

Text-heavy workloads, cost-optimized

</th>
</tr>
<tr>
<td>

`gemini-embedding-2`

</td>
<td>

Multimodal retrieval (documents and images)

</td>
</tr>
</tbody>
</table>

> **Info:**
> 
> Audio and video formats are currently not supported.

**Upload documents and images**

```python
import time

# Upload a PDF document
operation = client.file_search_stores.upload_to_file_search_store(
    file_search_store_name=file_search_store.name,
    file="product_catalog.pdf",
    config={"display_name": "Product Catalog"}
)

# Wait for ingestion to complete
while not operation.done:
    time.sleep(5)
    operation = client.operations.get(operation)

# Upload product images directly
for image_file in ["sneaker_red.png", "sneaker_blue.jpeg", "sneaker_white.png"]:
    op = client.file_search_stores.upload_to_file_search_store(
        file_search_store_name=file_search_store.name,
        file=image_file,
        config={"display_name": image_file}
    )
    while not op.done:
        time.sleep(5)
        op = client.operations.get(op)

print("All files indexed!")
```

## Step 3: Query with File Search {#step-3-query-with-file-search}

Query your data by passing the `file_search` tool to `generate_content`. The system performs a file search to find the most similar and relevant chunks from the store, and uses them to generate a grounded response.

```python
response = client.models.generate_content(
    model="gemini-3-flash-preview",
    contents="Which sneakers come in red?",
    config={
        "tools": [{
            "file_search": {
                "file_search_store_names": [file_search_store.name]
            }
        }]
    }
)

print(response.text)
```

## Step 4: Inspect Citations and Retrieve Images {#step-4-inspect-citations-and-retrieve-images}

Every File Search response includes **grounding metadata** - essentially, a bibliography for the model's answer. It captures page numbers for the indexed information, allowing applications to point users directly to the right spot in a document.

With multimodal stores, citations can include a `media_id` for referenced images, which can be downloaded directly.

```python
grounding = response.candidates[0].grounding_metadata

for chunk in grounding.grounding_chunks:
    ctx = chunk.retrieved_context
    if ctx.media_id:
        # This is an image citation - download it
        print(f"Cited image: {ctx.title}")
        blob = client.file_search_stores.download_media(
            media_id=ctx.media_id
        )
        with open(f"cited_{ctx.title}.png", "wb") as f:
            f.write(blob)
    else:
        # Text citation with exact page number
        print(f"Cited text: {ctx.title}")
        if ctx.page_number:
            print(f"   Page: {ctx.page_number}")
```

## Custom Metadata and Filtering {#custom-metadata-and-filtering}

You can attach metadata to documents at upload time and use it to filter at query time. This is essential when a store contains diverse documents and searches need to be scoped.

```python
# Upload with metadata
op = client.file_search_stores.upload_to_file_search_store(
    file_search_store_name=file_search_store.name,
    file="shoes_collection.pdf",
    config={
        "display_name": "Spring 2026 Shoes",
        "custom_metadata": [
            {"key": "category", "string_value": "footwear"},
            {"key": "season", "string_value": "spring-2026"},
            {"key": "price_tier", "numeric_value": 2}
        ]
    }
)

# Query with a metadata filter
response = client.models.generate_content(
    model="gemini-3-flash-preview",
    contents="Do you have blue spring shoes?",
    config={
        "tools": [{
            "file_search": {
                "file_search_store_names": [file_search_store.name],
                "metadata_filter": 'category="footwear" AND season="spring-2026"',
            }
        }]
    }
)
```

## Structured Output {#structured-output}

Starting with Gemini 3 models, File Search can be combined with **structured output**. This is perfect for extracting structured data from grounded responses.

```python
from pydantic import BaseModel, Field

class ProductMatch(BaseModel):
    name: str = Field(description="Product name")
    description: str = Field(description="Brief product description")
    confidence: str = Field(description="How confident the match is")

response = client.models.generate_content(
    model="gemini-3-flash-preview",
    contents="Find products similar to a red running shoe",
    config={
        "tools": [{"file_search": {"file_search_store_names": [file_search_store.name]}}],
        "response_mime_type": "application/json",
        "response_schema": ProductMatch.model_json_schema()
    }
)
```

## Use Cases {#use-cases}

With multimodal retrieval, File Search opens up scenarios that text-only RAG can't handle:

* **Visual product search:** Index catalogs with images and spec sheets, then search by visual similarity or natural language descriptions.
* **Research and technical documentation:** Retrieve specific charts, architecture diagrams, or data visualizations from papers and reports.
* **Insurance and claims processing:** Combine structured forms with damage photos for unified document and visual assessment.
* **Design systems:** Make component libraries searchable by visual appearance, not just naming conventions.
* **Real estate and property listings:** Match properties based on floor plans, interior photos, and visual preferences.

Get Started — Create your store with gemini-embedding-2, upload some images, and start building multimodal RAG applications. — [Get an API Key](/apikey)

