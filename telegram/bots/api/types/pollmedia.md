# PollMedia

> Part of the [Telegram Bot API](/bots/api.md). Canonical location: [PollMedia](/bots/api#pollmedia).

At most **one** of the optional fields can be present in any given object.

|Field|Type|Description|
|-----------|
|animation|[Animation](/bots/api/types/animation.md)|*Optional*. Media is an animation, information about the animation|
|audio|[Audio](/bots/api/types/audio.md)|*Optional*. Media is an audio file, information about the file; currently, can't be received in a poll option|
|document|[Document](/bots/api/types/document.md)|*Optional*. Media is a general file, information about the file; currently, can't be received in a poll option|
|link|[Link](/bots/api/types/link.md)|*Optional*. The HTTP link attached to the poll option|
|live_photo|[LivePhoto](/bots/api/types/livephoto.md)|*Optional*. Media is a live photo, information about the live photo|
|location|[Location](/bots/api/types/location.md)|*Optional*. Media is a shared location, information about the location|
|photo|Array of [PhotoSize](/bots/api/types/photosize.md)|*Optional*. Media is a photo, available sizes of the photo|
|sticker|[Sticker](/bots/api/types/sticker.md)|*Optional*. Media is a sticker, information about the sticker; currently, for poll options only|
|venue|[Venue](/bots/api/types/venue.md)|*Optional*. Media is a venue, information about the venue|
|video|[Video](/bots/api/types/video.md)|*Optional*. Media is a video, information about the video|
