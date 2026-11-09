# MenuButton

> Part of the [Telegram Bot API](/bots/api.md). Canonical location: [MenuButton](/bots/api#menubutton).

This object describes the bot's menu button in a private chat. It should be one of

* [MenuButtonCommands](/bots/api/types/menubuttoncommands.md)
* [MenuButtonWebApp](/bots/api/types/menubuttonwebapp.md)
* [MenuButtonDefault](/bots/api/types/menubuttondefault.md)

If a menu button other than [MenuButtonDefault](/bots/api/types/menubuttondefault.md) is set for a private chat, then it is applied in the chat. Otherwise the default menu button is applied. By default, the menu button opens the list of bot commands.
