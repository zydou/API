# InputRichBlockPhoto

> Part of the [Telegram Bot API](/bots/api.md). Canonical location: [InputRichBlockPhoto](/bots/api#inputrichblockphoto).

A block with a photo, corresponding to the HTML tag `<img>`.

|Field|Type|Description|
|-----------|
|type|String|Type of the block, always "photo"|
|photo|[InputMediaPhoto](/bots/api/types/inputmediaphoto.md)|The photo. Caption is ignored.|
|caption|[RichBlockCaption](/bots/api/types/richblockcaption.md)|*Optional*. Caption of the block|
