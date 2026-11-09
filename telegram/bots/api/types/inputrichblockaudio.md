# InputRichBlockAudio

> Part of the [Telegram Bot API](/bots/api.md). Canonical location: [InputRichBlockAudio](/bots/api#inputrichblockaudio).

A block with a music file, corresponding to the HTML tag `<audio>`.

|Field|Type|Description|
|-----------|
|type|String|Type of the block, always "audio"|
|audio|[InputMediaAudio](/bots/api/types/inputmediaaudio.md)|The audio. Caption is ignored.|
|caption|[RichBlockCaption](/bots/api/types/richblockcaption.md)|*Optional*. Caption of the block|
