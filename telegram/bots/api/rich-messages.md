# Rich messages

> Part of the [Telegram Bot API](/bots/api.md). Canonical location: [Rich messages](/bots/api#rich-messages).

The following methods and objects allow your bot to handle and send rich messages.

## Rich Message Formatting Options

[Rich messages](/bots/api/types/inputrichmessage.md) support advanced structured formatting options like headings, lists, tables, media, block quotations, collapsible blocks, footnotes, and formulas. Telegram clients will render them accordingly. You can specify rich message content using [Markdown-style](/bots/api/rich-messages.md#rich-markdown-style) or [HTML-style](/bots/api/rich-messages.md#rich-html-style) formatting, or explicit [blocks](/bots/api/types/inputrichblock.md).

Plain URLs, e-mail addresses, username mentions, hashtags, cashtags, bot commands, phone numbers, and bank card numbers are detected automatically. To disable automatic entity detection, pass *True* in the *skip_entity_detection* field. Note that Telegram clients will display an alert to the user before opening an inline link ('Open this link?' together with the full URL).

When [Markdown-style](/bots/api/rich-messages.md#rich-markdown-style) or [HTML-style](/bots/api/rich-messages.md#rich-html-style) formatting is used, you can use links in the form `tg://photo?id=...`, `tg://video?id=...`, `tg://document?id=...`, and `tg://audio?id=...` instead of an HTTP URL to reuse previously uploaded files or upload a new file.

#### Rich Message Limits

Rich messages are subject to the following limits:

* Up to **32768 UTF-8 characters** in the rich message text, including custom emoji alternative text and formula source.
* Up to **500 blocks**, including nested blocks, list items, ordered list items, table rows, quotation blocks, and details blocks.
* Up to **16 levels** of nested formatting and blocks.
* Up to **50 media attachments** in total.
* Up to **20 columns** in a table.

#### Rich Markdown style

To use this mode, pass rich message content in the *markdown* field. Use the following syntax in your message:

    **bold text**
    __bold text__
    *italic text*
    _italic text_
    ~~strikethrough text~~
    `inline fixed-width code`
    ==marked text==
    ||spoiler||

    [inline URL](https://t.me/)
    [inline e-mail](mailto:user@example.com)
    [inline phone number](tel:+123456789)
    [inline mention of a user](tg://user?id=123456789)
    ![👍](tg://emoji?id=5368324170671202286)
    ![22:45 tomorrow](tg://time?unix=1647531900&format=wDT)
    $x^2 + y^2$
    \#hashtag $USD +12345678901, card: 4242 4242 4242 4242, https://t.me t.me a@t.me /command @username
    all the text above was on the same line

    # Heading 1
    ## Heading 2
    ### Heading 3
    #### Heading 4
    ##### Heading 5
    ###### Heading 6

    Paragraph text

    ```python
      print('pre-formatted fixed-width code block written in the Python programming language')
    ```

    ---

    - unordered list item
    * unordered list item
    + unordered list item

    1. ordered list item
    2. ordered list item

    - [ ] task list item
    - [x] completed task list item

    >Block quotation started
    >
    >Block quotation continued on the next line
    >Block quotation continued on the same line
    >
    >The last line of the block quotation

    ![](https://telegram.org/example/photo.jpg)
    ![](https://telegram.org/example/video.mp4)
    ![](https://telegram.org/example/audio.mp3)
    ![](https://telegram.org/example/audio.ogg)
    ![](https://telegram.org/example/animation.gif)
    ![](https://telegram.org/example/document.zip)

    ![](https://telegram.org/example/photo.jpg "Photo caption")
    ![](https://telegram.org/example/video.mp4 "Video caption")
    ![](https://telegram.org/example/audio.mp3 "Audio caption")
    ![](https://telegram.org/example/audio.ogg "Voice note caption")
    ![](https://telegram.org/example/animation.gif "Animation caption")
    ![](https://telegram.org/example/document.zip "Document caption")

    | Header 1 | Header 2 |
    |:---------|:--------:|
    | left     | center   |

    Text with a reference[^id1] and another one[^id2].

    [^id1]: Definition of the first footnote.
    [^id2]: Definition of the second footnote.

    $$E = mc^2$$

    ```math
    E = mc^2
    ```

    ## Example Nested Syntax Report for _Q1_
    Intro with <u>underlined text</u>, ==marked text==, and $x^2 + y^2$.
    **Bold _italic <u>underlined italic bold</u> italic_ bold**
    <u>In inline tags, nested **markdown** is parsed</u>
    >Quote with **bold text, ~~strikethrough, and <tg-spoiler>spoiler</tg-spoiler>~~**, plus [a link](https://t.me/).

    - List item with `code`, <sup>superscript</sup>, <sub>subscript</sub>, and a footnote[^note]
    - Another item with **bold <tg-spoiler><code>spoiler code</code></tg-spoiler>**
    - Another item with ~~strikethrough and <ins>inserted text</ins>~~

    | Metric | Value |
    |:-------|------:|
    | Speed  | **42** <sup>ms</sup> |
    | Status | <tg-spoiler>ready</tg-spoiler> |

    [^note]: Footnote with _italic text_ and <u>HTML underline</u>.

    ---

    # Details blocks can contain Markdown content:

    <details open><summary>Summary with **bold text**</summary>

    ### Details heading
    - List item with _italic text_
    - List item with <tg-spoiler>spoiler</tg-spoiler>

    </details>

    # Collages and slideshows can contain Markdown media blocks:

    <tg-collage>

    ![](https://telegram.org/example/photo.jpg)
    ![](https://telegram.org/example/video.mp4)

    </tg-collage>

    <tg-slideshow>

    ![](https://telegram.org/example/photo.jpg)
    ![](https://telegram.org/example/video.mp4)

    </tg-slideshow>

For formatting features that don't have Markdown syntax, use [HTML tags](/bots/api/rich-messages.md#rich-html-style):

    <u>underlined text</u>, <ins>underlined text</ins>
    <sub>subscript text</sub>
    <sup>superscript text</sup>
    <a name="chapter-1"></a>
    <aside>Pull quote<cite>The Author</cite></aside>
    <details open><summary>Title</summary>Content</details>
    <tg-map lat="41.9" long="12.5" zoom="14"/>
    <tg-collage><img src="https://telegram.org/example/photo.jpg"/><figcaption>Caption<cite>The Author</cite></figcaption></tg-collage>
    <tg-slideshow><img src="https://telegram.org/example/photo.jpg"/><video src="https://telegram.org/example/video.mp4"/><figcaption>Slideshow caption<cite>The Author</cite></figcaption></tg-slideshow>
    <p>Inline buttons:
      <tg-button type="url" style="success" url="https://t.me">url</tg-button>
      <tg-button type="url" url="tg://user?id=777000">user</tg-button>
      <tg-button type="callback_data" style="link" data="callback">callback with the date <tg-time unix="1647531900" format="wDT">22:45 tomorrow</tg-time> and the custom emoji <tg-emoji emoji-id="5368324170671202286">👍</tg-emoji></tg-button>
      <tg-button type="web_app" style="danger" url="https://telegram.org">Mini App (private chats only)</tg-button>
      <tg-button type="login_url" url="https://t.me" forward-text="forward text" request-write-access>login (requires domain set up via @BotFather)</tg-button>
      <tg-button type="switch_inline_query" style="primary" query="inline">inline</tg-button>
      <tg-button type="switch_inline_query_current_chat" query="inline 2">inline 2</tg-button>
      <tg-button type="switch_inline_query_chosen_chat" query="inline 3" allow-user-chats allow-bot-chats allow-group-chats allow-channel-chats>inline 3</tg-button>
      <tg-button type="copy_text" text="...copy">Copy</tg-button>
      <tg-button type="disabled">Disabled</tg-button>
    </p>
    <tg-button-row align="left">
      <tg-button type="url" url="https://t.me">url</tg-button>
      <tg-button type="url" style="success" url="tg://user?id=777000">user</tg-button>
      <tg-button type="callback_data" style="link" data="callback">callback</tg-button>
    </tg-button-row>
    <tg-button-row align="center">
      <tg-button type="web_app" url="https://telegram.org">Mini App (private chats only)</tg-button>
    </tg-button-row>
    <tg-button-row align="center">
      <tg-button type="login_url" style="danger" url="https://t.me" forward-text="forward text" request-write-access>login (requires domain set up via @BotFather)</tg-button>
    </tg-button-row>
    <tg-button-row align="right">
      <tg-button type="switch_inline_query" query="inline">inline</tg-button>
      <tg-button type="switch_inline_query_current_chat" query="inline 2">inline 2</tg-button>
      <tg-button type="switch_inline_query_chosen_chat" query="inline 3" allow-user-chats allow-group-chats allow-channel-chats>inline 3</tg-button>
    </tg-button-row>
    <tg-button-row>
      <tg-button type="copy_text" text="...copy">Copy</tg-button>
      <tg-button type="disabled" style="primary">Disabled</tg-button>
    </tg-button-row>

Additionally, you can use the following tag in [sendRichMessageDraft](/bots/api/methods/sendrichmessagedraft.md):

    <tg-thinking>Thinking...</tg-thinking>

Please note:

* Rich Markdown is compatible with GitHub Flavored Markdown where possible and can contain arbitrary HTML. Supported rich message HTML tags are parsed as described in [Rich HTML style](/bots/api/rich-messages.md#rich-html-style).
* Media can be specified only as a separate block.
* Media blocks support only HTTP and HTTPS URLs.
* Media type is determined by the MIME type and the URL of the media.
* In media syntax, the optional title after the URL is used as the caption; for example, ![](url "Photo caption") displays "Photo caption" under the media.
* Table cells can contain only inline formatting.
* Formula source is treated as raw LaTeX.
* Markdown isn't parsed inside block HTML tags other than <details>, <tg-collage> and <tg-slideshow>; therefore, only HTML tags can be used there.
* See [date-time entity formatting](/bots/api/formatting.md#date-time-entity-formatting) for more details about supported date-time formats.

#### Rich HTML style

To use this mode, pass rich message content in the *html* field. The following tags are currently supported:

    <a name="chapter-0"></a>
    <b>bold text</b>, <strong>bold text</strong>
    <i>italic text</i>, <em>italic text</em>
    <u>underlined text</u>, <ins>underlined text</ins>
    <s>strikethrough text</s>, <strike>strikethrough text</strike>, <del>strikethrough text</del>
    <code>inline fixed-width code</code>
    <mark>marked text</mark>
    <sub>subscript text</sub>
    <sup>superscript text</sup>
    <tg-spoiler>spoiler</tg-spoiler>

    <a href="#note-1">Reference</a>
    <a href="https://t.me/">inline URL</a>
    <a href="mailto:user@example.com">inline e-mail</a>
    <a href="tel:+123456789">inline phone number</a>
    <a href="tg://user?id=123456789">inline mention of a user</a>
    <a href="#chapter-1">in-document link</a>
    <a name="chapter-1"></a>

    <tg-reference name="note-1">Referenced text</tg-reference>
    <tg-emoji emoji-id="5368324170671202286">👍</tg-emoji>
    <img src="tg://emoji?id=5368324170671202286" alt="👍"/>
    <tg-time unix="1647531900" format="wDT">22:45 tomorrow</tg-time>
    <tg-math>x^2 + y^2</tg-math>

    #hashtag $USD +12345678901, card: 4242 4242 4242 4242, https://t.me t.me a@t.me /command @username

    all the text above was on the same line

    <h1>Heading 1</h1>
    <h2>Heading 2</h2>
    <h3>Heading 3</h3>
    <h4>Heading 4</h4>
    <h5>Heading 5</h5>
    <h6>Heading 6</h6>

    <a name="chapter-2"></a>

    <p>Paragraph text</p>
    <pre>pre-formatted fixed-width code block</pre>
    <pre><code class="language-python">  print('pre-formatted fixed-width code block written in the Python programming language')</code></pre>
    <footer>Footer text</footer>
    <hr/>
    <ul><li>unordered list item</li></ul>
    <ol><li>ordered list item</li></ol>
    <ol start="3" type="a" reversed><li>ordered list item</li></ol>
    <ol><li value="7" type="i">ordered list item with explicit number</li></ol>
    <ul>
    <li><input type="checkbox" checked>Checked checkbox</li>
    <li><input type="checkbox">Unchecked checkbox</li>
    </ul>

    <blockquote>Block quotation started<br>Block quotation continued<br>The last line of the block quotation<cite>The Author</cite></blockquote>
    <blockquote expandable>Expandable block quotation started<br>Expandable block quotation continued<br>Expandable block quotation continued<br>Expandable block quotation continued<br>The last line of the expandable block quotation<cite>The Author</cite></blockquote>
    <aside>Pull quote<cite>The Author</cite></aside>

    <img src="https://telegram.org/example/photo.jpg"/>
    <video src="https://telegram.org/example/video.mp4"></video>
    <audio src="https://telegram.org/example/audio.mp3"></audio>
    <audio src="https://telegram.org/example/audio.ogg"></audio>
    <video src="https://telegram.org/example/animation.gif"></video>
    <tg-document src="https://telegram.org/example/document.zip"></tg-document>

    <figure><img src="https://telegram.org/example/photo.jpg" tg-spoiler/><figcaption>Photo caption<cite>Photo credit</cite></figcaption></figure>
    <figure><video src="https://telegram.org/example/video.mp4" tg-spoiler></video><figcaption>Video caption</figcaption></figure>
    <figure><audio src="https://telegram.org/example/audio.mp3"></audio><figcaption>Audio caption</figcaption></figure>
    <figure><audio src="https://telegram.org/example/audio.ogg"></audio><figcaption>Voice note caption</figcaption></figure>
    <figure><video src="https://telegram.org/example/animation.gif" tg-spoiler></video><figcaption>Animation caption</figcaption></figure>
    <figure><tg-document src="https://telegram.org/example/document.zip"></tg-document><figcaption>Document caption</figcaption></figure>

    <tg-map lat="41.9" long="12.5" zoom="14"/>
    <figure><tg-map lat="41.9" long="12.5" zoom="14"/><figcaption>Map caption</figcaption></figure>

    <tg-collage><img src="https://telegram.org/example/photo.jpg"/><video src="https://telegram.org/example/video.mp4"/></tg-collage>
    <tg-collage><video src="https://telegram.org/example/video.mp4"/><img src="https://telegram.org/example/photo.jpg"/><figcaption>Collage caption</figcaption></tg-collage>
    <tg-slideshow><img src="https://telegram.org/example/photo.jpg"/><video src="https://telegram.org/example/video.mp4"/></tg-slideshow>
    <tg-slideshow><video src="https://telegram.org/example/video.mp4"/><img src="https://telegram.org/example/photo.jpg"/><figcaption>Slideshow caption</figcaption></tg-slideshow>

    <table><tr><th>Header 1</th><th>Header 2</th></tr><tr><td>Value 1</td><td>Value 2</td></tr></table>
    <table bordered striped compact><caption>Table caption</caption>
    <tr><td colspan="2" rowspan="2" align="left">Value</td><td align="center">Value2</td><td align="right">Value3</td></tr>
    <tr><td valign="top">Value4</td><td valign="middle">Value5</td><td valign="bottom">Value6</td></tr>
    <tr><td>Value7</td></tr></table>

    <details><summary>Title</summary>Content</details>
    <details open><summary>Title</summary>Content</details>
    <tg-math-block>E = mc^2</tg-math-block>
    <p>Inline buttons:
      <tg-button type="url" style="success" url="https://t.me">url</tg-button>
      <tg-button type="url" url="tg://user?id=777000">user</tg-button>
      <tg-button type="callback_data" style="link" data="callback">callback with the date <tg-time unix="1647531900" format="wDT">22:45 tomorrow</tg-time> and the custom emoji <tg-emoji emoji-id="5368324170671202286">👍</tg-emoji></tg-button>
      <tg-button type="web_app" style="danger" url="https://telegram.org">Mini App (private chats only)</tg-button>
      <tg-button type="login_url" url="https://t.me" forward-text="forward text" request-write-access>login (requires domain set up via @BotFather)</tg-button>
      <tg-button type="switch_inline_query" style="primary" query="inline">inline</tg-button>
      <tg-button type="switch_inline_query_current_chat" query="inline 2">inline 2</tg-button>
      <tg-button type="switch_inline_query_chosen_chat" query="inline 3" allow-user-chats allow-bot-chats allow-group-chats allow-channel-chats>inline 3</tg-button>
      <tg-button type="copy_text" text="...copy">Copy</tg-button>
      <tg-button type="disabled">Disabled</tg-button>
    </p>
    <tg-button-row align="left">
      <tg-button type="url" url="https://t.me">url</tg-button>
      <tg-button type="url" style="success" url="tg://user?id=777000">user</tg-button>
      <tg-button type="callback_data" style="link" data="callback">callback</tg-button>
    </tg-button-row>
    <tg-button-row align="center">
      <tg-button type="web_app" url="https://telegram.org">Mini App (private chats only)</tg-button>
    </tg-button-row>
    <tg-button-row align="center">
      <tg-button type="login_url" style="danger" url="https://t.me" forward-text="forward text" request-write-access>login (requires domain set up via @BotFather)</tg-button>
    </tg-button-row>
    <tg-button-row align="right">
      <tg-button type="switch_inline_query" query="inline">inline</tg-button>
      <tg-button type="switch_inline_query_current_chat" query="inline 2">inline 2</tg-button>
      <tg-button type="switch_inline_query_chosen_chat" query="inline 3" allow-user-chats allow-group-chats allow-channel-chats>inline 3</tg-button>
    </tg-button-row>
    <tg-button-row>
      <tg-button type="copy_text" text="...copy">Copy</tg-button>
      <tg-button type="disabled" style="primary">Disabled</tg-button>
    </tg-button-row>

Additionally, you can use the following tag in [sendRichMessageDraft](/bots/api/methods/sendrichmessagedraft.md):

    <tg-thinking>Thinking...</tg-thinking>

Please note:

* Only the tags mentioned above are currently supported.
* All numerical HTML entities are supported.
* The API currently supports only the following named HTML entities: `&lt;`, `&gt;`, `&amp;`, `&quot;`, `&apos;`, `&nbsp;`, `&hellip;`, `&mdash;`, `&ndash;`, `&lsquo;`, `&rsquo;`, `&ldquo;` and `&rdquo;`.
* Use nested `pre` and `code` tags to define the programming language for a pre-formatted block.
* Programming language can't be specified for standalone `code` tags.
* Links `mailto:...`, `tel:...`, and `tg://user?id=...` are rendered as e-mail links, phone links, and inline mentions respectively. Other supported links are rendered as regular inline links.
* Images, videos, and audio files can be specified only as separate media blocks.
* Media blocks support only HTTP and HTTPS URLs.
* An empty `<a name="..."></a>` on its own creates an anchor that can be linked to with `<a href="#...">...</a>`.
* In `<figcaption>`, you can use `<cite>` tags to specify caption credit.
* Use `<tg-reference name="...">...</tg-reference>` to define referenced text that can be linked to with `<a href="#...">...</a>`.
* The body of a `<details>` tag can contain rich message content. If the `open` attribute is specified, the block is expanded by default.
* Formula source is treated as raw LaTeX.
* See [date-time entity formatting](/bots/api/formatting.md#date-time-entity-formatting) for more details about supported date-time formats.


Methods and types defined in this section:

- [RichMessage](/bots/api/types/richmessage.md): Rich formatted message.
- [InputRichMessage](/bots/api/types/inputrichmessage.md): Describes a rich message to be sent.
- [InputRichMessageMedia](/bots/api/types/inputrichmessagemedia.md): Describes a media element embedded in an outgoing rich message.
- [sendRichMessage](/bots/api/methods/sendrichmessage.md): send rich messages.
- [sendRichMessageDraft](/bots/api/methods/sendrichmessagedraft.md): stream a partial rich message to a user while the message is being generated.
- [RichMessageButton](/bots/api/types/richmessagebutton.md): a button in a RichMessage.
- [RichText](/bots/api/types/richtext.md): a rich formatted text.
- [RichTextBold](/bots/api/types/richtextbold.md): A bold text.
- [RichTextItalic](/bots/api/types/richtextitalic.md): An italicized text.
- [RichTextUnderline](/bots/api/types/richtextunderline.md): An underlined text.
- [RichTextStrikethrough](/bots/api/types/richtextstrikethrough.md): A strikethrough text.
- [RichTextSpoiler](/bots/api/types/richtextspoiler.md): A text covered by a spoiler.
- [RichTextDateTime](/bots/api/types/richtextdatetime.md): Formatted date and time.
- [RichTextTextMention](/bots/api/types/richtexttextmention.md): A mention of a Telegram user by their identifier.
- [RichTextSubscript](/bots/api/types/richtextsubscript.md): A subscript text.
- [RichTextSuperscript](/bots/api/types/richtextsuperscript.md): A superscript text.
- [RichTextMarked](/bots/api/types/richtextmarked.md): A marked text.
- [RichTextCode](/bots/api/types/richtextcode.md): A monowidth text.
- [RichTextCustomEmoji](/bots/api/types/richtextcustomemoji.md): A custom emoji.
- [RichTextMathematicalExpression](/bots/api/types/richtextmathematicalexpression.md): A mathematical expression.
- [RichTextUrl](/bots/api/types/richtexturl.md): A text with a link.
- [RichTextEmailAddress](/bots/api/types/richtextemailaddress.md): A text with an email address.
- [RichTextPhoneNumber](/bots/api/types/richtextphonenumber.md): A text with a phone number.
- [RichTextBankCardNumber](/bots/api/types/richtextbankcardnumber.md): A text with a bank card number.
- [RichTextTonAddress](/bots/api/types/richtexttonaddress.md): An address in the TON blockchain.
- [RichTextMention](/bots/api/types/richtextmention.md): A mention by a username.
- [RichTextHashtag](/bots/api/types/richtexthashtag.md): A hashtag.
- [RichTextCashtag](/bots/api/types/richtextcashtag.md): A cashtag.
- [RichTextBotCommand](/bots/api/types/richtextbotcommand.md): A bot command.
- [RichTextButton](/bots/api/types/richtextbutton.md): A button.
- [RichTextAnchor](/bots/api/types/richtextanchor.md): An anchor.
- [RichTextAnchorLink](/bots/api/types/richtextanchorlink.md): A link to an anchor.
- [RichTextReference](/bots/api/types/richtextreference.md): A reference.
- [RichTextReferenceLink](/bots/api/types/richtextreferencelink.md): A link to a reference.
- [RichBlockCaption](/bots/api/types/richblockcaption.md): Caption of a rich formatted block.
- [RichBlockTableCell](/bots/api/types/richblocktablecell.md): Cell in a table.
- [RichBlockListItem](/bots/api/types/richblocklistitem.md): An item of a list.
- [RichBlock](/bots/api/types/richblock.md): a block in a rich formatted message.
- [RichBlockParagraph](/bots/api/types/richblockparagraph.md): A text paragraph, corresponding to the HTML tag `<p>`.
- [RichBlockSectionHeading](/bots/api/types/richblocksectionheading.md): A section heading, corresponding to the HTML tags `<h1>`, `<h2>`, `<h3>`, `<h4>`, `<h5>`, or `<h6>`.
- [RichBlockPreformatted](/bots/api/types/richblockpreformatted.md): A preformatted text block, corresponding to the nested HTML tags `<pre>` and `<code>`.
- [RichBlockFooter](/bots/api/types/richblockfooter.md): A footer, corresponding to the HTML tag `<footer>`.
- [RichBlockDivider](/bots/api/types/richblockdivider.md): A divider, corresponding to the HTML tag `<hr/>`.
- [RichBlockMathematicalExpression](/bots/api/types/richblockmathematicalexpression.md): A block with a mathematical expression in LaTeX format, corresponding to the custom HTML tag `<tg-math-block>`.
- [RichBlockAnchor](/bots/api/types/richblockanchor.md): A block with an anchor, corresponding to the HTML tag `<a>` with the attribute `name`.
- [RichBlockList](/bots/api/types/richblocklist.md): A list of blocks, corresponding to the HTML tag `<ul>` or `<ol>` with multiple nested tags `<li>`.
- [RichBlockBlockQuotation](/bots/api/types/richblockblockquotation.md): A block quotation, corresponding to the HTML tag `<blockquote>`.
- [RichBlockExpandableBlockQuotation](/bots/api/types/richblockexpandableblockquotation.md): A block quotation, corresponding to the HTML tag `<blockquote>` with the custom attribute `"expandable"`.
- [RichBlockPullQuotation](/bots/api/types/richblockpullquotation.md): A quotation with centered text, loosely corresponding to the HTML tag `<aside>`.
- [RichBlockCollage](/bots/api/types/richblockcollage.md): A collage, corresponding to the custom HTML tag `<tg-collage>`.
- [RichBlockSlideshow](/bots/api/types/richblockslideshow.md): A slideshow, corresponding to the custom HTML tag `<tg-slideshow>`.
- [RichBlockTable](/bots/api/types/richblocktable.md): A table, corresponding to the HTML tag `<table>`.
- [RichBlockDetails](/bots/api/types/richblockdetails.md): An expandable block for details disclosure, corresponding to the HTML tag `<details>`.
- [RichBlockMap](/bots/api/types/richblockmap.md): A block with a map, corresponding to the custom HTML tag `<tg-map>`.
- [RichBlockButtons](/bots/api/types/richblockbuttons.md): A block containing a list of buttons that are shown in one row, corresponding to the custom HTML tag `<tg-button-row>`.
- [RichBlockAnimation](/bots/api/types/richblockanimation.md): A block with an animation, corresponding to the HTML tag `<video>`.
- [RichBlockAudio](/bots/api/types/richblockaudio.md): A block with a music file, corresponding to the HTML tag `<audio>`.
- [RichBlockDocument](/bots/api/types/richblockdocument.md): A block with a general file, corresponding to the custom HTML tag `<tg-document>`.
- [RichBlockPhoto](/bots/api/types/richblockphoto.md): A block with a photo, corresponding to the HTML tag `<img>`.
- [RichBlockVideo](/bots/api/types/richblockvideo.md): A block with a video, corresponding to the HTML tag `<video>`.
- [RichBlockVoiceNote](/bots/api/types/richblockvoicenote.md): A block with a voice note, corresponding to the HTML tag `<audio>`.
- [RichBlockThinking](/bots/api/types/richblockthinking.md): A block with a "Thinking..." placeholder, corresponding to the custom HTML tag `<tg-thinking>`.
- [InputRichBlockListItem](/bots/api/types/inputrichblocklistitem.md): An item of a list to be sent.
- [InputRichBlock](/bots/api/types/inputrichblock.md): a block in a rich formatted message to be sent.
- [InputRichBlockParagraph](/bots/api/types/inputrichblockparagraph.md): A text paragraph, corresponding to the HTML tag `<p>`.
- [InputRichBlockSectionHeading](/bots/api/types/inputrichblocksectionheading.md): A section heading, corresponding to the HTML tags `<h1>`, `<h2>`, `<h3>`, `<h4>`, `<h5>`, or `<h6>`.
- [InputRichBlockPreformatted](/bots/api/types/inputrichblockpreformatted.md): A preformatted text block, corresponding to the nested HTML tags `<pre>` and `<code>`.
- [InputRichBlockFooter](/bots/api/types/inputrichblockfooter.md): A footer, corresponding to the HTML tag `<footer>`.
- [InputRichBlockDivider](/bots/api/types/inputrichblockdivider.md): A divider, corresponding to the HTML tag `<hr/>`.
- [InputRichBlockMathematicalExpression](/bots/api/types/inputrichblockmathematicalexpression.md): A block with a mathematical expression in LaTeX format, corresponding to the custom HTML tag `<tg-math-block>`.
- [InputRichBlockAnchor](/bots/api/types/inputrichblockanchor.md): A block with an anchor, corresponding to the HTML tag `<a>` with the attribute `name`.
- [InputRichBlockList](/bots/api/types/inputrichblocklist.md): A list of blocks, corresponding to the HTML tag `<ul>` or `<ol>` with multiple nested tags `<li>`.
- [InputRichBlockBlockQuotation](/bots/api/types/inputrichblockblockquotation.md): A block quotation, corresponding to the HTML tag `<blockquote>`.
- [InputRichBlockExpandableBlockQuotation](/bots/api/types/inputrichblockexpandableblockquotation.md): A block quotation, corresponding to the HTML tag `<blockquote>` with the custom attribute `"expandable"`.
- [InputRichBlockPullQuotation](/bots/api/types/inputrichblockpullquotation.md): A quotation with centered text, loosely corresponding to the HTML tag `<aside>`.
- [InputRichBlockCollage](/bots/api/types/inputrichblockcollage.md): A collage, corresponding to the custom HTML tag `<tg-collage>`.
- [InputRichBlockSlideshow](/bots/api/types/inputrichblockslideshow.md): A slideshow, corresponding to the custom HTML tag `<tg-slideshow>`.
- [InputRichBlockTable](/bots/api/types/inputrichblocktable.md): A table, corresponding to the HTML tag `<table>`.
- [InputRichBlockDetails](/bots/api/types/inputrichblockdetails.md): An expandable block for details disclosure, corresponding to the HTML tag `<details>`.
- [InputRichBlockMap](/bots/api/types/inputrichblockmap.md): A block with a map, corresponding to the custom HTML tag `<tg-map>`.
- [InputRichBlockButtons](/bots/api/types/inputrichblockbuttons.md): A block containing a list of buttons that are shown in one row, corresponding to the custom HTML tag `<tg-button-row>`.
- [InputRichBlockAnimation](/bots/api/types/inputrichblockanimation.md): A block with an animation, corresponding to the HTML tag `<video>`.
- [InputRichBlockAudio](/bots/api/types/inputrichblockaudio.md): A block with a music file, corresponding to the HTML tag `<audio>`.
- [InputRichBlockDocument](/bots/api/types/inputrichblockdocument.md): A block with a general file, corresponding to the custom HTML tag `<tg-document>`.
- [InputRichBlockPhoto](/bots/api/types/inputrichblockphoto.md): A block with a photo, corresponding to the HTML tag `<img>`.
- [InputRichBlockVideo](/bots/api/types/inputrichblockvideo.md): A block with a video, corresponding to the HTML tag `<video>`.
- [InputRichBlockVoiceNote](/bots/api/types/inputrichblockvoicenote.md): A block with a voice note, corresponding to the HTML tag `<audio>`.
- [InputRichBlockThinking](/bots/api/types/inputrichblockthinking.md): A block with a "Thinking..." placeholder, corresponding to the custom HTML tag `<tg-thinking>`.
