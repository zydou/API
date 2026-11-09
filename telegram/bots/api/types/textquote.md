# TextQuote

> Part of the [Telegram Bot API](/bots/api.md). Canonical location: [TextQuote](/bots/api#textquote).

This object contains information about the quoted part of a message that is replied to by the given message.

|Field|Type|Description|
|-----------|
|text|String|Text of the quoted part of a message that is replied to by the given message|
|entities|Array of [MessageEntity](/bots/api/types/messageentity.md)|*Optional*. Special entities that appear in the quote. Currently, only *bold*, *italic*, *underline*, *strikethrough*, *spoiler*, *custom_emoji*, and *date_time* entities are kept in quotes.|
|position|Integer|Approximate quote position in the original message in UTF-16 code units as specified by the sender|
|is_manual|True|*Optional*. *True*, if the quote was chosen manually by the message sender. Otherwise, the quote was added automatically by the server.|
