# setStickerSetThumbnail

> Part of the [Telegram Bot API](/bots/api.md). Canonical location: [setStickerSetThumbnail](/bots/api#setstickersetthumbnail).

Use this method to set the thumbnail of a regular or mask sticker set. The format of the thumbnail file must match the format of the stickers in the set. Returns *True* on success.

|Parameter|Type|Required|Description|
|-----------|
|name|String|Yes|Sticker set name|
|user_id|Integer|Yes|User identifier of the sticker set owner|
|thumbnail|[InputFile](/bots/api/types/inputfile.md) or String|Optional|A **.WEBP** or **.PNG** image with the thumbnail, must be up to 128 kilobytes in size and have a width and height of exactly 100px, or a **.TGS** animation with a thumbnail up to 32 kilobytes in size (see [https://core.telegram.org/stickers#animation-requirements](/stickers.md#animation-requirements) for animated sticker technical requirements), or a **.WEBM** video with the thumbnail up to 32 kilobytes in size; see [https://core.telegram.org/stickers#video-requirements](/stickers.md#video-requirements) for video sticker technical requirements. Pass a *file_id* as a String to send a file that already exists on the Telegram servers, pass an HTTP URL as a String for Telegram to get a file from the Internet, or upload a new one using multipart/form-data. [More information on Sending Files »](/bots/api.md#sending-files). Animated and video sticker set thumbnails can't be uploaded via HTTP URL. If omitted, then the thumbnail is dropped and the first sticker is used as the thumbnail.|
|format|String|Yes|Format of the thumbnail, must be one of "static" for a **.WEBP** or **.PNG** image, "animated" for a **.TGS** animation, or "video" for a **.WEBM** video|
