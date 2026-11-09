# InputPaidMediaLivePhoto

> Part of the [Telegram Bot API](/bots/api.md). Canonical location: [InputPaidMediaLivePhoto](/bots/api#inputpaidmedialivephoto).

The paid media to send is a live photo.

|Field|Type|Description|
|-----------|
|type|String|Type of the media, must be *live_photo*|
|media|String|Video of the live photo to send. Pass a file_id to send a file that exists on the Telegram servers (recommended) or pass "attach://&lt;file_attach_name&gt;" to upload a new one using multipart/form-data under &lt;file_attach_name&gt; name. [More information on Sending Files »](/bots/api.md#sending-files). Sending live photos by a URL is currently unsupported.|
|photo|String|The static photo to send. Pass a file_id to send a file that exists on the Telegram servers (recommended) or pass "attach://&lt;file_attach_name&gt;" to upload a new one using multipart/form-data under &lt;file_attach_name&gt; name. [More information on Sending Files »](/bots/api.md#sending-files). Sending live photos by a URL is currently unsupported.|
