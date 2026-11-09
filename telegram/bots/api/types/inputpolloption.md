# InputPollOption

> Part of the [Telegram Bot API](/bots/api.md). Canonical location: [InputPollOption](/bots/api#inputpolloption).

This object contains information about one answer option in a poll to be sent.

|Field|Type|Description|
|-----------|
|text|String|Option text, 1-100 characters|
|text_parse_mode|String|*Optional*. Mode for parsing entities in the text. See [formatting options](/bots/api/formatting.md) for more details. Currently, only custom emoji entities are allowed.|
|text_entities|Array of [MessageEntity](/bots/api/types/messageentity.md)|*Optional*. A JSON-serialized list of special entities that appear in the poll option text. It can be specified instead of *text_parse_mode*.|
|media|[InputPollOptionMedia](/bots/api/types/inputpolloptionmedia.md)|*Optional*. Media added to the poll option|
