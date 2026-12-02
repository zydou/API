# setStickerKeywords

> Part of the [Telegram Bot API](/bots/api.md). Canonical location: [setStickerKeywords](/bots/api#setstickerkeywords).

Use this method to change search keywords assigned to a regular or custom emoji sticker. The sticker must belong to a sticker set created by the bot. Returns *True* on success.

|Parameter|Type|Required|Description|
|-----------|
|sticker|String|Yes|File identifier of the sticker|
|keywords|Array of String|Optional|A JSON-serialized list of 0-20 search keywords for the sticker with a total length of up to 64 characters|
