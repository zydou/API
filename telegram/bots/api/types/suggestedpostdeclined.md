# SuggestedPostDeclined

> Part of the [Telegram Bot API](/bots/api.md). Canonical location: [SuggestedPostDeclined](/bots/api#suggestedpostdeclined).

Describes a service message about the rejection of a suggested post.

|Field|Type|Description|
|-----------|
|suggested_post_message|[Message](/bots/api/types/message.md)|*Optional*. Message containing the suggested post. Note that the [Message](/bots/api/types/message.md) object in this field will not contain the *reply_to_message* field even if it itself is a reply.|
|comment|String|*Optional*. Comment with which the post was declined|
