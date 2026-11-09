# RichBlockDetails

> Part of the [Telegram Bot API](/bots/api.md). Canonical location: [RichBlockDetails](/bots/api#richblockdetails).

An expandable block for details disclosure, corresponding to the HTML tag `<details>`.

|Field|Type|Description|
|-----------|
|type|String|Type of the block, always "details"|
|summary|[RichText](/bots/api/types/richtext.md)|Always shown summary of the block|
|blocks|Array of [RichBlock](/bots/api/types/richblock.md)|Content of the block|
|is_open|True|*Optional*. *True*, if the content of the block is visible by default|
