# setStickerMaskPosition

> Part of the [Telegram Bot API](/bots/api.md). Canonical location: [setStickerMaskPosition](/bots/api#setstickermaskposition).

Use this method to change the [mask position](/bots/api/types/maskposition.md) of a mask sticker. The sticker must belong to a sticker set that was created by the bot. Returns *True* on success.

|Parameter|Type|Required|Description|
|-----------|
|sticker|String|Yes|File identifier of the sticker|
|mask_position|[MaskPosition](/bots/api/types/maskposition.md)|Optional|A JSON-serialized object with the position where the mask should be placed on faces. Omit the parameter to remove the mask position.|
