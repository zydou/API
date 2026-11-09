# RichBlockCollage

> Part of the [Telegram Bot API](/bots/api.md). Canonical location: [RichBlockCollage](/bots/api#richblockcollage).

A collage, corresponding to the custom HTML tag `<tg-collage>`.

|Field|Type|Description|
|-----------|
|type|String|Type of the block, always "collage"|
|blocks|Array of [RichBlock](/bots/api/types/richblock.md)|Elements of the collage|
|caption|[RichBlockCaption](/bots/api/types/richblockcaption.md)|*Optional*. Caption of the block|
