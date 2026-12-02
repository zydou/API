# ShippingQuery

> Part of the [Telegram Bot API](/bots/api.md). Canonical location: [ShippingQuery](/bots/api#shippingquery).

This object contains information about an incoming shipping query.

|Field|Type|Description|
|-----------|
|id|String|Unique query identifier|
|from|[User](/bots/api/types/user.md)|User who sent the query|
|invoice_payload|String|Bot-specified invoice payload|
|shipping_address|[ShippingAddress](/bots/api/types/shippingaddress.md)|User-specified shipping address|
