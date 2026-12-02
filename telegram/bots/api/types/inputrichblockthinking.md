# InputRichBlockThinking

> Part of the [Telegram Bot API](/bots/api.md). Canonical location: [InputRichBlockThinking](/bots/api#inputrichblockthinking).

A block with a "Thinking..." placeholder, corresponding to the custom HTML tag `<tg-thinking>`. The block may be used only in [sendRichMessageDraft](/bots/api/methods/sendrichmessagedraft.md); therefore, it can't be received in messages. See [https://t.me/addemoji/AIActions](https://t.me/addemoji/AIActions) for examples of custom emoji that are recommended for usage in the block.

|Field|Type|Description|
|-----------|
|type|String|Type of the block, always "thinking"|
|text|[RichText](/bots/api/types/richtext.md)|Text of the block. See [https://t.me/addemoji/AIActions](https://t.me/addemoji/AIActions) for examples of custom emoji that are recommended for usage in the block.|
