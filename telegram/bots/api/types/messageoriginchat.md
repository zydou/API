# MessageOriginChat

> Part of the [Telegram Bot API](/bots/api.md). Canonical location: [MessageOriginChat](/bots/api#messageoriginchat).

The message was originally sent on behalf of a chat to a group chat.

|Field|Type|Description|
|-----------|
|type|String|Type of the message origin, always "chat"|
|date|Integer|Date the message was sent originally in Unix time|
|sender_chat|[Chat](/bots/api/types/chat.md)|Chat that sent the message originally|
|author_signature|String|*Optional*. For messages originally sent by an anonymous chat administrator, original message author signature|
