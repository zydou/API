# replaceStickerInSet

> Part of the [Telegram Bot API](/bots/api.md). Canonical location: [replaceStickerInSet](/bots/api#replacestickerinset).

Use this method to replace an existing sticker in a sticker set with a new one. The method is equivalent to calling [deleteStickerFromSet](/bots/api/methods/deletestickerfromset.md), then [addStickerToSet](/bots/api/methods/addstickertoset.md), then [setStickerPositionInSet](/bots/api/methods/setstickerpositioninset.md). Returns *True* on success.

|Parameter|Type|Required|Description|
|-----------|
|user_id|Integer|Yes|User identifier of the sticker set owner|
|name|String|Yes|Sticker set name|
|old_sticker|String|Yes|File identifier of the replaced sticker|
|sticker|[InputSticker](/bots/api/types/inputsticker.md)|Yes|A JSON-serialized object with information about the added sticker. If exactly the same sticker had already been added to the set, then the set remains unchanged.|
