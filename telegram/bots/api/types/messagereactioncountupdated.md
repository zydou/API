# MessageReactionCountUpdated

> Part of the [Telegram Bot API](/bots/api.md). Canonical location: [MessageReactionCountUpdated](/bots/api#messagereactioncountupdated).

This object represents reaction changes on a message with anonymous reactions.

|Field|Type|Description|
|-----------|
|chat|[Chat](/bots/api/types/chat.md)|The chat containing the message|
|message_id|Integer|Unique message identifier inside the chat|
|date|Integer|Date of the change in Unix time|
|reactions|Array of [ReactionCount](/bots/api/types/reactioncount.md)|List of reactions that are present on the message|
