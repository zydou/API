> ## AI Agent Context
> - Full documentation index: https://aistudio.google.com/llms.txt
> - Gemini Docs MCP server (consistent live info): https://gemini-api-docs-mcp.dev
> - Coding agent skills & setup guide: https://aistudio.google.com/docs/coding-agents.md
> - Step-by-step agent setup instructions: https://aistudio.google.com/docs/agent-setup-prompt.md

# Creating a decision

> **Note:**
> 
> This API is in Beta. Endpoints are under `/v1beta/`.

`POST` `https://generativelanguage.googleapis.com/v1beta/decisions`

Evaluates a batch of structured decision questions against a shared input.

Each question is answered independently, and the response contains one calibrated answer per question, keyed by the question IDs from the request.

## Request Body {#request-body .hide-from-toc}

**model**: required `string`

The name of the `Model` used for evaluating the decisions.

**input**: required `DecisionInputContent` or `DecisionInputContent array` or `string`

Shared input prefix evaluated once across all decision questions.

**Possible Types:** {.api-ref-label}

**AudioContent**

An audio content block.

**type**: required `object`

Value: `audio`

**data**: `string`

The audio content.

**uri**: `string`

The URI of the audio.

**channels**: `integer`

The number of audio channels.

**sample_rate**: `integer`

The sample rate of the audio.

**processing**: `AudioMediaProcessing` or `string enum`

How the model processes this audio for understanding.

**Possible Types:** {.api-ref-label}

**AudioMediaProcessing**

**type**: required `object`

Value: `static`

**start_offset**: `string`

Optional. Segment start time, relative to the start of the audio stream. Specified as a decimal number of seconds followed by an 's' suffix, e.g., "10.5s". Must be non-negative.

**end_offset**: `string`

Optional. Segment end time, relative to the start of the audio stream. Specified as a decimal number of seconds followed by an 's' suffix, e.g., "30s". Must be positive and greater than `start_offset` if `start_offset` is set.

**string enum**

Possible values:

- `static`: All audio placed in context.

**mime_type**: `string enum`

The mime type of the audio.

Possible values:

- `audio/wav`: WAV audio format
- `audio/mp3`: MP3 audio format
- `audio/aiff`: AIFF audio format
- `audio/aac`: AAC audio format
- `audio/ogg`: OGG audio format
- `audio/flac`: FLAC audio format
- `audio/mpeg`: MPEG audio format
- `audio/m4a`: M4A audio format
- `audio/l16`: L16 audio format
- `audio/opus`: OPUS audio format
- `audio/alaw`: ALAW audio format
- `audio/mulaw`: MULAW audio format
- `audio/webm`: WEBM audio format

**DocumentContent**

A document content block.

**type**: required `object`

Value: `document`

**data**: `string`

The document content.

**uri**: `string`

The URI of the document.

**resolution**: `MediaResolution`

The resolution of the media. Applicable when PAGE_IMAGE is selected in content_layers.

Possible values:

- `low`: Low resolution.
- `medium`: Medium resolution.
- `high`: High resolution.
- `ultra_high`: Ultra high resolution.

**processing**: `DocumentMediaProcessing` or `string enum`

How the model processes this document for understanding.

**Possible Types:** {.api-ref-label}

**DocumentMediaProcessing**

**type**: required `object`

Value: `static`

**page_options**: `PageProcessingOptions`

Options for paginated documents. Only valid for paginated document MIME types (e.g. PDF, Office documents, and presentations).

**start_page**: `integer`

Optional. 1-indexed start page, inclusive.

**end_page**: `integer`

Optional. 1-indexed end page, inclusive. Must be >= `start_page` if `start_page` is set.

**content_layers**: `string enum array`

Optional. Content layers to extract from a paginated document.

Possible values:

- `page_image`: A rendered image of the page.
- `page_text`: The text of the page.

**spreadsheet_options**: `SpreadsheetProcessingOptions`

Options for spreadsheets. Only valid for spreadsheet MIME types (.xlsx, .xls, .ods).

**visible_cells**: `string`

Optional. The range of cells to extract, in A1 notation (e.g. "A1:D10"). If not set, the full occupied area of the sheet is used.

**sheet_index**: `integer`

Optional. The 1-indexed index of the sheet to extract, in workbook order. If not set, all sheets are extracted.

**content_layers**: `string enum array`

Optional. Content layers to extract from a spreadsheet.

Possible values:

- `visual`: A rendered image of the sheet.
- `data`: Cell values, merges, and formats.
- `formulas`: Formula expressions and their computed results.

**string enum**

Possible values:

- `static`: All extracted pages placed in context.

**mime_type**: `string enum`

The mime type of the document.

Possible values:

- `application/pdf`: PDF document format
- `text/csv`: CSV document format
- `application/vnd.openxmlformats-officedocument.presentationml.presentation`: PPTX presentation format
- `application/vnd.ms-powerpoint`: PPT presentation format
- `application/vnd.oasis.opendocument.presentation`: ODP presentation format
- `application/vnd.openxmlformats-officedocument.wordprocessingml.document`: DOCX document format
- `application/msword`: DOC document format
- `application/vnd.openxmlformats-officedocument.wordprocessingml.template`: DOTX document template format
- `application/vnd.oasis.opendocument.text`: ODT document format
- `application/vnd.openxmlformats-officedocument.spreadsheetml.sheet`: XLSX spreadsheet format
- `application/vnd.ms-excel`: XLS spreadsheet format
- `application/vnd.oasis.opendocument.spreadsheet`: ODS spreadsheet format

**ImageContent**

An image content block.

**type**: required `object`

Value: `image`

**data**: `string`

The image content.

**uri**: `string`

The URI of the image.

**resolution**: `MediaResolution`

The resolution of the media.

Possible values:

- `low`: Low resolution.
- `medium`: Medium resolution.
- `high`: High resolution.
- `ultra_high`: Ultra high resolution.

**annotations**: `ImageAnnotation array`

Metadata and annotations for this image.

**Possible Types:** {.api-ref-label}

**ImageMetadata**

Metadata describing how the model uses an input image.

**type**: required `object`

Value: `image_metadata`

**reference_type**: `string enum`

How the model uses this image.

Possible values:

- `base_image`: The image to edit; the mask is applied to it. At most one per turn. If no image is marked, the model selects the image to edit.
- `mask`: A mask over the base image. White pixels mark the area to edit. Exactly one per masked edit; must match the base image's size.

**ImageUrlCitation**

A URL citation annotation.

**type**: required `object`

Value: `url_citation`

**url**: `string`

The URL.

**title**: `string`

The title of the URL.

**image_url**: `string`

The URL of the image from the source used for grounding.

**mime_type**: `string enum`

The mime type of the image.

Possible values:

- `image/png`: PNG image format
- `image/jpeg`: JPEG image format
- `image/webp`: WebP image format
- `image/heic`: HEIC image format
- `image/heif`: HEIF image format
- `image/gif`: GIF image format
- `image/bmp`: BMP image format
- `image/tiff`: TIFF image format

**TextContent**

A text content block.

**text**: required `string`

The text content.

**type**: required `object`

Value: `text`

**annotations**: `Annotation array`

Citation information for model-generated content.

**Possible Types:** {.api-ref-label}

**FileCitation**

A file citation annotation.

**type**: required `object`

Value: `file_citation`

**document_uri**: `string`

The URI of the file.

**file_name**: `string`

The name of the file.

**source**: `string`

Source attributed for a portion of the text.

**custom_metadata**: `object`

User provided metadata about the retrieved context.

**page_number**: `integer`

Page number of the cited document, if applicable.

**media_id**: `string`

Media ID in-case of image citations, if applicable.

**start_index**: `integer`

Start of segment of the response that is attributed to this source. Index indicates the start of the segment, measured in bytes.

**end_index**: `integer`

End of the attributed segment, exclusive.

**PlaceCitation**

A place citation annotation.

**type**: required `object`

Value: `place_citation`

**place_id**: `string`

The ID of the place, in `places/{place_id}` format.

**name**: `string`

Title of the place.

**url**: `string`

URI reference of the place.

**review_snippets**: `ReviewSnippet array`

Snippets of reviews that are used to generate answers about the features of a given place in Google Maps.

**title**: `string`

Title of the review.

**url**: `string`

A link that corresponds to the user review on Google Maps.

**review_id**: `string`

The ID of the review snippet.

**start_index**: `integer`

Start of segment of the response that is attributed to this source. Index indicates the start of the segment, measured in bytes.

**end_index**: `integer`

End of the attributed segment, exclusive.

**SpeechAnnotation**

Speech annotation for text content.

**type**: required `object`

Value: `speech_metadata`

**speaker**: `string`

The speaker to associate with this turn.

**style**: `string`

Style instruction for the speech synthesis.

**start_index**: `integer`

Start of segment of the response that is attributed to this source. Index indicates the start of the segment, measured in bytes.

**end_index**: `integer`

End of the attributed segment, exclusive.

**UrlCitation**

A URL citation annotation.

**type**: required `object`

Value: `url_citation`

**url**: `string`

The URL.

**title**: `string`

The title of the URL.

**image_url**: `string`

The URL of the image from the source used for grounding.

**start_index**: `integer`

Start of segment of the response that is attributed to this source. Index indicates the start of the segment, measured in bytes.

**end_index**: `integer`

End of the attributed segment, exclusive.

**WordInfo**

Word-level ASR annotation for transcription output. Carries the word text, optional timing, and optional speaker attribution.

**type**: required `object`

Value: `word_info`

**text**: `string`

The transcribed word.

**start_offset**: `string`

Start offset in time of the word relative to the start of the audio. Present when timestamp_granularities contains "word".

**end_offset**: `string`

End offset in time of the word relative to the start of the audio. Present when timestamp_granularities contains "word".

**speaker**: `string`

Optional. Speaker label for this word (e.g. "spk_1", "spk_2"). Present when diarization_mode is set in TranscriptionConfig.

**language_code**: `string`

Optional. Represents the [IETF BCP-47](https://en.wikipedia.org/wiki/IETF_language_tag) language code of the detected language for this word or segment (e.g. "en", "es"). Populated automatically in `verbatim` transcription mode.

**start_index**: `integer`

Start of segment of the response that is attributed to this source. Index indicates the start of the segment, measured in bytes.

**end_index**: `integer`

End of the attributed segment, exclusive.

**VideoContent**

A video content block.

**type**: required `object`

Value: `video`

**data**: `string`

The video content.

**uri**: `string`

The URI of the video.

**resolution**: `MediaResolution`

The resolution of the media.

Possible values:

- `low`: Low resolution.
- `medium`: Medium resolution.
- `high`: High resolution.
- `ultra_high`: Ultra high resolution.

**processing**: `MediaProcessing` or `string enum`

How the model processes this video for understanding.

**Possible Types:** {.api-ref-label}

**MediaProcessing**

**type**: required `object`

Value: `static`

**start_offset**: `string`

Optional. Segment start time. Specified as a decimal number of seconds followed by an 's' suffix, e.g., "10.5s". Must be non-negative.

**end_offset**: `string`

Optional. Segment end time. Specified as a decimal number of seconds followed by an 's' suffix, e.g., "30s". Must be non-negative and greater than `start_offset` if `start_offset` is set.

**fps**: `number`

Optional. Video frame-rate sampling density.

**content_layers**: `string enum array`

Optional. Content layers to extract from the video.

Possible values:

- `frames`: Frames of the video.
- `audio`: Audio of the video.
- `transcript`: Transcript of the audio track.

**string enum**

Possible values:

- `static`: Fixed-rate frame extraction. All frames placed in context.
- `agentic`: Model-driven dynamic navigation.
- `auto`: The server picks STATIC or AGENTIC for each video based on its duration. Short videos are processed statically and long videos agentically.

**name**: `string`

A user-defined name for this content block. Can be referenced by the model in the final response.

**mime_type**: `string enum`

The mime type of the video.

Possible values:

- `video/mp4`: MP4 video format
- `video/mpeg`: MPEG video format
- `video/mpg`: MPG video format
- `video/mov`: MOV video format
- `video/avi`: AVI video format
- `video/x-flv`: FLV video format
- `video/webm`: WebM video format
- `video/wmv`: WMV video format
- `video/3gpp`: 3GPP video format

**DecisionInputContent array**

A list where each item is one of: `AudioContent`, `DocumentContent`, `ImageContent`, `TextContent`, `VideoContent`.

**string**

A direct string value.

**questions**: required `object`

The decision questions to evaluate, keyed by caller-defined unique question identifiers (at least 1 question).

**Example request** {.example-heading}

Yes or no (noul)

REST

```sh
curl -X POST https://generativelanguage.googleapis.com/v1beta/decisions \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemini-decision-2",
    "input": "Customer message: Hi, I was charged twice for my monthly subscription this morning. Can you refund the duplicate charge?",
    "questions": {
      "needs_billing_refund": {
        "type": "noul",
        "instructions": "Determine whether the customer is requesting a billing refund.",
        "criteria": {
          "true_description": "The customer explicitly asks for a refund or reversal of a charge.",
          "false_description": "The customer is asking a general question or reporting a non-billing issue."
        }
      }
    }
  }'
```

Python

```python
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})
response = client.decisions.create(
    model="gemini-decision-2",
    input=(
        "Customer message: Hi, I was charged twice for my monthly"
        " subscription this morning. Can you refund the duplicate charge?"
    ),
    questions={
        "needs_billing_refund": {
            "type": "noul",
            "instructions": (
                "Determine whether the customer is requesting a billing"
                " refund."
            ),
            "criteria": {
                "true_description": (
                    "The customer explicitly asks for a refund or reversal"
                    " of a charge."
                ),
                "false_description": (
                    "The customer is asking a general question or reporting"
                    " a non-billing issue."
                ),
            },
        },
    },
)
if response.answers:
  answer = response.answers["needs_billing_refund"]
  if answer.type == "noul":
    print(f"P(true)={answer.noul}, confidence={answer.confidence}")
```

JavaScript

```javascript
import {GoogleGenAI} from '@google/genai';

const ai = new GoogleGenAI({apiVersion: 'v1beta'});
const response = await ai.decisions.create({
  model: 'gemini-decision-2',
  input:
    'Customer message: Hi, I was charged twice for my monthly subscription this morning. Can you refund the duplicate charge?',
  questions: {
    needs_billing_refund: {
      type: 'noul',
      instructions:
        'Determine whether the customer is requesting a billing refund.',
      criteria: {
        true_description:
          'The customer explicitly asks for a refund or reversal of a charge.',
        false_description:
          'The customer is asking a general question or reporting a non-billing issue.',
      },
    },
  },
});
const answer = response.answers?.['needs_billing_refund'];
if (answer?.type === 'noul') {
  console.log(`P(true)=${answer.noul}, confidence=${answer.confidence}`);
}
```

Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.decisions.Answer;
import com.google.genai.gaos.models.decisions.CreateDecisionRequest;
import com.google.genai.gaos.models.decisions.Input;
import com.google.genai.gaos.models.decisions.NoulAnswer;
import com.google.genai.gaos.models.decisions.NoulCriteria;
import com.google.genai.gaos.models.decisions.NoulQuestion;
import com.google.genai.gaos.models.decisions.NoulQuestionInstructions;
import com.google.genai.gaos.models.operations.CreateDecisionResponse;
import com.google.genai.types.HttpOptions;
import java.util.Map;

Client client =
    Client.builder()
        .httpOptions(HttpOptions.builder().apiVersion("v1beta").build())
        .build();
CreateDecisionRequest request =
    CreateDecisionRequest.builder()
        .model("gemini-decision-2")
        .input(
            Input.of(
                "Customer message: Hi, I was charged twice for my monthly subscription this"
                    + " morning. Can you refund the duplicate charge?"))
        .questions(
            Map.of(
                "needs_billing_refund",
                NoulQuestion.builder()
                    .instructions(
                        NoulQuestionInstructions.of(
                            "Determine whether the customer is requesting a billing refund."))
                    .criteria(
                        NoulCriteria.builder()
                            .trueDescription(
                                "The customer explicitly asks for a refund or reversal of a"
                                    + " charge.")
                            .falseDescription(
                                "The customer is asking a general question or reporting a"
                                    + " non-billing issue.")
                            .build())
                    .build()))
        .build();
CreateDecisionResponse response = client.decisions.create(request);
Map<String, Answer> answers =
    response.createDecisionResponse().flatMap(r -> r.answers()).orElse(Map.of());
Answer answer = answers.get("needs_billing_refund");
if (answer instanceof NoulAnswer noulAnswer) {
  System.out.println(
      "P(true)="
          + noulAnswer.noul().orElse(0.0)
          + ", confidence="
          + noulAnswer.confidence().orElse(0.0));
}
```

Go

```go
package main

import (
    "context"
    "fmt"
    "log"
    "google.golang.org/genai"
    gaos_decisions "google.golang.org/genai/interactions/models/decisions"
    "google.golang.org/genai/interactions/models/operations"
)

func main() {
    ctx := context.Background()
    client, err := genai.NewClient(ctx, &genai.ClientConfig{
        HTTPOptions: genai.HTTPOptions{APIVersion: "v1beta"},
    })
    if err != nil {
        log.Fatal(err)
    }

    req := operations.CreateDecisionRequest{
        Body: gaos_decisions.CreateDecisionRequest{
            Model: "gemini-decision-2",
            Input: gaos_decisions.NewInput("Customer message: Hi, I was charged twice for my monthly subscription this morning. Can you refund the duplicate charge?"),
            Questions: map[string]gaos_decisions.Question{
                "needs_billing_refund": gaos_decisions.NewQuestion(gaos_decisions.NoulQuestion{
                    Instructions: gaos_decisions.NewNoulQuestionInstructions("Determine whether the customer is requesting a billing refund."),
                    Criteria: &gaos_decisions.NoulCriteria{
                        TrueDescription:  genai.Ptr("The customer explicitly asks for a refund or reversal of a charge."),
                        FalseDescription: genai.Ptr("The customer is asking a general question or reporting a non-billing issue."),
                    },
                }),
            },
        },
    }

    res, err := client.Decisions.Create(ctx, req)
    if err != nil {
        log.Fatal(err)
    }

    if res.CreateDecisionResponse != nil {
        if answer, ok := res.CreateDecisionResponse.Answers["needs_billing_refund"]; ok && answer.NoulAnswer != nil {
            fmt.Printf("P(true)=%v, confidence=%v\n", answer.NoulAnswer.GetNoul(), answer.NoulAnswer.GetConfidence())
        }
    }
}
```

Pick one option (choice)

REST

```sh
curl -X POST https://generativelanguage.googleapis.com/v1beta/decisions \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemini-decision-2",
    "input": "Customer message: Every time I click Export to PDF, the app freezes and crashes with error code 504.",
    "questions": {
      "ticket_route": {
        "type": "choice",
        "instructions": "Route the support ticket to the most appropriate team.",
        "criteria": {
          "billing": "Invoices, charges, refunds, or subscription plan changes.",
          "technical_support": "Bugs, crashes, errors, or product functionality issues.",
          "account_access": "Login, password reset, or two-factor authentication issues."
        }
      }
    }
  }'
```

Python

```python
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})
response = client.decisions.create(
    model="gemini-decision-2",
    input=(
        "Customer message: Every time I click Export to PDF, the app"
        " freezes and crashes with error code 504."
    ),
    questions={
        "ticket_route": {
            "type": "choice",
            "instructions": (
                "Route the support ticket to the most appropriate team."
            ),
            "criteria": {
                "billing": (
                    "Invoices, charges, refunds, or subscription plan"
                    " changes."
                ),
                "technical_support": (
                    "Bugs, crashes, errors, or product functionality"
                    " issues."
                ),
                "account_access": (
                    "Login, password reset, or two-factor authentication"
                    " issues."
                ),
            },
        },
    },
)
if response.answers:
  answer = response.answers["ticket_route"]
  if answer.type == "choice":
    print(
        f"choice={answer.choice}, confidence={answer.confidence},"
        f" probabilities={answer.probabilities}"
    )
```

JavaScript

```javascript
import {GoogleGenAI} from '@google/genai';

const ai = new GoogleGenAI({apiVersion: 'v1beta'});
const response = await ai.decisions.create({
  model: 'gemini-decision-2',
  input:
    'Customer message: Every time I click Export to PDF, the app freezes and crashes with error code 504.',
  questions: {
    ticket_route: {
      type: 'choice',
      instructions:
        'Route the support ticket to the most appropriate team.',
      criteria: {
        billing:
          'Invoices, charges, refunds, or subscription plan changes.',
        technical_support:
          'Bugs, crashes, errors, or product functionality issues.',
        account_access:
          'Login, password reset, or two-factor authentication issues.',
      },
    },
  },
});
const answer = response.answers?.['ticket_route'];
if (answer?.type === 'choice') {
  console.log(
    `choice=${answer.choice}, confidence=${answer.confidence}`,
    answer.probabilities,
  );
}
```

Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.decisions.Answer;
import com.google.genai.gaos.models.decisions.ChoiceAnswer;
import com.google.genai.gaos.models.decisions.ChoiceQuestion;
import com.google.genai.gaos.models.decisions.ChoiceQuestionInstructions;
import com.google.genai.gaos.models.decisions.CreateDecisionRequest;
import com.google.genai.gaos.models.decisions.Input;
import com.google.genai.gaos.models.operations.CreateDecisionResponse;
import com.google.genai.types.HttpOptions;
import java.util.Map;

Client client =
    Client.builder()
        .httpOptions(HttpOptions.builder().apiVersion("v1beta").build())
        .build();
CreateDecisionRequest request =
    CreateDecisionRequest.builder()
        .model("gemini-decision-2")
        .input(
            Input.of(
                "Customer message: Every time I click Export to PDF, the app freezes and"
                    + " crashes with error code 504."))
        .questions(
            Map.of(
                "ticket_route",
                ChoiceQuestion.builder()
                    .instructions(
                        ChoiceQuestionInstructions.of(
                            "Route the support ticket to the most appropriate team."))
                    .criteria(
                        Map.of(
                            "billing",
                            "Invoices, charges, refunds, or subscription plan changes.",
                            "technical_support",
                            "Bugs, crashes, errors, or product functionality issues.",
                            "account_access",
                            "Login, password reset, or two-factor authentication issues."))
                    .build()))
        .build();
CreateDecisionResponse response = client.decisions.create(request);
Map<String, Answer> answers =
    response.createDecisionResponse().flatMap(r -> r.answers()).orElse(Map.of());
Answer answer = answers.get("ticket_route");
if (answer instanceof ChoiceAnswer choiceAnswer) {
  System.out.println(
      "choice="
          + choiceAnswer.choice().orElse("")
          + ", confidence="
          + choiceAnswer.confidence().orElse(0.0)
          + ", probabilities="
          + choiceAnswer.probabilities().orElse(Map.of()));
}
```

Go

```go
package main

import (
    "context"
    "fmt"
    "log"
    "google.golang.org/genai"
    gaos_decisions "google.golang.org/genai/interactions/models/decisions"
    "google.golang.org/genai/interactions/models/operations"
)

func main() {
    ctx := context.Background()
    client, err := genai.NewClient(ctx, &genai.ClientConfig{
        HTTPOptions: genai.HTTPOptions{APIVersion: "v1beta"},
    })
    if err != nil {
        log.Fatal(err)
    }

    req := operations.CreateDecisionRequest{
        Body: gaos_decisions.CreateDecisionRequest{
            Model: "gemini-decision-2",
            Input: gaos_decisions.NewInput("Customer message: Every time I click Export to PDF, the app freezes and crashes with error code 504."),
            Questions: map[string]gaos_decisions.Question{
                "ticket_route": gaos_decisions.NewQuestion(gaos_decisions.ChoiceQuestion{
                    Instructions: gaos_decisions.NewChoiceQuestionInstructions("Route the support ticket to the most appropriate team."),
                    Criteria: map[string]string{
                        "billing":           "Invoices, charges, refunds, or subscription plan changes.",
                        "technical_support": "Bugs, crashes, errors, or product functionality issues.",
                        "account_access":    "Login, password reset, or two-factor authentication issues.",
                    },
                }),
            },
        },
    }

    res, err := client.Decisions.Create(ctx, req)
    if err != nil {
        log.Fatal(err)
    }

    if res.CreateDecisionResponse != nil {
        if answer, ok := res.CreateDecisionResponse.Answers["ticket_route"]; ok && answer.ChoiceAnswer != nil {
            fmt.Printf("choice=%s, confidence=%v, probabilities=%v\n", answer.ChoiceAnswer.GetChoice(), answer.ChoiceAnswer.GetConfidence(), answer.ChoiceAnswer.GetProbabilities())
        }
    }
}
```

Rate on a scale (score)

REST

```sh
curl -X POST https://generativelanguage.googleapis.com/v1beta/decisions \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemini-decision-2",
    "input": "Draft reply: Duplicate charge refunded ($19.99) to your Visa ending in 4242. It will appear on your statement within 3-5 business days.",
    "questions": {
      "clarity": {
        "type": "score",
        "instructions": "Score the clarity and actionability of the customer support reply.",
        "criteria": [
          "Unclear, confusing, or missing key details.",
          "Partially clear, but leaves important questions unanswered.",
          "Clear, concise, and gives concrete details and timeline."
        ]
      }
    }
  }'
```

Python

```python
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})
response = client.decisions.create(
    model="gemini-decision-2",
    input=(
        "Draft reply: Duplicate charge refunded ($19.99) to your Visa"
        " ending in 4242. It will appear on your statement within 3-5"
        " business days."
    ),
    questions={
        "clarity": {
            "type": "score",
            "instructions": (
                "Score the clarity and actionability of the customer"
                " support reply."
            ),
            "criteria": [
                "Unclear, confusing, or missing key details.",
                "Partially clear, but leaves important questions unanswered.",
                "Clear, concise, and gives concrete details and timeline.",
            ],
        },
    },
)
if response.answers:
  answer = response.answers["clarity"]
  if answer.type == "score":
    print(
        f"score={answer.score}, confidence={answer.confidence},"
        f" probabilities={answer.probabilities}"
    )
```

JavaScript

```javascript
import {GoogleGenAI} from '@google/genai';

const ai = new GoogleGenAI({apiVersion: 'v1beta'});
const response = await ai.decisions.create({
  model: 'gemini-decision-2',
  input:
    'Draft reply: Duplicate charge refunded ($19.99) to your Visa ending in 4242. It will appear on your statement within 3-5 business days.',
  questions: {
    clarity: {
      type: 'score',
      instructions:
        'Score the clarity and actionability of the customer support reply.',
      criteria: [
        'Unclear, confusing, or missing key details.',
        'Partially clear, but leaves important questions unanswered.',
        'Clear, concise, and gives concrete details and timeline.',
      ],
    },
  },
});
const answer = response.answers?.['clarity'];
if (answer?.type === 'score') {
  console.log(
    `score=${answer.score}, confidence=${answer.confidence}`,
    answer.probabilities,
  );
}
```

Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.decisions.Answer;
import com.google.genai.gaos.models.decisions.CreateDecisionRequest;
import com.google.genai.gaos.models.decisions.Input;
import com.google.genai.gaos.models.decisions.ScoreAnswer;
import com.google.genai.gaos.models.decisions.ScoreQuestion;
import com.google.genai.gaos.models.decisions.ScoreQuestionInstructions;
import com.google.genai.gaos.models.operations.CreateDecisionResponse;
import com.google.genai.types.HttpOptions;
import java.util.List;
import java.util.Map;

Client client =
    Client.builder()
        .httpOptions(HttpOptions.builder().apiVersion("v1beta").build())
        .build();
CreateDecisionRequest request =
    CreateDecisionRequest.builder()
        .model("gemini-decision-2")
        .input(
            Input.of(
                "Draft reply: Duplicate charge refunded ($19.99) to your Visa ending in 4242."
                    + " It will appear on your statement within 3-5 business days."))
        .questions(
            Map.of(
                "clarity",
                ScoreQuestion.builder()
                    .instructions(
                        ScoreQuestionInstructions.of(
                            "Score the clarity and actionability of the customer support"
                                + " reply."))
                    .criteria(
                        List.of(
                            "Unclear, confusing, or missing key details.",
                            "Partially clear, but leaves important questions unanswered.",
                            "Clear, concise, and gives concrete details and timeline."))
                    .build()))
        .build();
CreateDecisionResponse response = client.decisions.create(request);
Map<String, Answer> answers =
    response.createDecisionResponse().flatMap(r -> r.answers()).orElse(Map.of());
Answer answer = answers.get("clarity");
if (answer instanceof ScoreAnswer scoreAnswer) {
  System.out.println(
      "score="
          + scoreAnswer.score().orElse(0.0)
          + ", confidence="
          + scoreAnswer.confidence().orElse(0.0)
          + ", probabilities="
          + scoreAnswer.probabilities().orElse(Map.of()));
}
```

Go

```go
package main

import (
    "context"
    "fmt"
    "log"
    "google.golang.org/genai"
    gaos_decisions "google.golang.org/genai/interactions/models/decisions"
    "google.golang.org/genai/interactions/models/operations"
)

func main() {
    ctx := context.Background()
    client, err := genai.NewClient(ctx, &genai.ClientConfig{
        HTTPOptions: genai.HTTPOptions{APIVersion: "v1beta"},
    })
    if err != nil {
        log.Fatal(err)
    }

    req := operations.CreateDecisionRequest{
        Body: gaos_decisions.CreateDecisionRequest{
            Model: "gemini-decision-2",
            Input: gaos_decisions.NewInput("Draft reply: Duplicate charge refunded ($19.99) to your Visa ending in 4242. It will appear on your statement within 3-5 business days."),
            Questions: map[string]gaos_decisions.Question{
                "clarity": gaos_decisions.NewQuestion(gaos_decisions.ScoreQuestion{
                    Instructions: gaos_decisions.NewScoreQuestionInstructions("Score the clarity and actionability of the customer support reply."),
                    Criteria: []string{
                        "Unclear, confusing, or missing key details.",
                        "Partially clear, but leaves important questions unanswered.",
                        "Clear, concise, and gives concrete details and timeline.",
                    },
                }),
            },
        },
    }

    res, err := client.Decisions.Create(ctx, req)
    if err != nil {
        log.Fatal(err)
    }

    if res.CreateDecisionResponse != nil {
        if answer, ok := res.CreateDecisionResponse.Answers["clarity"]; ok && answer.ScoreAnswer != nil {
            fmt.Printf("score=%v, confidence=%v, probabilities=%v\n", answer.ScoreAnswer.GetScore(), answer.ScoreAnswer.GetConfidence(), answer.ScoreAnswer.GetProbabilities())
        }
    }
}
```

Multiple questions

REST

```sh
curl -X POST https://generativelanguage.googleapis.com/v1beta/decisions \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemini-decision-2",
    "input": "Customer message: Production API requests have been failing with 503 errors for the past 20 minutes, blocking all checkout traffic!",
    "questions": {
      "is_outage": {
        "type": "noul",
        "instructions": "Determine whether the customer is reporting an active production outage."
      },
      "priority": {
        "type": "choice",
        "instructions": "Select the incident priority level.",
        "criteria": {
          "p1_critical": "Production outage blocking core business traffic.",
          "p2_high": "Major feature degraded with a workaround available.",
          "p3_normal": "Minor bug or general question."
        }
      },
      "urgency": {
        "type": "score",
        "instructions": "Rate the urgency of immediate escalation.",
        "criteria": [
          "Routine inquiry, standard SLA.",
          "Time-sensitive issue needing same-day follow-up.",
          "Immediate escalation required for active production impact."
        ]
      }
    }
  }'
```

Python

```python
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})
response = client.decisions.create(
    model="gemini-decision-2",
    input=(
        "Customer message: Production API requests have been failing with"
        " 503 errors for the past 20 minutes, blocking all checkout"
        " traffic!"
    ),
    questions={
        "is_outage": {
            "type": "noul",
            "instructions": (
                "Determine whether the customer is reporting an active"
                " production outage."
            ),
        },
        "priority": {
            "type": "choice",
            "instructions": "Select the incident priority level.",
            "criteria": {
                "p1_critical": (
                    "Production outage blocking core business traffic."
                ),
                "p2_high": (
                    "Major feature degraded with a workaround available."
                ),
                "p3_normal": "Minor bug or general question.",
            },
        },
        "urgency": {
            "type": "score",
            "instructions": "Rate the urgency of immediate escalation.",
            "criteria": [
                "Routine inquiry, standard SLA.",
                "Time-sensitive issue needing same-day follow-up.",
                "Immediate escalation required for active production impact.",
            ],
        },
    },
)
for question_id, answer in (response.answers or {}).items():
  if answer.type == "noul":
    print(f"{question_id}: P(true)={answer.noul}")
  elif answer.type == "choice":
    print(f"{question_id}: choice={answer.choice}")
  elif answer.type == "score":
    print(f"{question_id}: score={answer.score}")
```

JavaScript

```javascript
import {GoogleGenAI} from '@google/genai';

const ai = new GoogleGenAI({apiVersion: 'v1beta'});
const response = await ai.decisions.create({
  model: 'gemini-decision-2',
  input:
    'Customer message: Production API requests have been failing with 503 errors for the past 20 minutes, blocking all checkout traffic!',
  questions: {
    is_outage: {
      type: 'noul',
      instructions:
        'Determine whether the customer is reporting an active production outage.',
    },
    priority: {
      type: 'choice',
      instructions: 'Select the incident priority level.',
      criteria: {
        p1_critical: 'Production outage blocking core business traffic.',
        p2_high: 'Major feature degraded with a workaround available.',
        p3_normal: 'Minor bug or general question.',
      },
    },
    urgency: {
      type: 'score',
      instructions: 'Rate the urgency of immediate escalation.',
      criteria: [
        'Routine inquiry, standard SLA.',
        'Time-sensitive issue needing same-day follow-up.',
        'Immediate escalation required for active production impact.',
      ],
    },
  },
});
for (const [questionId, answer] of Object.entries(response.answers ?? {})) {
  if (answer.type === 'noul') {
    console.log(`${questionId}: P(true)=${answer.noul}`);
  } else if (answer.type === 'choice') {
    console.log(`${questionId}: choice=${answer.choice}`);
  } else if (answer.type === 'score') {
    console.log(`${questionId}: score=${answer.score}`);
  }
}
```

Java

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.decisions.Answer;
import com.google.genai.gaos.models.decisions.ChoiceAnswer;
import com.google.genai.gaos.models.decisions.ChoiceQuestion;
import com.google.genai.gaos.models.decisions.ChoiceQuestionInstructions;
import com.google.genai.gaos.models.decisions.CreateDecisionRequest;
import com.google.genai.gaos.models.decisions.Input;
import com.google.genai.gaos.models.decisions.NoulAnswer;
import com.google.genai.gaos.models.decisions.NoulQuestion;
import com.google.genai.gaos.models.decisions.NoulQuestionInstructions;
import com.google.genai.gaos.models.decisions.ScoreAnswer;
import com.google.genai.gaos.models.decisions.ScoreQuestion;
import com.google.genai.gaos.models.decisions.ScoreQuestionInstructions;
import com.google.genai.gaos.models.operations.CreateDecisionResponse;
import com.google.genai.types.HttpOptions;
import java.util.List;
import java.util.Map;

Client client =
    Client.builder()
        .httpOptions(HttpOptions.builder().apiVersion("v1beta").build())
        .build();
CreateDecisionRequest request =
    CreateDecisionRequest.builder()
        .model("gemini-decision-2")
        .input(
            Input.of(
                "Customer message: Production API requests have been failing with 503 errors"
                    + " for the past 20 minutes, blocking all checkout traffic!"))
        .questions(
            Map.of(
                "is_outage",
                NoulQuestion.builder()
                    .instructions(
                        NoulQuestionInstructions.of(
                            "Determine whether the customer is reporting an active production"
                                + " outage."))
                    .build(),
                "priority",
                ChoiceQuestion.builder()
                    .instructions(
                        ChoiceQuestionInstructions.of("Select the incident priority level."))
                    .criteria(
                        Map.of(
                            "p1_critical",
                            "Production outage blocking core business traffic.",
                            "p2_high",
                            "Major feature degraded with a workaround available.",
                            "p3_normal",
                            "Minor bug or general question."))
                    .build(),
                "urgency",
                ScoreQuestion.builder()
                    .instructions(
                        ScoreQuestionInstructions.of(
                            "Rate the urgency of immediate escalation."))
                    .criteria(
                        List.of(
                            "Routine inquiry, standard SLA.",
                            "Time-sensitive issue needing same-day follow-up.",
                            "Immediate escalation required for active production impact."))
                    .build()))
        .build();
CreateDecisionResponse response = client.decisions.create(request);
Map<String, Answer> answers =
    response.createDecisionResponse().flatMap(r -> r.answers()).orElse(Map.of());
for (Map.Entry<String, Answer> entry : answers.entrySet()) {
  Answer answer = entry.getValue();
  if (answer instanceof NoulAnswer noulAnswer) {
    System.out.println(entry.getKey() + ": P(true)=" + noulAnswer.noul().orElse(0.0));
  } else if (answer instanceof ChoiceAnswer choiceAnswer) {
    System.out.println(entry.getKey() + ": choice=" + choiceAnswer.choice().orElse(""));
  } else if (answer instanceof ScoreAnswer scoreAnswer) {
    System.out.println(entry.getKey() + ": score=" + scoreAnswer.score().orElse(0.0));
  }
}
```

Go

```go
package main

import (
    "context"
    "fmt"
    "log"
    "google.golang.org/genai"
    gaos_decisions "google.golang.org/genai/interactions/models/decisions"
    "google.golang.org/genai/interactions/models/operations"
)

func main() {
    ctx := context.Background()
    client, err := genai.NewClient(ctx, &genai.ClientConfig{
        HTTPOptions: genai.HTTPOptions{APIVersion: "v1beta"},
    })
    if err != nil {
        log.Fatal(err)
    }

    req := operations.CreateDecisionRequest{
        Body: gaos_decisions.CreateDecisionRequest{
            Model: "gemini-decision-2",
            Input: gaos_decisions.NewInput("Customer message: Production API requests have been failing with 503 errors for the past 20 minutes, blocking all checkout traffic!"),
            Questions: map[string]gaos_decisions.Question{
                "is_outage": gaos_decisions.NewQuestion(gaos_decisions.NoulQuestion{
                    Instructions: gaos_decisions.NewNoulQuestionInstructions("Determine whether the customer is reporting an active production outage."),
                }),
                "priority": gaos_decisions.NewQuestion(gaos_decisions.ChoiceQuestion{
                    Instructions: gaos_decisions.NewChoiceQuestionInstructions("Select the incident priority level."),
                    Criteria: map[string]string{
                        "p1_critical": "Production outage blocking core business traffic.",
                        "p2_high":     "Major feature degraded with a workaround available.",
                        "p3_normal":   "Minor bug or general question.",
                    },
                }),
                "urgency": gaos_decisions.NewQuestion(gaos_decisions.ScoreQuestion{
                    Instructions: gaos_decisions.NewScoreQuestionInstructions("Rate the urgency of immediate escalation."),
                    Criteria: []string{
                        "Routine inquiry, standard SLA.",
                        "Time-sensitive issue needing same-day follow-up.",
                        "Immediate escalation required for active production impact.",
                    },
                }),
            },
        },
    }

    res, err := client.Decisions.Create(ctx, req)
    if err != nil {
        log.Fatal(err)
    }

    if res.CreateDecisionResponse != nil {
        for questionID, answer := range res.CreateDecisionResponse.Answers {
            if answer.NoulAnswer != nil {
                fmt.Printf("%s: P(true)=%v\n", questionID, answer.NoulAnswer.GetNoul())
            } else if answer.ChoiceAnswer != nil {
                fmt.Printf("%s: choice=%s\n", questionID, answer.ChoiceAnswer.GetChoice())
            } else if answer.ScoreAnswer != nil {
                fmt.Printf("%s: score=%v\n", questionID, answer.ScoreAnswer.GetScore())
            }
        }
    }
}
```

## Response {#response .hide-from-toc}

**answers**: `object`

Output only. Decision answers keyed by the question identifiers from `questions`.

**usage**: `Usage`

Output only. Token usage statistics for this decision evaluation request.

**total_input_tokens**: `integer`

Number of tokens in the prompt (context).

**initial_input_tokens**: `integer`

Number of input tokens used in the first turn of this interaction.

**input_tokens_by_modality**: `ModalityTokens array`

A breakdown of input token usage by modality.

**modality**: `ResponseModality`

The modality associated with the token count.

Possible values:

- `text`: Indicates the model should return text.
- `image`: Indicates the model should return images.
- `audio`: Indicates the model should return audio.
- `video`: Indicates the model should return video.
- `document`: Indicates the model should return documents.

**tokens**: `integer`

Number of tokens for the modality.

**total_cached_tokens**: `integer`

Number of tokens in the cached part of the prompt (the cached content).

**cached_tokens_by_modality**: `ModalityTokens array`

A breakdown of cached token usage by modality.

**modality**: `ResponseModality`

The modality associated with the token count.

Possible values:

- `text`: Indicates the model should return text.
- `image`: Indicates the model should return images.
- `audio`: Indicates the model should return audio.
- `video`: Indicates the model should return video.
- `document`: Indicates the model should return documents.

**tokens**: `integer`

Number of tokens for the modality.

**total_output_tokens**: `integer`

Total number of tokens across all the generated responses.

**output_tokens_by_modality**: `ModalityTokens array`

A breakdown of output token usage by modality.

**modality**: `ResponseModality`

The modality associated with the token count.

Possible values:

- `text`: Indicates the model should return text.
- `image`: Indicates the model should return images.
- `audio`: Indicates the model should return audio.
- `video`: Indicates the model should return video.
- `document`: Indicates the model should return documents.

**tokens**: `integer`

Number of tokens for the modality.

**total_tool_use_tokens**: `integer`

Number of tokens present in tool-use prompt(s).

**tool_use_tokens_by_modality**: `ModalityTokens array`

A breakdown of tool-use token usage by modality.

**modality**: `ResponseModality`

The modality associated with the token count.

Possible values:

- `text`: Indicates the model should return text.
- `image`: Indicates the model should return images.
- `audio`: Indicates the model should return audio.
- `video`: Indicates the model should return video.
- `document`: Indicates the model should return documents.

**tokens**: `integer`

Number of tokens for the modality.

**total_thought_tokens**: `integer`

Number of tokens of thoughts for thinking models.

**total_tokens**: `integer`

Total token count for the interaction request (prompt + responses + other internal tokens).

**grounding_tool_count**: `GroundingToolCount array`

Grounding tool count.

**type**: `string enum`

The grounding tool type associated with the count.

Possible values:

- `google_search`: Grounding with Google Web Search and Image Search, & Web Grounding for Enterprise.
- `google_maps`: Grounding with Google Maps.

**count**: `integer`

The number of grounding tool counts.

**prompt_feedback**: [`PromptFeedback`](/api-reference/decisions/create-decision#Resource:PromptFeedback)

Output only. Feedback from input content filters. If `prompt_feedback.block_reason` is set, the prompt (`input` and question text) was blocked by the input policy, no decisions were evaluated, and `answers` is empty.

**Example response** {.example-heading}

Yes or no (noul)

```json
{
  "answers": {
    "needs_billing_refund": {
      "type": "noul",
      "confidence": 0.97,
      "noul": 0.97
    }
  },
  "usage": {
    "input_tokens_by_modality": [
      {
        "modality": "text",
        "tokens": 152
      }
    ],
    "total_input_tokens": 152,
    "total_output_tokens": 0,
    "total_tokens": 152
  }
}
```

Pick one option (choice)

```json
{
  "answers": {
    "ticket_route": {
      "type": "choice",
      "choice": "technical_support",
      "confidence": 0.95,
      "probabilities": {
        "account_access": 0.02,
        "billing": 0.03,
        "technical_support": 0.95
      }
    }
  }
}
```

Rate on a scale (score)

```json
{
  "answers": {
    "clarity": {
      "type": "score",
      "confidence": 0.67,
      "legend": {
        "0": "Unclear, confusing, or missing key details.",
        "1": "Partially clear, but leaves important questions unanswered.",
        "2": "Clear, concise, and gives concrete details and timeline."
      },
      "probabilities": {
        "0": 0.02,
        "1": 0.16,
        "2": 0.82
      },
      "score": 1.8
    }
  }
}
```

Multiple questions

```json
{
  "answers": {
    "is_outage": {
      "type": "noul",
      "confidence": 0.98,
      "noul": 0.98
    },
    "priority": {
      "type": "choice",
      "choice": "p1_critical",
      "confidence": 0.93,
      "probabilities": {
        "p1_critical": 0.93,
        "p2_high": 0.06,
        "p3_normal": 0.01
      }
    },
    "urgency": {
      "type": "score",
      "confidence": 0.82,
      "legend": {
        "0": "Routine inquiry, standard SLA.",
        "1": "Time-sensitive issue needing same-day follow-up.",
        "2": "Immediate escalation required for active production impact."
      },
      "probabilities": {
        "0": 0.01,
        "1": 0.08,
        "2": 0.91
      },
      "score": 1.9
    }
  }
}
```

## Data Models {#data-models .hide-from-toc}

### PromptFeedback {#Resource:PromptFeedback .hide-from-toc}

Feedback from input content filters.

**Properties:**

**block_reason**: `string enum`

Optional. If set, the input was blocked and no answers are returned.

Possible values:

- `safety`: Prompt was blocked due to safety reasons.
- `other`: Prompt was blocked due to unknown reasons.
- `blocklist`: Prompt was blocked due to terms from the terminology blocklist.
- `prohibited_content`: Prompt was blocked due to prohibited content.
- `image_safety`: Prompt was blocked due to unsafe image content.

**block_reason_message**: `string`

Optional. Optional message detailing the reason for blocking.

