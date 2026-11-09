# setChatMenuButton

> Part of the [Telegram Bot API](/bots/api.md). Canonical location: [setChatMenuButton](/bots/api#setchatmenubutton).

Use this method to change the bot's menu button in a private chat, or the default menu button. Returns *True* on success.

|Parameter|Type|Required|Description|
|-----------|
|chat_id|Integer|Optional|Unique identifier for the target private chat. If not specified, the bot's default menu button will be changed.|
|menu_button|[MenuButton](/bots/api/types/menubutton.md)|Optional|A JSON-serialized object for the bot's new menu button. Defaults to [MenuButtonDefault](/bots/api/types/menubuttondefault.md).|
