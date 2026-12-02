# ReplyKeyboardRemove

> Part of the [Telegram Bot API](/bots/api.md). Canonical location: [ReplyKeyboardRemove](/bots/api#replykeyboardremove).

Upon receiving a message with this object, Telegram clients will remove the current custom keyboard and display the default letter-keyboard. By default, custom keyboards are displayed until a new keyboard is sent by a bot. An exception is made for one-time keyboards that are hidden immediately after the user presses a button (see [ReplyKeyboardMarkup](/bots/api/types/replykeyboardmarkup.md)). Not supported in channels and for messages sent on behalf of a business account.

|Field|Type|Description|
|-----------|
|remove_keyboard|True|Requests clients to remove the custom keyboard (the user will not be able to summon this keyboard; if you want to hide the keyboard from sight but keep it accessible, use *one_time_keyboard* in [ReplyKeyboardMarkup](/bots/api/types/replykeyboardmarkup.md))|
|selective|Boolean|*Optional*. Use this parameter if you want to remove the keyboard for specific users only. Targets: 1) users that are @mentioned in the *text* of the [Message](/bots/api/types/message.md) object; 2) if the bot's message is a reply to a message in the same chat and forum topic, sender of the original message.\
\
*Example:* A user votes in a poll, and the bot returns a confirmation message in reply to the vote and removes the keyboard for that user, while still showing the keyboard with poll options to users who haven't voted yet.|
