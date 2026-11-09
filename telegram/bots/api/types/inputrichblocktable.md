# InputRichBlockTable

> Part of the [Telegram Bot API](/bots/api.md). Canonical location: [InputRichBlockTable](/bots/api#inputrichblocktable).

A table, corresponding to the HTML tag `<table>`.

|Field|Type|Description|
|-----------|
|type|String|Type of the block, always "table"|
|cells|Array of Array of [RichBlockTableCell](/bots/api/types/richblocktablecell.md)|Cells of the table|
|is_bordered|True|*Optional*. Pass *True* if the table has borders|
|is_striped|True|*Optional*. Pass *True* if the table is striped|
|is_compact|True|*Optional*. Pass *True* if table cells must have smaller indents|
|caption|[RichText](/bots/api/types/richtext.md)|*Optional*. Caption of the table|
