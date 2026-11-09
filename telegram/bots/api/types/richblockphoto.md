# RichBlockPhoto

> Part of the [Telegram Bot API](/bots/api.md). Canonical location: [RichBlockPhoto](/bots/api#richblockphoto).

A block with a photo, corresponding to the HTML tag `<img>`.

|Field|Type|Description|
|-----------|
|type|String|Type of the block, always "photo"|
|photo|Array of [PhotoSize](/bots/api/types/photosize.md)|Available sizes of the photo|
|has_spoiler|True|*Optional*. *True*, if the media preview is covered by a spoiler animation|
|caption|[RichBlockCaption](/bots/api/types/richblockcaption.md)|*Optional*. Caption of the block|
