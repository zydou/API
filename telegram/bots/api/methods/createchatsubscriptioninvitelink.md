# createChatSubscriptionInviteLink

> Part of the [Telegram Bot API](/bots/api.md). Canonical location: [createChatSubscriptionInviteLink](/bots/api#createchatsubscriptioninvitelink).

Use this method to create a [subscription invite link](https://telegram.org/blog/superchannels-star-reactions-subscriptions#star-subscriptions) for a channel chat. The bot must have the *can_invite_users* administrator rights. The link can be edited using the method [editChatSubscriptionInviteLink](/bots/api/methods/editchatsubscriptioninvitelink.md) or revoked using the method [revokeChatInviteLink](/bots/api/methods/revokechatinvitelink.md). Returns the new invite link as a [ChatInviteLink](/bots/api/types/chatinvitelink.md) object.

|Parameter|Type|Required|Description|
|-----------|
|chat_id|Integer or String|Yes|Unique identifier for the target channel chat or username of the target channel in the format `@username`|
|name|String|Optional|Invite link name; 0-32 characters|
|subscription_period|Integer|Yes|The number of seconds the subscription will be active for before the next payment. Currently, it must always be 2592000 (30 days).|
|subscription_price|Integer|Yes|The amount of Telegram Stars a user must pay initially and after each subsequent subscription period to be a member of the chat; 1-10000|
