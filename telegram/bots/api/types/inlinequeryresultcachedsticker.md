# InlineQueryResultCachedSticker

> Part of the [Telegram Bot API](/bots/api.md). Canonical location: [InlineQueryResultCachedSticker](/bots/api#inlinequeryresultcachedsticker).

Represents a link to a sticker stored on the Telegram servers. By default, this sticker will be sent by the user. Alternatively, you can use *input_message_content* to send a message with the specified content instead of the sticker.

|Field|Type|Description|
|-----------|
|type|String|Type of the result, must be *sticker*|
|id|String|Unique identifier for this result, 1-64 bytes|
|sticker_file_id|String|A valid file identifier of the sticker|
|reply_markup|[InlineKeyboardMarkup](/bots/api/types/inlinekeyboardmarkup.md)|*Optional*. [Inline keyboard](/bots/features.md#inline-keyboards) attached to the message|
|input_message_content|[InputMessageContent](/bots/api/types/inputmessagecontent.md)|*Optional*. Content of the message to be sent instead of the sticker|
