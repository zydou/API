# ManagedBotUpdated

> Part of the [Telegram Bot API](/bots/api.md). Canonical location: [ManagedBotUpdated](/bots/api#managedbotupdated).

This object contains information about the creation, token update, or owner update of a bot that is managed by the current bot.

|Field|Type|Description|
|-----------|
|user|[User](/bots/api/types/user.md)|User that created the bot|
|bot|[User](/bots/api/types/user.md)|Information about the bot. The token of the bot can be fetched using the method [getManagedBotToken](/bots/api/methods/getmanagedbottoken.md).|
