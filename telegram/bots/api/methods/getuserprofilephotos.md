# getUserProfilePhotos

> Part of the [Telegram Bot API](/bots/api.md). Canonical location: [getUserProfilePhotos](/bots/api#getuserprofilephotos).

Use this method to get a list of profile pictures for a user. Returns a [UserProfilePhotos](/bots/api/types/userprofilephotos.md) object.

|Parameter|Type|Required|Description|
|-----------|
|user_id|Integer|Yes|Unique identifier of the target user|
|offset|Integer|Optional|Sequential number of the first photo to be returned. By default, all photos are returned.|
|limit|Integer|Optional|Limits the number of photos to be retrieved. Values between 1-100 are accepted. Defaults to 100.|
