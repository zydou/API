# InputRichBlockAnimation

> Part of the [Telegram Bot API](/bots/api.md). Canonical location: [InputRichBlockAnimation](/bots/api#inputrichblockanimation).

A block with an animation, corresponding to the HTML tag `<video>`.

|Field|Type|Description|
|-----------|
|type|String|Type of the block, always "animation"|
|animation|[InputMediaAnimation](/bots/api/types/inputmediaanimation.md)|The animation. Caption is ignored.|
|caption|[RichBlockCaption](/bots/api/types/richblockcaption.md)|*Optional*. Caption of the block|
