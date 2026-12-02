# ChosenInlineResult

> Part of the [Telegram Bot API](/bots/api.md). Canonical location: [ChosenInlineResult](/bots/api#choseninlineresult).

Represents a [result](/bots/api/types/inlinequeryresult.md) of an inline query that was chosen by the user and sent to their chat partner.

|Field|Type|Description|
|-----------|
|result_id|String|The unique identifier for the result that was chosen|
|from|[User](/bots/api/types/user.md)|The user that chose the result|
|location|[Location](/bots/api/types/location.md)|*Optional*. Sender location, only for bots that enabled user location requests via [@BotFather](https://t.me/botfather) or using the parameter *needs_inline_query_location* of the method [setMySettings](/bots/api/methods/setmysettings.md)|
|inline_message_id|String|*Optional*. Identifier of the sent inline message. Available only if there is an [inline keyboard](/bots/api/types/inlinekeyboardmarkup.md) attached to the message. Will also be received in [callback queries](/bots/api/types/callbackquery.md) and can be used to [edit](/bots/api.md#updating-messages) the message.|
|query|String|The query that was used to obtain the result|

**Note:** It is necessary to enable [inline feedback](/bots/inline.md#collecting-feedback) via [@BotFather](https://t.me/botfather) or using the parameter *inline_feedback_share_denominator* of the method [setMySettings](/bots/api/methods/setmysettings.md) in order to receive these objects in updates.
