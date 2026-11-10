# ExternalReplyInfo

> Part of the [Telegram Bot API](/bots/api.md). Canonical location: [ExternalReplyInfo](/bots/api#externalreplyinfo).

This object contains information about a message that is being replied to, which may come from another chat or forum topic.

|Field|Type|Description|
|-----------|
|origin|[MessageOrigin](/bots/api/types/messageorigin.md)|Origin of the message replied to by the given message|
|chat|[Chat](/bots/api/types/chat.md)|*Optional*. Chat the original message belongs to. Available only if the chat is a supergroup or a channel.|
|message_id|Integer|*Optional*. Unique message identifier inside the original chat. Available only if the original chat is a supergroup or a channel.|
|link_preview_options|[LinkPreviewOptions](/bots/api/types/linkpreviewoptions.md)|*Optional*. Options used for link preview generation for the original message, if it is a text message|
|animation|[Animation](/bots/api/types/animation.md)|*Optional*. Message is an animation, information about the animation|
|audio|[Audio](/bots/api/types/audio.md)|*Optional*. Message is an audio file, information about the file|
|document|[Document](/bots/api/types/document.md)|*Optional*. Message is a general file, information about the file|
|live_photo|[LivePhoto](/bots/api/types/livephoto.md)|*Optional*. Message is a live photo, information about the live photo|
|paid_media|[PaidMediaInfo](/bots/api/types/paidmediainfo.md)|*Optional*. Message contains paid media; information about the paid media|
|photo|Array of [PhotoSize](/bots/api/types/photosize.md)|*Optional*. Message is a photo, available sizes of the photo|
|sticker|[Sticker](/bots/api/types/sticker.md)|*Optional*. Message is a sticker, information about the sticker|
|story|[Story](/bots/api/types/story.md)|*Optional*. Message is a forwarded story|
|video|[Video](/bots/api/types/video.md)|*Optional*. Message is a video, information about the video|
|video_note|[VideoNote](/bots/api/types/videonote.md)|*Optional*. Message is a [video note](https://telegram.org/blog/video-messages-and-telescope), information about the video message|
|voice|[Voice](/bots/api/types/voice.md)|*Optional*. Message is a voice message, information about the file|
|widget|[Widget](/bots/api/types/widget.md)|*Optional*. Message is an HTML widget, information about the widget|
|has_media_spoiler|True|*Optional*. *True*, if the message media is covered by a spoiler animation|
|checklist|[Checklist](/bots/api/types/checklist.md)|*Optional*. Message is a checklist|
|contact|[Contact](/bots/api/types/contact.md)|*Optional*. Message is a shared contact, information about the contact|
|dice|[Dice](/bots/api/types/dice.md)|*Optional*. Message is a dice with random value|
|game|[Game](/bots/api/types/game.md)|*Optional*. Message is a game, information about the game. [More about games »](/bots/api.md#games)|
|giveaway|[Giveaway](/bots/api/types/giveaway.md)|*Optional*. Message is a scheduled giveaway, information about the giveaway|
|giveaway_winners|[GiveawayWinners](/bots/api/types/giveawaywinners.md)|*Optional*. A giveaway with public winners was completed|
|invoice|[Invoice](/bots/api/types/invoice.md)|*Optional*. Message is an invoice for a [payment](/bots/api.md#payments), information about the invoice. [More about payments »](/bots/api.md#payments)|
|location|[Location](/bots/api/types/location.md)|*Optional*. Message is a shared location, information about the location|
|poll|[Poll](/bots/api/types/poll.md)|*Optional*. Message is a native poll, information about the poll|
|venue|[Venue](/bots/api/types/venue.md)|*Optional*. Message is a venue, information about the venue|
