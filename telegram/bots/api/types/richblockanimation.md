# RichBlockAnimation

> Part of the [Telegram Bot API](/bots/api.md). Canonical location: [RichBlockAnimation](/bots/api#richblockanimation).

A block with an animation, corresponding to the HTML tag `<video>`.

|Field|Type|Description|
|-----------|
|type|String|Type of the block, always "animation"|
|animation|[Animation](/bots/api/types/animation.md)|The animation|
|has_spoiler|True|*Optional*. *True*, if the media preview is covered by a spoiler animation|
|caption|[RichBlockCaption](/bots/api/types/richblockcaption.md)|*Optional*. Caption of the block|
