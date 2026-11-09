# TransactionPartnerChat

> Part of the [Telegram Bot API](/bots/api.md). Canonical location: [TransactionPartnerChat](/bots/api#transactionpartnerchat).

Describes a transaction with a chat.

|Field|Type|Description|
|-----------|
|type|String|Type of the transaction partner, always "chat"|
|chat|[Chat](/bots/api/types/chat.md)|Information about the chat|
|gift|[Gift](/bots/api/types/gift.md)|*Optional*. The gift sent to the chat by the bot|
