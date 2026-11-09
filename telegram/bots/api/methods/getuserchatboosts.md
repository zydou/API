# getUserChatBoosts

> Part of the [Telegram Bot API](/bots/api.md). Canonical location: [getUserChatBoosts](/bots/api#getuserchatboosts).

Use this method to get the list of boosts added to a chat by a user. Requires administrator rights in the chat. Returns a [UserChatBoosts](/bots/api/types/userchatboosts.md) object.

|Parameter|Type|Required|Description|
|-----------|
|chat_id|Integer or String|Yes|Unique identifier for the chat or username of the channel in the format `@username`|
|user_id|Integer|Yes|Unique identifier of the target user|
