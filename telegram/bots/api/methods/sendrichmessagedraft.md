# sendRichMessageDraft

> Part of the [Telegram Bot API](/bots/api.md). Canonical location: [sendRichMessageDraft](/bots/api#sendrichmessagedraft).

Use this method to stream a partial rich message to a user while the message is being generated. Note that the streamed draft is ephemeral and acts as a temporary 30-second preview - once the output is finalized, you **must** call [sendRichMessage](/bots/api/methods/sendrichmessage.md) with the complete message to persist it in the user's chat. Returns *True* on success.

|Parameter|Type|Required|Description|
|-----------|
|chat_id|Integer|Yes|Unique identifier for the target private chat|
|message_thread_id|Integer|Optional|Unique identifier for the target message thread|
|draft_id|Integer|Yes|Unique identifier of the message draft; must be non-zero. Changes to drafts with the same identifier are animated. Otherwise, the draft is replaced without animation.|
|rich_message|[InputRichMessage](/bots/api/types/inputrichmessage.md)|Yes|The partial message to be streamed. Direct upload of new files and explicit upload of files by a URL aren't supported.|
|can_stop|Boolean|Optional|Pass *True* to show the user a button to stop further drafts. The bot will receive an [Update](/bots/api/types/update.md) "stopped_message_generation" if the user presses the button.|
|keep_on_stop|Boolean|Optional|Pass *True* to keep the draft in the chat when the button is pressed. The draft will still disappear after a short time or if the bot sends a message. To fully preserve the partial draft, the bot should send it as a new message.|
