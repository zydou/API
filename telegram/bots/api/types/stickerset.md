# StickerSet

> Part of the [Telegram Bot API](/bots/api.md). Canonical location: [StickerSet](/bots/api#stickerset).

This object represents a sticker set.

|Field|Type|Description|
|-----------|
|name|String|Sticker set name|
|title|String|Sticker set title|
|sticker_type|String|Type of stickers in the set, currently one of "regular", "mask", "custom_emoji"|
|stickers|Array of [Sticker](/bots/api/types/sticker.md)|List of all set stickers|
|thumbnail|[PhotoSize](/bots/api/types/photosize.md)|*Optional*. Sticker set thumbnail in the .WEBP, .TGS, or .WEBM format|
