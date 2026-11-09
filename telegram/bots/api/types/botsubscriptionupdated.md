# BotSubscriptionUpdated

> Part of the [Telegram Bot API](/bots/api.md). Canonical location: [BotSubscriptionUpdated](/bots/api#botsubscriptionupdated).

This object contains information about changes to a user payment subscription toward the current bot.

|Field|Type|Description|
|-----------|
|user|[User](/bots/api/types/user.md)|User who subscribed for payments toward the bot|
|invoice_payload|String|Bot-specified invoice payload|
|state|String|The new state of the subscription. Currently, it can be one of "canceled" if the user canceled the subscription, "active" if the user re-enabled a previously canceled subscription, or "failed" if payment for the subscription failed.|
