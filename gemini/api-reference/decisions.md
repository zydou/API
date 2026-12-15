> ## AI Agent Context
> - Full documentation index: https://aistudio.google.com/llms.txt
> - Gemini Docs MCP server (consistent live info): https://gemini-api-docs-mcp.dev
> - Coding agent skills & setup guide: https://aistudio.google.com/docs/coding-agents.md
> - Step-by-step agent setup instructions: https://aistudio.google.com/docs/agent-setup-prompt.md

# Gemini Decisions API

> **Note:**
> 
> This API is in Beta. Endpoints are under `/v1beta/`.

The Decisions API evaluates a batch of structured decision questions against a shared input in a single request. Each question is one of three types: a binary (true / false) `noul` question, a single-select `choice` question over mutually exclusive options, or a quantitative `score` question over a rubric of discrete levels. The response contains a calibrated answer for each question, keyed by the question IDs from the request, including a confidence score and, for `choice` and `score` questions, the probability of each option or level.

## Methods {#methods}

<table>
<thead>
<tr>
<th>

Method

</th>
<th>

HTTP request

</th>
</tr>
</thead>
<tbody>
<tr>
<th>

[Creating a decision](/api-reference/decisions/create-decision)

</th>
<th>

`POST` `/v1beta/decisions`

Evaluates a batch of structured decision questions against a shared input.

</th>
</tr>
</tbody>
</table>

## Data Models {#data-models}

### CreateDecisionResponse {#Resource:CreateDecisionResponse}

The response from evaluating a batch of decision questions.

**Properties:**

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

**prompt_feedback**: [`PromptFeedback`](/api-reference/decisions#Resource:PromptFeedback)

Output only. Feedback from input content filters. If `prompt_feedback.block_reason` is set, the prompt (`input` and question text) was blocked by the input policy, no decisions were evaluated, and `answers` is empty.

### Question {#Resource:Question}

A single decision question.

**Polymorphic Types:**

**[ChoiceQuestion](/api-reference/decisions#Resource:ChoiceQuestion)**

A single-select categorical decision question over mutually exclusive
options.

**criteria**: required `object`

Mutually exclusive options to choose from (between 2 and 255 options), mapping option ID to optional description or rubric criteria. Option IDs must be non-empty with no control characters or leading/trailing whitespace.

**instructions**: required `DecisionInstructionContent` or `DecisionInstructionContent array` or `string`

Human-readable decision guidelines, rubrics, or criteria evaluated against the shared `input`. At least one content block is required.

**Possible Types:** {.api-ref-label}

**DecisionInstructionContent**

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

**DecisionInstructionContent array**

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

**string**

A direct string value.

**type**: required `object`

Value: `choice`

**[NoulQuestion](/api-reference/decisions#Resource:NoulQuestion)**

A binary (true / false) decision question.

**instructions**: required `DecisionInstructionContent` or `DecisionInstructionContent array` or `string`

Human-readable decision guidelines, rubrics, or criteria evaluated against the shared `input`. At least one content block is required.

**Possible Types:** {.api-ref-label}

**DecisionInstructionContent**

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

**DecisionInstructionContent array**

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

**string**

A direct string value.

**type**: required `object`

Value: `noul`

**criteria**: `Criteria`

Optional. Optional criteria for the `true` and `false` outcomes.

**true_description**: `string`

Optional. Optional criteria or description for the `true` outcome.

**false_description**: `string`

Optional. Optional criteria or description for the `false` outcome.

**[ScoreQuestion](/api-reference/decisions#Resource:ScoreQuestion)**

A quantitative rubric scoring question over discrete numeric levels.

**criteria**: required `string array`

Discrete score levels in the rubric (between 2 and 255 non-empty levels), where 0-based index `i` corresponds to numeric level value `i` and rubric description `criteria[i]`.

**instructions**: required `DecisionInstructionContent` or `DecisionInstructionContent array` or `string`

Human-readable decision guidelines, rubrics, or criteria evaluated against the shared `input`. At least one content block is required.

**Possible Types:** {.api-ref-label}

**DecisionInstructionContent**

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

**DecisionInstructionContent array**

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

**string**

A direct string value.

**type**: required `object`

Value: `score`

### NoulQuestion {#Resource:NoulQuestion}

A binary (true / false) decision question.

**Properties:**

**instructions**: required `DecisionInstructionContent` or `DecisionInstructionContent array` or `string`

Human-readable decision guidelines, rubrics, or criteria evaluated against the shared `input`. At least one content block is required.

**Possible Types:** {.api-ref-label}

**DecisionInstructionContent**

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

**DecisionInstructionContent array**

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

**string**

A direct string value.

**type**: required `object`

Value: `noul`

**criteria**: `Criteria`

Optional. Optional criteria for the `true` and `false` outcomes.

**true_description**: `string`

Optional. Optional criteria or description for the `true` outcome.

**false_description**: `string`

Optional. Optional criteria or description for the `false` outcome.

### ChoiceQuestion {#Resource:ChoiceQuestion}

A single-select categorical decision question over mutually exclusive
options.

**Properties:**

**criteria**: required `object`

Mutually exclusive options to choose from (between 2 and 255 options), mapping option ID to optional description or rubric criteria. Option IDs must be non-empty with no control characters or leading/trailing whitespace.

**instructions**: required `DecisionInstructionContent` or `DecisionInstructionContent array` or `string`

Human-readable decision guidelines, rubrics, or criteria evaluated against the shared `input`. At least one content block is required.

**Possible Types:** {.api-ref-label}

**DecisionInstructionContent**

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

**DecisionInstructionContent array**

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

**string**

A direct string value.

**type**: required `object`

Value: `choice`

### ScoreQuestion {#Resource:ScoreQuestion}

A quantitative rubric scoring question over discrete numeric levels.

**Properties:**

**criteria**: required `string array`

Discrete score levels in the rubric (between 2 and 255 non-empty levels), where 0-based index `i` corresponds to numeric level value `i` and rubric description `criteria[i]`.

**instructions**: required `DecisionInstructionContent` or `DecisionInstructionContent array` or `string`

Human-readable decision guidelines, rubrics, or criteria evaluated against the shared `input`. At least one content block is required.

**Possible Types:** {.api-ref-label}

**DecisionInstructionContent**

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

**DecisionInstructionContent array**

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

**string**

A direct string value.

**type**: required `object`

Value: `score`

### Answer {#Resource:Answer}

Decision answer for a single question.

**Polymorphic Types:**

**[ChoiceAnswer](/api-reference/decisions#Resource:ChoiceAnswer)**

Calibrated result for a [`ChoiceQuestion`](/api-reference/decisions#Resource:ChoiceQuestion).

**choice**: required `string`

Output only. The option ID with the highest probability.

**probabilities**: required `object`

Output only. Closed-world normalized probability in `[0, 1]` for each option ID.

**confidence**: required `number`

Output only. Closed-world confidence score in `[0, 1]`:

- [`NoulAnswer`](/api-reference/decisions#Resource:NoulAnswer): `max(noul, 1 - noul)`
- [`ChoiceAnswer`](/api-reference/decisions#Resource:ChoiceAnswer): `p_max` (the probability of `choice`)
- [`ScoreAnswer`](/api-reference/decisions#Resource:ScoreAnswer): depending on the model, either how tightly predictions cluster around `score`, or `p_max` (the highest probability in `probabilities`).

**type**: required `object`

Value: `choice`

**[NoulAnswer](/api-reference/decisions#Resource:NoulAnswer)**

Calibrated result for a [`NoulQuestion`](/api-reference/decisions#Resource:NoulQuestion).

**noul**: required `number`

Output only. Calibrated probability `P(true)` in `[0, 1]`.

**confidence**: required `number`

Output only. Closed-world confidence score in `[0, 1]`:

- [`NoulAnswer`](/api-reference/decisions#Resource:NoulAnswer): `max(noul, 1 - noul)`
- [`ChoiceAnswer`](/api-reference/decisions#Resource:ChoiceAnswer): `p_max` (the probability of `choice`)
- [`ScoreAnswer`](/api-reference/decisions#Resource:ScoreAnswer): depending on the model, either how tightly predictions cluster around `score`, or `p_max` (the highest probability in `probabilities`).

**type**: required `object`

Value: `noul`

**[ScoreAnswer](/api-reference/decisions#Resource:ScoreAnswer)**

Calibrated result for a [`ScoreQuestion`](/api-reference/decisions#Resource:ScoreQuestion).

**score**: required `number`

Output only. Probability-weighted expected score (`sum_k k * probability_k`).

**probabilities**: required `object`

Output only. Closed-world normalized probability in `[0, 1]` for each 0-based level index.

**legend**: required `object`

Output only. Rubric description for each non-empty 0-based level index.

**confidence**: required `number`

Output only. Closed-world confidence score in `[0, 1]`:

- [`NoulAnswer`](/api-reference/decisions#Resource:NoulAnswer): `max(noul, 1 - noul)`
- [`ChoiceAnswer`](/api-reference/decisions#Resource:ChoiceAnswer): `p_max` (the probability of `choice`)
- [`ScoreAnswer`](/api-reference/decisions#Resource:ScoreAnswer): depending on the model, either how tightly predictions cluster around `score`, or `p_max` (the highest probability in `probabilities`).

**type**: required `object`

Value: `score`

### NoulAnswer {#Resource:NoulAnswer}

Calibrated result for a [`NoulQuestion`](/api-reference/decisions#Resource:NoulQuestion).

**Properties:**

**noul**: required `number`

Output only. Calibrated probability `P(true)` in `[0, 1]`.

**confidence**: required `number`

Output only. Closed-world confidence score in `[0, 1]`:

- [`NoulAnswer`](/api-reference/decisions#Resource:NoulAnswer): `max(noul, 1 - noul)`
- [`ChoiceAnswer`](/api-reference/decisions#Resource:ChoiceAnswer): `p_max` (the probability of `choice`)
- [`ScoreAnswer`](/api-reference/decisions#Resource:ScoreAnswer): depending on the model, either how tightly predictions cluster around `score`, or `p_max` (the highest probability in `probabilities`).

**type**: required `object`

Value: `noul`

### ChoiceAnswer {#Resource:ChoiceAnswer}

Calibrated result for a [`ChoiceQuestion`](/api-reference/decisions#Resource:ChoiceQuestion).

**Properties:**

**choice**: required `string`

Output only. The option ID with the highest probability.

**probabilities**: required `object`

Output only. Closed-world normalized probability in `[0, 1]` for each option ID.

**confidence**: required `number`

Output only. Closed-world confidence score in `[0, 1]`:

- [`NoulAnswer`](/api-reference/decisions#Resource:NoulAnswer): `max(noul, 1 - noul)`
- [`ChoiceAnswer`](/api-reference/decisions#Resource:ChoiceAnswer): `p_max` (the probability of `choice`)
- [`ScoreAnswer`](/api-reference/decisions#Resource:ScoreAnswer): depending on the model, either how tightly predictions cluster around `score`, or `p_max` (the highest probability in `probabilities`).

**type**: required `object`

Value: `choice`

### ScoreAnswer {#Resource:ScoreAnswer}

Calibrated result for a [`ScoreQuestion`](/api-reference/decisions#Resource:ScoreQuestion).

**Properties:**

**score**: required `number`

Output only. Probability-weighted expected score (`sum_k k * probability_k`).

**probabilities**: required `object`

Output only. Closed-world normalized probability in `[0, 1]` for each 0-based level index.

**legend**: required `object`

Output only. Rubric description for each non-empty 0-based level index.

**confidence**: required `number`

Output only. Closed-world confidence score in `[0, 1]`:

- [`NoulAnswer`](/api-reference/decisions#Resource:NoulAnswer): `max(noul, 1 - noul)`
- [`ChoiceAnswer`](/api-reference/decisions#Resource:ChoiceAnswer): `p_max` (the probability of `choice`)
- [`ScoreAnswer`](/api-reference/decisions#Resource:ScoreAnswer): depending on the model, either how tightly predictions cluster around `score`, or `p_max` (the highest probability in `probabilities`).

**type**: required `object`

Value: `score`

### PromptFeedback {#Resource:PromptFeedback}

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

