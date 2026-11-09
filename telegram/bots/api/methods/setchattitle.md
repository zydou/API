# setChatTitle

> Part of the [Telegram Bot API](/bots/api.md). Canonical location: [setChatTitle](/bots/api#setchattitle).

Use this method to change the title of a chat. Titles can't be changed for private chats. The bot must be an administrator in the chat for this to work and must have the appropriate administrator rights. Returns *True* on success.

|Parameter|Type|Required|Description|
|-----------|
|chat_id|Integer or String|Yes|Unique identifier for the target chat or username of the target channel in the format `@username`|
|title|String|Yes|New chat title, 1-128 characters|
