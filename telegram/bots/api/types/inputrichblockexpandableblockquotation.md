# InputRichBlockExpandableBlockQuotation

> Part of the [Telegram Bot API](/bots/api.md). Canonical location: [InputRichBlockExpandableBlockQuotation](/bots/api#inputrichblockexpandableblockquotation).

A block quotation, corresponding to the HTML tag `<blockquote>` with custom attribute `"expandable"`.

|Field|Type|Description|
|-----------|
|type|String|Type of the block, always "expandable_blockquote"|
|text|[RichText](/bots/api/types/richtext.md)|Content of the block|
|credit|[RichText](/bots/api/types/richtext.md)|*Optional*. Credit of the block|
