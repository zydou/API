# PassportData

> Part of the [Telegram Bot API](/bots/api.md). Canonical location: [PassportData](/bots/api#passportdata).

Describes Telegram Passport data shared with the bot by the user.

|Field|Type|Description|
|-----------|
|data|Array of [EncryptedPassportElement](/bots/api/types/encryptedpassportelement.md)|Array with information about documents and other Telegram Passport elements that was shared with the bot|
|credentials|[EncryptedCredentials](/bots/api/types/encryptedcredentials.md)|Encrypted credentials required to decrypt the data|
