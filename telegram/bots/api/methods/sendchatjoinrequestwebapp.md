# sendChatJoinRequestWebApp

> Part of the [Telegram Bot API](/bots/api.md). Canonical location: [sendChatJoinRequestWebApp](/bots/api#sendchatjoinrequestwebapp).

Use this method to process a received chat join request query by showing a Mini App to the user before deciding the outcome. Call [answerChatJoinRequestQuery](/bots/api/methods/answerchatjoinrequestquery.md) to resolve the join request query based on the user interaction with the Mini App. Returns *True* on success.

|Parameter|Type|Required|Description|
|-----------|
|chat_join_request_query_id|String|Yes|Unique identifier of the join request query|
|web_app_url|String|Yes|An HTTPS URL of a Web App to be opened with additional data as specified in [Initializing Web Apps](/bots/webapps.md#initializing-mini-apps)|
