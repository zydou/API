# setBusinessAccountBio

> Part of the [Telegram Bot API](/bots/api.md). Canonical location: [setBusinessAccountBio](/bots/api#setbusinessaccountbio).

Changes the bio of a managed business account. Requires the *can_change_bio* business bot right. Returns *True* on success.

|Parameter|Type|Required|Description|
|-----------|
|business_connection_id|String|Yes|Unique identifier of the business connection|
|bio|String|Optional|The new value of the bio for the business account; 0-140 characters|
