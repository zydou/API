# RichBlockExpandableBlockQuotation

> Part of the [Telegram Bot API](/bots/api.md). Canonical location: [RichBlockExpandableBlockQuotation](/bots/api#richblockexpandableblockquotation).

A block quotation, corresponding to the HTML tag `<blockquote>` with the custom attribute `"expandable"`.

|Field|Type|Description|
|-----------|
|type|String|Type of the block, always "expandable_blockquote"|
|blocks|Array of [RichBlock](/bots/api/types/richblock.md)|Content of the block|
|credit|[RichText](/bots/api/types/richtext.md)|*Optional*. Credit of the block|
