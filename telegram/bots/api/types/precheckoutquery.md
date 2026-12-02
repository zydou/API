# PreCheckoutQuery

> Part of the [Telegram Bot API](/bots/api.md). Canonical location: [PreCheckoutQuery](/bots/api#precheckoutquery).

This object contains information about an incoming pre-checkout query.

|Field|Type|Description|
|-----------|
|id|String|Unique query identifier|
|from|[User](/bots/api/types/user.md)|User who sent the query|
|currency|String|Three-letter ISO 4217 [currency](/bots/payments.md#supported-currencies) code, or "XTR" for payments in [Telegram Stars](https://t.me/BotNews/90)|
|total_amount|Integer|Total price in the *smallest units* of the currency (integer, **not** float/double). For example, for a price of `US$ 1.45`, `total_amount = 145`. See the *exp* parameter in [currencies.json](/bots/payments/currencies.json); it shows the number of digits past the decimal point for each currency (2 for the majority of currencies).|
|invoice_payload|String|Bot-specified invoice payload|
|shipping_option_id|String|*Optional*. Identifier of the shipping option chosen by the user|
|order_info|[OrderInfo](/bots/api/types/orderinfo.md)|*Optional*. Order information provided by the user|
