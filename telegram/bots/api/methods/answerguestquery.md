# answerGuestQuery

> Part of the [Telegram Bot API](/bots/api.md). Canonical location: [answerGuestQuery](/bots/api#answerguestquery).

Use this method to reply to a received guest message. On success, a [SentGuestMessage](/bots/api/types/sentguestmessage.md) object is returned.

|Parameter|Type|Required|Description|
|-----------|
|guest_query_id|String|Yes|Unique identifier for the query to be answered|
|result|[InlineQueryResult](/bots/api/types/inlinequeryresult.md)|Yes|A JSON-serialized object describing the message to be sent|
