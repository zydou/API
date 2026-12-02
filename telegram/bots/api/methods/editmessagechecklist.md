# editMessageChecklist

> Part of the [Telegram Bot API](/bots/api.md). Canonical location: [editMessageChecklist](/bots/api#editmessagechecklist).

Use this method to edit a checklist on behalf of a connected business account. On success, the edited [Message](/bots/api/types/message.md) is returned.

|Parameter|Type|Required|Description|
|-----------|
|business_connection_id|String|Yes|Unique identifier of the business connection on behalf of which the message to be edited was sent|
|chat_id|Integer or String|Yes|Unique identifier for the target chat or username of the target bot in the format `@username`|
|message_id|Integer|Yes|Unique identifier for the target message|
|checklist|[InputChecklist](/bots/api/types/inputchecklist.md)|Yes|A JSON-serialized object for the new checklist|
|reply_markup|[InlineKeyboardMarkup](/bots/api/types/inlinekeyboardmarkup.md)|Optional|A JSON-serialized object for the new [inline keyboard](/bots/features.md#inline-keyboards) for the message|
