# Venue

> Part of the [Telegram Bot API](/bots/api.md). Canonical location: [Venue](/bots/api#venue).

This object represents a venue.

|Field|Type|Description|
|-----------|
|location|[Location](/bots/api/types/location.md)|Venue location. Can't be a live location.|
|title|String|Name of the venue|
|address|String|Address of the venue|
|foursquare_id|String|*Optional*. Foursquare identifier of the venue|
|foursquare_type|String|*Optional*. Foursquare type of the venue. (For example, "arts_entertainment/default", "arts_entertainment/aquarium" or "food/icecream".)|
|google_place_id|String|*Optional*. Google Places identifier of the venue|
|google_place_type|String|*Optional*. Google Places type of the venue. (See [supported types](https://developers.google.com/places/web-service/supported_types).)|
