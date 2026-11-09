# deleteChatStickerSet

> Part of the [Telegram Bot API](/bots/api.md). Canonical location: [deleteChatStickerSet](/bots/api#deletechatstickerset).

Use this method to delete a group sticker set from a supergroup. The bot must be an administrator in the chat for this to work and must have the appropriate administrator rights. Use the field *can_set_sticker_set* optionally returned in [getChat](/bots/api/methods/getchat.md) requests to check if the bot can use this method. Returns *True* on success.

|Parameter|Type|Required|Description|
|-----------|
|chat_id|Integer or String|Yes|Unique identifier for the target chat or username of the target supergroup in the format `@username`|
