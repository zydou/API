# copyMessages

> Part of the [Telegram Bot API](/bots/api.md). Canonical location: [copyMessages](/bots/api#copymessages).

Use this method to copy messages of any kind. If some of the specified messages can't be found or copied, they are skipped. Service messages, paid media messages, giveaway messages, giveaway winners messages, invoice messages, and widget messages can't be copied. A quiz [poll](/bots/api/types/poll.md) can be copied only if the value of the field *correct_option_ids* is known to the bot. The method is analogous to the method [forwardMessages](/bots/api/methods/forwardmessages.md), but the copied messages don't have a link to the original message. Album grouping is kept for copied messages. On success, an Array of [MessageId](/bots/api/types/messageid.md) of the sent messages is returned.

|Parameter|Type|Required|Description|
|-----------|
|chat_id|Integer or String|Yes|Unique identifier for the target chat or username of the target bot, supergroup, or channel in the format `@username`|
|message_thread_id|Integer|Optional|Unique identifier for the target message thread (topic) of a forum; for forum supergroups and private chats of bots with forum topic mode enabled only|
|direct_messages_topic_id|Integer|Optional|Identifier of the direct messages topic to which the messages will be sent; required if the messages are sent to a direct messages chat|
|from_chat_id|Integer or String|Yes|Unique identifier for the chat where the original messages were sent (or username of the target bot, supergroup, or channel in the format `@username`)|
|message_ids|Array of Integer|Yes|A JSON-serialized list of 1-100 identifiers of messages in the chat *from_chat_id* to copy. The identifiers must be specified in a strictly increasing order.|
|disable_notification|Boolean|Optional|Sends the messages [silently](https://telegram.org/blog/channels-2-0#silent-messages). Users will receive a notification with no sound.|
|protect_content|Boolean|Optional|Protects the contents of the sent messages from forwarding and saving|
|remove_caption|Boolean|Optional|Pass *True* to copy the messages without their captions|
