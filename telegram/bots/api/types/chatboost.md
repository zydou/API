# ChatBoost

> Part of the [Telegram Bot API](/bots/api.md). Canonical location: [ChatBoost](/bots/api#chatboost).

This object contains information about a chat boost.

|Field|Type|Description|
|-----------|
|boost_id|String|Unique identifier of the boost|
|add_date|Integer|Point in time (Unix timestamp) when the chat was boosted|
|expiration_date|Integer|Point in time (Unix timestamp) when the boost will automatically expire, unless the booster's Telegram Premium subscription is prolonged|
|source|[ChatBoostSource](/bots/api/types/chatboostsource.md)|Source of the added boost|
