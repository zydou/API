# StarAmount

> Part of the [Telegram Bot API](/bots/api.md). Canonical location: [StarAmount](/bots/api#staramount).

Describes an amount of Telegram Stars.

|Field|Type|Description|
|-----------|
|amount|Integer|Integer amount of Telegram Stars, rounded to 0; can be negative|
|nanostar_amount|Integer|*Optional*. The number of 1/1000000000 shares of Telegram Stars; from -999999999 to 999999999; can be negative if and only if *amount* is non-positive|
