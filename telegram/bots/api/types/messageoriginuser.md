# MessageOriginUser

> Part of the [Telegram Bot API](/bots/api.md). Canonical location: [MessageOriginUser](/bots/api#messageoriginuser).

The message was originally sent by a known user.

|Field|Type|Description|
|-----------|
|type|String|Type of the message origin, always "user"|
|date|Integer|Date the message was sent originally in Unix time|
|sender_user|[User](/bots/api/types/user.md)|User that sent the message originally|
