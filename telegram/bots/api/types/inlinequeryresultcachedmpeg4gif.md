# InlineQueryResultCachedMpeg4Gif

> Part of the [Telegram Bot API](/bots/api.md). Canonical location: [InlineQueryResultCachedMpeg4Gif](/bots/api#inlinequeryresultcachedmpeg4gif).

Represents a link to a video animation (H.264/MPEG-4 AVC video without sound) stored on the Telegram servers. By default, this animated MPEG-4 file will be sent by the user with an optional caption. Alternatively, you can use *input_message_content* to send a message with the specified content instead of the animation.

|Field|Type|Description|
|-----------|
|type|String|Type of the result, must be *mpeg4_gif*|
|id|String|Unique identifier for this result, 1-64 bytes|
|mpeg4_file_id|String|A valid file identifier for the MPEG4 file|
|title|String|*Optional*. Title for the result|
|caption|String|*Optional*. Caption of the MPEG-4 file to be sent, 0-1024 characters after entities parsing|
|parse_mode|String|*Optional*. Mode for parsing entities in the caption. See [formatting options](/bots/api/formatting.md) for more details.|
|caption_entities|Array of [MessageEntity](/bots/api/types/messageentity.md)|*Optional*. List of special entities that appear in the caption, which can be specified instead of *parse_mode*|
|show_caption_above_media|Boolean|*Optional*. Pass *True* if the caption must be shown above the message media|
|reply_markup|[InlineKeyboardMarkup](/bots/api/types/inlinekeyboardmarkup.md)|*Optional*. [Inline keyboard](/bots/features.md#inline-keyboards) attached to the message|
|input_message_content|[InputMessageContent](/bots/api/types/inputmessagecontent.md)|*Optional*. Content of the message to be sent instead of the video animation|
