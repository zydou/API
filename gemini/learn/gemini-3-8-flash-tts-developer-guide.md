> ## AI Agent Context
> - Full documentation index: https://aistudio.google.com/llms.txt
> - Gemini Docs MCP server (consistent live info): https://gemini-api-docs-mcp.dev
> - Coding agent skills & setup guide: https://aistudio.google.com/docs/coding-agents.md
> - Step-by-step agent setup instructions: https://aistudio.google.com/docs/agent-setup-prompt.md

# Gemini 3.8 Flash TTS: Developer Guide

Try the Speech Playground — Test Gemini 3.8 Flash TTS with your own prompts and tags interactively. — [Open playground](/generate-speech?model=gemini-3.8-flash-tts)

### At a glance {#at-a-glance}

* 2 new models (Flash TTS & Flash-Lite TTS)
* Voice Design & 30-second replication
* Discrete vocal burst `<tags>`
* Two-speaker scenes & |backchanneling|
* 130 supported languages

### Models {#models}

* `gemini-3.8-flash-tts` (`gemini-3.8-flash-tts`) - Best for studio-grade nuance, voice design, 2-speaker scenes with backchanneling, and long-form narrative stability.
* `gemini-3.8-flash-lite-tts` (`gemini-3.8-flash-lite-tts`) - High-throughput drop-in replacement for gemini-3.1-flash-tts-preview. Optimized for speed, cost, and voice agents.

Related resources

[Speech Generation Guide](/docs/speech-generation) — Full REST, JS, and Python API reference

[Voice Design Guide](/docs/voice-design) — Describe and synthesize reusable custom voices

[Voice Replication Guide](/docs/voice-replication) — 30-second reference clip voice replication

[TTS Colab](https://colab.research.google.com/github/google-gemini/cookbook/blob/main/quickstarts/Get_started_TTS.ipynb) — Cookbook on getting started with TTS

**Gemini 3.8 Flash TTS** (`gemini-3.8-flash-tts`) and **Gemini 3.8 Flash-Lite TTS** (`gemini-3.8-flash-lite-tts`) are our newest text-to-speech models in the Gemini API. They let you design custom voices from text descriptions, direct line-by-line acting delivery, and stage realistic two-speaker conversations with overlapping reactions. We’ve also added support for voice replication, expanded our library of voices from 30 to 2,000+, and you can now prompt for realistic conversational texture like laughs, coughs and sighs.

In this guide, we'll look at how the new models work, what changed from `gemini-3.1-flash-tts-preview`, and share plenty of prompt examples showing how to steer voices, emotions, and timing.

## Our new TTS models explained {#our-new-tts-models-explained}

Both models use the exact same API structure and prompting format, so you can swap between them just by changing the model string.

* **gemini-3.8-flash-tts - for creative & studio work:** Built for studio-grade voice quality and expressive acting across **130 languages**. It ranks #1 overall on [Hume AI's Voice Design Benchmark](https://www.hume.ai/rw-voice-eq) (71.4) and leads in regional accent modeling. Use this model for nuanced emotional acting, custom voice design, regional or minority dialects, two-speaker scenes with backchanneling, or long-form audio generation that holds a steady voice.

* **gemini-3.8-flash-lite-tts - fast & cost-efficient:** Our high-throughput workhorse across **101 languages**, and our recommended drop-in upgrade from `gemini-3.1-flash-tts-preview`. It ranks #2 on Hume AI's Overall Quality Index, right behind Flash TTS, while running at a lower cost. Use it for real-time voice agents, customer support bots, read-aloud features, and high-volume dubbing.


> **Info: Rule of Thumb**
> 
> As a general rule, use Gemini 3.8 Flash-Lite TTS as your default drop-in replacement for gemini-3.1-flash-tts-preview. Switch to Gemini 3.8 Flash TTS whenever your application demands studio-grade acting nuance, multi-speaker dialogue with backchanneling, dialect acting, or long-form narrative stability.

## Separating the script from the direction {#separating-the-script-from-the-direction}

If you used `gemini-3.1-flash-tts-preview`, you might be used to writing long "Audio Profile" and "Director's Notes" blocks right above your transcript. While flexible, putting instructions and dialogue in the same string had a downside: if a prompt was slightly ambiguous, the model might accidentally read your stage directions out loud (*"Say cheerfully: Hello!"*), or the voice would slowly drift over longer passages.

In Gemini 3.8 TTS, the text field is treated strictly as a verbatim transcript. Anything you put in text will be spoken aloud - except for inline vocal tags in `<angle brackets>` and backchannels in `|pipes|`.

Instead of stuffing everything into the transcript, you split your prompt into three clean parts:

1. **Cast (voice):** Who is speaking. You can pick from 30 studio voices (like Puck, Kore, or Algenib), search 2,000+ regional voices in our Extended Voice Library, replicate a voice from a 30-second clip, or generate a brand-new voice from a text prompt using **Voice Design**.
2. **Direct (`speech_metadata.style`):** How the line is delivered. You pass emotions, pacing, and tone in a separate style field attached to each turn (for example, "whispered urgently" or "bored and monotone").
3. **Speech and punctuation (text):** What they say, plus point-in-time non-verbal sounds placed right where they happen using angle brackets, like `<sigh>`, `<laugh>`, `<breath>`, or `<short pause>`.

## Designing voices from scratch {#designing-voices-from-scratch}

Instead of re-sending a long character description on every API call, **Voice Design** (`POST /v1beta/voices` with `type="prompted"`) lets you describe a voice in plain English and save it as a reusable `voice_...` ID in your project.

When prompting a new voice, focus on **who the speaker is** (age, vocal timbre, pitch, regional accent, and baseline cadence) rather than temporary emotions. Here are a few examples of voice design prompts and sample lines that bring them to life:

**Villainess - Voice design prompt:** "Bored aristocratic villainess, crisp cut-glass diction, icy low register, drawling"

Charming little rebellion you've organized, truly. `<sigh>` Do wipe your boots before you bleed all over my parquet floor.

[Villainess](https://www.gstatic.com/cloud-cms/01046d0b1f23848e0221895e36de51be.mp3)

**Auctioneer - Voice design prompt:** "A veteran Kentucky country auctioneer in his mid-50s. Agile, resonant country-twang baritone with lightning-fast rhythmic articulation, elastic pitch bounces, and booming diaphragm projection."

`<breath>` Well I got two-fifty, now three, gimme three-twenty-five, three-twenty-five in the back, do I hear three-fifty - `<short pause>` SOLD to the gentleman in the straw hat!

[Auctioneer](https://www.gstatic.com/cloud-cms/eed14ed303d4faf86d1ab2f40a6a48b5.mp3)

**Flight control - Voice design prompt:** "A veteran 1969 Houston NASA Flight Director in his early 40s. Crisp, steely Texas-midwestern baritone with tight headset-mic midrange focus, clipped technical precision, and unshakeable calm under extreme pressure."

`<breath>` All flight controllers, this is Flight. Listen up. `<short pause>` Guidance, we are thirty seconds to powered descent ignition. Retro, you are GO. FIDO, you are GO. `<short pause>` Eagle, Houston - you are GO for landing, over.

[Flight Director](https://www.gstatic.com/cloud-cms/484695e3b571694082f8c45252304cdb.mp3)

**1938 Newsreel announcer - Voice design prompt:** "A 1930s Mid-Atlantic newsreel commentator. Brassy, forward-placed theatrical tenor with crisp trilled r's, punchy staccato phrasing, and vintage ribbon-microphone midrange projection."

“FLASH! `<short pause>` From the clouds above the Empire State to the glittering harbors of Monte Carlo - `<breath>` the streamlined age of tomorrow has ARRIVED!”

[1930s Newsreel](https://www.gstatic.com/cloud-cms/d6af9e8255591876a6cfdcf0bffefcd7.mp3)

> **Info: Need a specific accent right away?**
> 
> Before designing a voice from scratch, we recommend you browse or filter the **Extended Voice Library** (`client.voices.list()`), which includes over 2,000 ready-made voices across regional varieties like Mexican Spanish, Brazilian Portuguese, Egyptian Arabic, and Scots English.

Generally, we recommend to first test your transcript with an empty style. Most requests need no direction at all, as Gemini 3.8 TTS reads punctuation, context, and the voice's own character. When more intense emotion and variation is required, combining `speech_metadata.style` with inline `<tags>` will completely change the performance.

Let's take the Algenib prebuilt voice (a slightly gravelly male voice) and give it the exact same line of text, changing only the style field and inline tags:

**Baseline - Style:** *(empty)*

“I just opened the envelope, and I don't think you're going to believe what's inside.”

[Baseline (empty style)](https://www.gstatic.com/cloud-cms/02a5819cee473e45c963dbef401e6ad7.mp3)

By setting `speech_metadata.style`, the model adjusts pitch, energy, and inflection across the whole sentence:

**Ecstatic - Style:** "Ecstatic, breathless disbelief, joyful vocal smile"

`<gasp>` I just opened the envelope, and `<laugh>` I don't think you're going to believe what's inside!

[Ecstatic](https://www.gstatic.com/cloud-cms/c268607341de16db2b34854cc04bb8f0.mp3)

**Panicked - Style:** "Panicked, paranoid whisper, speaking rapidly"

`<breath>` I just opened the envelope, `<pause>` and I don't think you're going to believe what's inside

[Panicked](https://www.gstatic.com/cloud-cms/06b904fc0018df97d8506fc4fe8cca42.mp3)

**Defeated - Style:** "Utterly defeated, flat monotone, zero energy"

`<sigh>` I just opened the envelope, `<groan>` and I don't think you're going to believe what's inside.

[Defeated](https://www.gstatic.com/cloud-cms/1b1c19f709270a9fc18aa24a3156e28d.mp3)

**Terrified - Style:** "Terrified, trembling voice, backing away in fear"

`<gasp>` I just opened the envelope, `<whimper>` and I don't think you're going to believe what's inside.

[Terrified](https://www.gstatic.com/cloud-cms/1c0885201f5ebe0a483c6fc224c16f11.mp3)

## Switching tones mid-scene with multi-part turns {#switching-tones-mid-scene-with-multi-part-turns}

Because `speech_metadata` is attached per part in your input list, you can shift the delivery mid-sentence - for example, going from a quiet whisper to a loud shout and back to regular volume - by splitting the line into three consecutive parts for the same speaker:

### Multi-part tone transition {#multi-part-tone-transition}

**Part 1:** *“hushed, reverent wildlife documentary whisper”*
"We must stay completely motionless... `<breath>` The lion is less than four feet away..."

**Part 2:** *“loud, panicked shout at max volume”*
"`<gasp>` HE'S COMING RIGHT AT US! `<argh>` GET IN THE CAR!!!!"

**Part 3:** *“out of breath, slightly in shock”*
`<pant>` As we observe from the safety of our vehicle... `<throat-clearing>` nature reclaims its territory.

Wildlife documentary tone shift demo

[Part 1: The Lion](https://www.gstatic.com/cloud-cms/4896955334ec2f867c813dd6ea1e92cc.mp3)

[Part 2: The Charge](https://www.gstatic.com/cloud-cms/42af33e4955fbb3ed2ad31f68dd83401.mp3)

[Part 3: The Escape](https://www.gstatic.com/cloud-cms/db1b15fc8d20c59d5c2cc000d14e665b.mp3)

## Adding human texture with vocal bursts, pauses, and pronunciation {#adding-human-texture-with-vocal-bursts-pauses-and-pronunciation}

Inline angle-bracket tags (`<...>`) trigger non-verbal sounds at the exact word position where you place them. Unlike style (which shapes the whole turn), inline tags happen once and finish.

### Common `<tags>` to try in your scripts {#common-tags-to-try-in-your-scripts}

* **Breathing:** `<breath>`, `<heavy breath>`, `<exhales>`, `<pant>`, `<sigh>`
* **Laughter:** `<laugh>`, `<chuckle>`, `<giggle>`, `<snicker>`, `<cackle>`
* **Reactions:** `<gasp>`, `<cough>`, `<sneeze>`, `<throat-clearing>`, `<snort>`
* **Sounds:** `<sob>`, `<cry>`, `<whimper>`, `<groan>`, `<yawn>`
* **Pauses:** `<short pause>`, `<long pause>`, `<tsk>`, `<argh>`

Here is how inline tags, CAPS, punctuation (`...`), and `/IPA/` work together in real scripts:

**ASMR - Style:** "ASMR, quietly whispered"

Today we will unbox our brand new Gemini launch `<breath>` Let’s take a look together, shall we?

[ASMR Whisper](https://www.gstatic.com/cloud-cms/8f0fde732acb7717e1af5da76c3c6b19.mp3)

**Comedic recovery - Style:** "Composed, formal news anchor trying not to laugh"

And in local news, the mayor's prize-winning pig has officially been named... `<snicker>` excuse me, `<throat-clearing><hehe>` ...has been named Chris… P… Bacon. `<chuckle>` I'm sorry, `<laugh>` let's go to weather.

[News Anchor Slip-up](https://www.gstatic.com/cloud-cms/81e60180174e8bdad1b7d07e374b5974.mp3)

**Custom pronunciation with** **International Phonetic Alphabet**

If a script includes a tricky proper noun, fantasy name, or technical acronym, replace or follow the word with its International Phonetic Alphabet spelling inside /slashes/:

Let me introduce you to my colleagues /niːv/ and /ʃɪˈvɔːn/.

[IPA Pronunciation](https://www.gstatic.com/cloud-cms/f93696297a58138709581f58f52a2cc6.mp3)

> **Info: Language rule for inline tags**
> 
> Even when generating speech in non-English languages like Spanish, Japanese, or Hindi, always keep inline tags like `<laugh>` or `<sigh>` in English.

## Two-speaker dialogue & pipe backchanneling {#two-speaker-dialogue-pipe-backchanneling}

With `gemini-3.8-flash-tts`, you can stage a two-speaker scene in a single API call using `generation_config.speech_config.speakers`. Both voices stay distinct, react to each other's pacing, and hand off turns naturally.

For more engaging and realistic audio, you can add **listener backchannels** without chopping a sentence into tiny turns. When you wrap 1–3 words in pipes (`|mhm|`, `|oh really?|`, `|wait|`, `|yeah|`) inside Speaker A's transcript, **Speaker B voices that reaction simultaneously in the background** while Speaker A keeps talking.

### Example scene: "The Heist" {#example-scene-the-heist}

**Turn 1: Maya** (Voice: `Aoede` · *“conspiratorial, storytelling podcast host”*)
"So the security guards check the gallery at midnight |uh-huh| and the painting is still hanging right there on the wall."

**Turn 2: Liam** (Voice: `Puck` · *“curious, leaning in”*)
"Wait, so the motion alarm never went off? |not once| Then how did they get it out of the building?"

**Turn 3: Maya** (Voice: `Aoede` · *“amused, building up to the reveal”*)
"`<chuckle>` They didn't sneak it out at night. |wait, what?| They put on maintenance jumpsuits at nine AM |no way| and carried it right out the front door."

Two-speaker dialogue: The Heist

Two-speaker conversational scene featuring natural turn-taking, overlapping laughs, and listener backchanneling in pipes.

[The Heist (Maya & Liam)](https://www.gstatic.com/cloud-cms/3c758564dac404fa44835b6e02d9c1ff.mp3)

You can even use multiple pipe blocks in a single line to make two speakers talk over each other or count down in unison:

"Okay, on three |ready| one, two, three - |happy birthday!| happy birthday!"

Overlapping backchanneling: 'Happy Birthday!'

Two speakers overlapping and counting down in unison using multiple pipe blocks.

[Happy Birthday Unison](https://www.gstatic.com/cloud-cms/b316d5004e190d1e985914604ae2e629.mp3)

## Start building {#start-building}

Ready to try these voices in your own app? You can design custom voices and test multi-speaker scripts interactively in the [Google AI Studio Speech Playground](/generate-speech?model=gemini-3.8-flash-tts), or head over to the [Speech Generation Developer Guide](/docs/speech-generation) for full code examples, along with dedicated guides for [Voice Design](/docs/voice-design) and [Voice Replication](/docs/voice-replication). If you're upgrading an existing app from `gemini-3.1-flash-tts-preview`, check out the [migration guide](/docs/speech-generation#migration) for step-by-step instructions on updating your requests:

Start directing speech with Gemini 3.8 — Design custom voices, mix inline tags, or generate realistic two-speaker conversations in Google AI Studio. — [Open Speech Playground](/generate-speech?model=gemini-3.8-flash-tts)

