# BotCommandScopeChatMember

> Part of the [Telegram Bot API](/bots/api.md). Canonical location: [BotCommandScopeChatMember](/bots/api#botcommandscopechatmember).

Represents the [scope](/bots/api/types/botcommandscope.md) of bot commands, covering a specific member of a group or supergroup chat.

|Field|Type|Description|
|-----------|
|type|String|Scope type, must be *chat_member*|
|chat_id|Integer or String|Unique identifier for the target chat or username of the target supergroup in the format `@username`. Channel direct messages chats and channel chats aren't supported.|
|user_id|Integer|Unique identifier of the target user|
