# InlineKeyboardButton

> Part of the [Telegram Bot API](/bots/api.md). Canonical location: [InlineKeyboardButton](/bots/api#inlinekeyboardbutton).

This object represents one button of an inline keyboard. Exactly one of the fields other than *text*, *icon_custom_emoji_id*, and *style* must be used to specify the type of the button.

|Field|Type|Description|
|-----------|
|text|String|Label text on the button|
|icon_custom_emoji_id|String|*Optional*. Unique identifier of the custom emoji shown before the text of the button. Can only be used by bots that purchased additional usernames on [Fragment](https://fragment.com) or in the messages directly sent by the bot to private, group and supergroup chats if the owner of the bot has a Telegram Premium subscription.|
|style|String|*Optional*. Style of the button. Must be one of "danger" (red), "success" (green) or "primary" (blue). If omitted, then an app-specific style is used.|
|url|String|*Optional*. HTTP or tg:// URL to be opened when the button is pressed. Links `tg://user?id=<user_id>` can be used to mention a user by their identifier without using a username, if this is allowed by their privacy settings.|
|callback_data|String|*Optional*. Data to be sent in a [callback query](/bots/api/types/callbackquery.md) to the bot when the button is pressed, 1-64 bytes|
|web_app|[WebAppInfo](/bots/api/types/webappinfo.md)|*Optional*. Description of the [Web App](/bots/webapps.md) that will be launched when the user presses the button. The Web App will be able to send an arbitrary message on behalf of the user using the method [answerWebAppQuery](/bots/api/methods/answerwebappquery.md). Available only in private chats between a user and the bot. Not supported for messages sent on behalf of a business account and ephemeral messages.|
|login_url|[LoginUrl](/bots/api/types/loginurl.md)|*Optional*. An HTTPS URL used to automatically authorize the user. Can be used as a replacement for the [Telegram Login Widget](/widgets/login.md). Not supported for ephemeral messages.|
|switch_inline_query|String|*Optional*. If set, pressing the button will prompt the user to select one of their chats, open that chat and insert the bot's username and the specified inline query in the input field. May be empty, in which case just the bot's username will be inserted. Not supported for messages sent in channel direct messages chats and on behalf of a business account.|
|switch_inline_query_current_chat|String|*Optional*. If set, pressing the button will insert the bot's username and the specified inline query in the current chat's input field. May be empty, in which case only the bot's username will be inserted.\
\
This offers a quick way for the user to open your bot in inline mode in the same chat - good for selecting something from multiple options. Not supported in channels and for messages sent in channel direct messages chats and on behalf of a business account.|
|switch_inline_query_chosen_chat|[SwitchInlineQueryChosenChat](/bots/api/types/switchinlinequerychosenchat.md)|*Optional*. If set, pressing the button will prompt the user to select one of their chats of the specified type, open that chat and insert the bot's username and the specified inline query in the input field. Not supported for messages sent in channel direct messages chats and on behalf of a business account.|
|copy_text|[CopyTextButton](/bots/api/types/copytextbutton.md)|*Optional*. Description of the button that copies the specified text to the clipboard|
|callback_game|[CallbackGame](/bots/api/types/callbackgame.md)|*Optional*. Description of the game that will be launched when the user presses the button.\
\
**NOTE:** This type of button **must** always be the first button in the first row.|
|pay|Boolean|*Optional*. Specify *True*, to send a [Pay button](/bots/api.md#payments). Substrings "⭐" and "XTR" in the buttons's text will be replaced with a Telegram Star icon. \
\
**NOTE:** This type of button **must** always be the first button in the first row and can only be used in invoice messages.|
|disabled|[DisabledButton](/bots/api/types/disabledbutton.md)|*Optional*. If set, then the button is disabled and does nothing|
