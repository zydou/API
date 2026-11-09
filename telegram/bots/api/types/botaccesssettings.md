# BotAccessSettings

> Part of the [Telegram Bot API](/bots/api.md). Canonical location: [BotAccessSettings](/bots/api#botaccesssettings).

This object describes the access settings of a bot.

|Field|Type|Description|
|-----------|
|is_access_restricted|Boolean|*True*, if only selected users can access the bot. The bot's owner can always access it.|
|added_users|Array of [User](/bots/api/types/user.md)|*Optional*. The list of other users who have access to the bot if the access is restricted|
