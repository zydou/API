# TextQuote

> Part of the [Telegram Bot API](/bots/api.md). Canonical location: [TextQuote](/bots/api#textquote).

This object contains information about the quoted part of a message that is replied to by the given message.

|Field|Type|Description|
|-----------|
|text|String|Text of the quoted part of a message that is replied to by the given message; may be empty if the quote was chosen from a rich message|
|entities|Array of [MessageEntity](/bots/api/types/messageentity.md)|*Optional*. Special entities that appear in the quote. Currently, only *bold*, *italic*, *underline*, *strikethrough*, *spoiler*, *custom_emoji*, and *date_time* entities are kept in quotes.|
|rich_texts|Array of [RichText](/bots/api/types/richtext.md)|*Optional*. Rich text of the quote if it was chosen from a [rich message](/bots/api/types/richmessage.md). May contain only plain text, [RichTextBold](/bots/api/types/richtextbold.md), [RichTextItalic](/bots/api/types/richtextitalic.md), [RichTextUnderline](/bots/api/types/richtextunderline.md), [RichTextStrikethrough](/bots/api/types/richtextstrikethrough.md), [RichTextSpoiler](/bots/api/types/richtextspoiler.md), [RichTextSubscript](/bots/api/types/richtextsubscript.md), [RichTextSuperscript](/bots/api/types/richtextsuperscript.md), [RichTextDateTime](/bots/api/types/richtextdatetime.md), [RichTextCustomEmoji](/bots/api/types/richtextcustomemoji.md), [RichTextMathematicalExpression](/bots/api/types/richtextmathematicalexpression.md), and arrays of them.|
|position|Integer|Approximate quote position in the original message in UTF-16 code units as specified by the sender. For quotes from rich messages, it is the position in the text formed by joining plain texts of all quotable texts of the message, separated by line feeds.|
|is_manual|True|*Optional*. *True*, if the quote was chosen manually by the message sender. Otherwise, the quote was added automatically by the server.|
