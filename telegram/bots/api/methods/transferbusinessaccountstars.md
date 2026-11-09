# transferBusinessAccountStars

> Part of the [Telegram Bot API](/bots/api.md). Canonical location: [transferBusinessAccountStars](/bots/api#transferbusinessaccountstars).

Transfers Telegram Stars from the business account balance to the bot's balance. Requires the *can_transfer_stars* business bot right. Returns *True* on success.

|Parameter|Type|Required|Description|
|-----------|
|business_connection_id|String|Yes|Unique identifier of the business connection|
|star_count|Integer|Yes|Number of Telegram Stars to transfer; 1-10000|
