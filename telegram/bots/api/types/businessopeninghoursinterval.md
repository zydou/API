# BusinessOpeningHoursInterval

> Part of the [Telegram Bot API](/bots/api.md). Canonical location: [BusinessOpeningHoursInterval](/bots/api#businessopeninghoursinterval).

Describes an interval of time during which a business is open.

|Field|Type|Description|
|-----------|
|opening_minute|Integer|The minute's sequence number in a week, starting on Monday, marking the start of the time interval during which the business is open; 0 - 7 \* 24 \* 60|
|closing_minute|Integer|The minute's sequence number in a week, starting on Monday, marking the end of the time interval during which the business is open; 0 - 8 \* 24 \* 60|
