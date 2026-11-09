# declineChatJoinRequest

> Part of the [Telegram Bot API](/bots/api.md). Canonical location: [declineChatJoinRequest](/bots/api#declinechatjoinrequest).

Use this method to decline a chat join request. The bot must be an administrator in the chat for this to work and must have the *can_invite_users* administrator right. Returns *True* on success.

|Parameter|Type|Required|Description|
|-----------|
|chat_id|Integer or String|Yes|Unique identifier for the target chat or username of the target channel in the format `@username`|
|user_id|Integer|Yes|Unique identifier of the target user|
