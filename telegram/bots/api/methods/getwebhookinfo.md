# getWebhookInfo

> Part of the [Telegram Bot API](/bots/api.md). Canonical location: [getWebhookInfo](/bots/api#getwebhookinfo).

Use this method to get current webhook status. Requires no parameters. On success, returns a [WebhookInfo](/bots/api/types/webhookinfo.md) object. If the bot is using [getUpdates](/bots/api/methods/getupdates.md), will return an object with the *url* field empty.
