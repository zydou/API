# InputRichBlockVideo

> Part of the [Telegram Bot API](/bots/api.md). Canonical location: [InputRichBlockVideo](/bots/api#inputrichblockvideo).

A block with a video, corresponding to the HTML tag `<video>`.

|Field|Type|Description|
|-----------|
|type|String|Type of the block, always "video"|
|video|[InputMediaVideo](/bots/api/types/inputmediavideo.md)|The video. Caption is ignored.|
|caption|[RichBlockCaption](/bots/api/types/richblockcaption.md)|*Optional*. Caption of the block|
