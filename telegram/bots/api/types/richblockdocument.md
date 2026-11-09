# RichBlockDocument

> Part of the [Telegram Bot API](/bots/api.md). Canonical location: [RichBlockDocument](/bots/api#richblockdocument).

A block with a general file, corresponding to the custom HTML tag `<tg-document>`.

|Field|Type|Description|
|-----------|
|type|String|Type of the block, always "document"|
|document|[Document](/bots/api/types/document.md)|The document|
|caption|[RichBlockCaption](/bots/api/types/richblockcaption.md)|*Optional*. Caption of the block|
