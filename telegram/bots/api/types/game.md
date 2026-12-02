# Game

> Part of the [Telegram Bot API](/bots/api.md). Canonical location: [Game](/bots/api#game).

This object represents a game. Use BotFather to create and edit games; their short names will act as unique identifiers.

|Field|Type|Description|
|-----------|
|title|String|Title of the game|
|description|String|Description of the game|
|photo|Array of [PhotoSize](/bots/api/types/photosize.md)|Photo that will be displayed in the game message in chats|
|text|String|*Optional*. Brief description of the game or high scores included in the game message. Can be automatically edited to include current high scores for the game when the bot calls [setGameScore](/bots/api/methods/setgamescore.md), or manually edited using [editMessageText](/bots/api/methods/editmessagetext.md). 0-4096 characters.|
|text_entities|Array of [MessageEntity](/bots/api/types/messageentity.md)|*Optional*. Special entities that appear in *text*, such as usernames, URLs, bot commands, etc.|
|animation|[Animation](/bots/api/types/animation.md)|*Optional*. Animation that will be displayed in the game message in chats. Upload via [BotFather](https://t.me/botfather).|
