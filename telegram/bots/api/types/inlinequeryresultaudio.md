# InlineQueryResultAudio

> Part of the [Telegram Bot API](/bots/api.md). Canonical location: [InlineQueryResultAudio](/bots/api#inlinequeryresultaudio).

Represents a link to an MP3 audio file. By default, this audio file will be sent by the user. Alternatively, you can use *input_message_content* to send a message with the specified content instead of the audio.

|Field|Type|Description|
|-----------|
|type|String|Type of the result, must be *audio*|
|id|String|Unique identifier for this result, 1-64 bytes|
|audio_url|String|A valid URL for the audio file|
|title|String|Title|
|caption|String|*Optional*. Caption, 0-1024 characters after entities parsing|
|parse_mode|String|*Optional*. Mode for parsing entities in the audio caption. See [formatting options](/bots/api/formatting.md) for more details.|
|caption_entities|Array of [MessageEntity](/bots/api/types/messageentity.md)|*Optional*. List of special entities that appear in the caption, which can be specified instead of *parse_mode*|
|performer|String|*Optional*. Performer|
|audio_duration|Integer|*Optional*. Audio duration in seconds|
|reply_markup|[InlineKeyboardMarkup](/bots/api/types/inlinekeyboardmarkup.md)|*Optional*. [Inline keyboard](/bots/features.md#inline-keyboards) attached to the message|
|input_message_content|[InputMessageContent](/bots/api/types/inputmessagecontent.md)|*Optional*. Content of the message to be sent instead of the audio|
