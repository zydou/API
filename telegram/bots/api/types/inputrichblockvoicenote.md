# InputRichBlockVoiceNote

> Part of the [Telegram Bot API](/bots/api.md). Canonical location: [InputRichBlockVoiceNote](/bots/api#inputrichblockvoicenote).

A block with a voice note, corresponding to the HTML tag `<audio>`.

|Field|Type|Description|
|-----------|
|type|String|Type of the block, always "voice_note"|
|voice_note|[InputMediaVoiceNote](/bots/api/types/inputmediavoicenote.md)|The voice note. Caption is ignored.|
|caption|[RichBlockCaption](/bots/api/types/richblockcaption.md)|*Optional*. Caption of the block|
