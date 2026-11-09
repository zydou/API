# PassportElementErrorFile

> Part of the [Telegram Bot API](/bots/api.md). Canonical location: [PassportElementErrorFile](/bots/api#passportelementerrorfile).

Represents an issue with a document scan. The error is considered resolved when the file with the document scan changes.

|Field|Type|Description|
|-----------|
|source|String|Error source, must be *file*|
|type|String|The section of the user's Telegram Passport which has the issue, one of "utility_bill", "bank_statement", "rental_agreement", "passport_registration", "temporary_registration"|
|file_hash|String|Base64-encoded file hash|
|message|String|Error message|
