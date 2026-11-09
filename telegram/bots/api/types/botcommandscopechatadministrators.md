# BotCommandScopeChatAdministrators

> Part of the [Telegram Bot API](/bots/api.md). Canonical location: [BotCommandScopeChatAdministrators](/bots/api#botcommandscopechatadministrators).

Represents the [scope](/bots/api/types/botcommandscope.md) of bot commands, covering all administrators of a specific group or supergroup chat.

|Field|Type|Description|
|-----------|
|type|String|Scope type, must be *chat_administrators*|
|chat_id|Integer or String|Unique identifier for the target chat or username of the target supergroup in the format `@username`. Channel direct messages chats and channel chats aren't supported.|
