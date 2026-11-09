# PhotoSize

> Part of the [Telegram Bot API](/bots/api.md). Canonical location: [PhotoSize](/bots/api#photosize).

This object represents one size of a photo or a [file](/bots/api/types/document.md) / [sticker](/bots/api/types/sticker.md) thumbnail.

|Field|Type|Description|
|-----------|
|file_id|String|Identifier for this file, which can be used to download or reuse the file|
|file_unique_id|String|Unique identifier for this file, which is supposed to be the same over time and for different bots. Can't be used to download or reuse the file.|
|width|Integer|Photo width|
|height|Integer|Photo height|
|file_size|Integer|*Optional*. File size in bytes|
