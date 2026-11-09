# InputRichBlockDocument

> Part of the [Telegram Bot API](/bots/api.md). Canonical location: [InputRichBlockDocument](/bots/api#inputrichblockdocument).

A block with a general file, corresponding to the custom HTML tag `<tg-document>`.

|Field|Type|Description|
|-----------|
|type|String|Type of the block, always "document"|
|document|[InputMediaDocument](/bots/api/types/inputmediadocument.md)|The document. Caption is ignored.|
|caption|[RichBlockCaption](/bots/api/types/richblockcaption.md)|*Optional*. Caption of the block|
