# InputRichMessageMedia

> Part of the [Telegram Bot API](/bots/api.md). Canonical location: [InputRichMessageMedia](/bots/api#inputrichmessagemedia).

Describes a media element embedded in an outgoing rich message.

|Field|Type|Description|
|-----------|
|id|String|Unique identifier of the media used in a `tg://photo?id=`, `tg://video?id=`, `tg://document?id=`, or `tg://audio?id=` link. 1-64 characters, only `A-Z`, `a-z`, `0-9`, `_` and `-` are allowed.|
|media|[InputMediaAnimation](/bots/api/types/inputmediaanimation.md) or [InputMediaAudio](/bots/api/types/inputmediaaudio.md) or [InputMediaDocument](/bots/api/types/inputmediadocument.md) or [InputMediaPhoto](/bots/api/types/inputmediaphoto.md) or [InputMediaVideo](/bots/api/types/inputmediavideo.md) or [InputMediaVoiceNote](/bots/api/types/inputmediavoicenote.md)|The media to be sent. Everything except the media itself and its properties is ignored.|
