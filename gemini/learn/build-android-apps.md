> ## AI Agent Context
> - Full documentation index: https://aistudio.google.com/llms.txt
> - Gemini Docs MCP server (consistent live info): https://gemini-api-docs-mcp.dev
> - Coding agent skills & setup guide: https://aistudio.google.com/docs/coding-agents.md
> - Step-by-step agent setup instructions: https://aistudio.google.com/docs/agent-setup-prompt.md

# How to build Android apps with Firebase in minutes

Turn an idea into an app — Go from prompt to your home screen in minutes. — [Open Build](/apps?features=build_android_app)

### What you need {#what-you-need}

* A Google Account
* An app idea to try

Related resources

[Android apps in AI Studio](/docs/aistudio-android) — Setup, Firebase, and Google Play docs

[Personal library apps on Google Play](https://support.google.com/googleplay/android-developer/answer/18765789) — Eligibility, setup, and update FAQs

[Firebase Blog](https://firebase.blog/posts/2026/11/full-stack-android-apps-ai-studio-integration) — Protected Gemini calls with App Check

[Sync apps with GitHub](/learn/sync-your-ai-studio-apps-with-github) — Push and pull code to GitHub

Everyone has an idea for a personal Android app, but getting from idea to an actual working app in your pocket is the hard part. Until recently, getting a custom app onto your own phone meant installing Android Studio, configuring Gradle, installing over a USB cable, or paying a $25 developer registration fee.

Not anymore, we have made a ton of changes so that you can now go from prompt to full stack Android app on your own phone in minutes using [Google AI Studio](/apps?features=build_android_app). Describe an Android app in your own words, have Gemini build it, test live voice and UI in your browser, connect Firebase, and install your app from your personal library on Google Play at no cost.

[Building, styling, and installing the Wayword travel phrasebook from Google AI Studio to an Android phone via Google Play](https://www.gstatic.com/cloud-cms/46578ac0ef861fcce772e8a0a3d7b826.mp4) — Build an app, test it in the browser, add Firebase & Gemini integrations, and install it directly to your phone with Google Play.

## Go from prompt to your phone in five steps {#go-from-prompt-to-your-phone-in-five-steps}

1. **Describe your Android app**

   Open [Build mode for Android](/apps?features=build_android_app) in AI Studio, select **Build an Android app**, and describe what you want your app to do in your own words. You can specify visual direction, layout structure, and interactions right in your opening prompt.

   [Open Build mode with the Wayword prompt →](/apps?features=build_android_app&prompt=Build%20a%20travel%20phrasebook%20called%20Wayword%2C%20always-light%20warm%20paper%20with%20a%20cobalt%20accent%20and%20serif%20headings.%20Center%20a%20spacious%20Tokyo%20flashcard%20with%20single-line%20script%2C%20phonetics%2C%20white-text%20Normal%20and%20Slow%20voice%20buttons%2C%20one%20city%20picker%20pill%20above%2C%20and%20a%20translator%20sheet.%20No%20chip%20rows%20or%20emoji.)

   ![Entering the Wayword travel phrasebook prompt in AI Studio with Build an Android app selected](https://www.gstatic.com/cloud-cms/576167d4fadbab74173066df7b7bb82b.webp)
2. **Build and preview in the Android emulator**

   ![AI Studio workspace showing generated Kotlin and Compose files on the left and Wayword running in the cloud Android emulator on the right](https://www.gstatic.com/cloud-cms/d6a2d619b2467d2c1b72d53466361ea6.webp)
3. **Connect sign-in, storage, and AI logic with Firebase**

   ![Zoomed-in view of the in-chat Enable Firebase setup card provisioning Cloud Firestore and Gemini integrations](https://www.gstatic.com/cloud-cms/b62a42b059146d5693b2aa924424fcf9.webp)
4. **Test in HD and refine with screenshots**

   Toggle **HD** on in the floating emulator toolbar to inspect typography and spacing with high quality resolution. Spot a layout detail you want to adjust? Click the camera button in the top-right preview bar to attach a live emulator screenshot directly into chat.

   ![Close-up of the cloud Android emulator with callout arrows pointing to HD stream on and the top-right Send screenshot to chat button](https://www.gstatic.com/cloud-cms/338cbed386848be1baf5bbaf2cca7fdc.webp)
5. **Publish and scan the Google Play QR code to install**

   Click **Publish** in the top-right toolbar and choose **Add your app to personal library**. Connect your personal Google Account (`@gmail.com`) with Google Play at no cost, scan the generated QR code with your Android phone to install from Google Play, and click **Update app** anytime you ship new changes.

   ![Zoomed-in view of the Publish drawer in AI Studio showing Add this app to your personal library on Google Play](https://www.gstatic.com/cloud-cms/ff671d79462e2ba0ec23af306cb2eca6.webp)

## What's new for Android apps in AI Studio {#what-s-new-for-android-apps-in-ai-studio}

### Install and update straight from Google Play {#install-and-update-straight-from-google-play}

Getting your own app onto your phone to test used to be the hardest mile of mobile development. Under **Publish**, AI Studio now gives you two Google Play distribution tracks with automatic app signing handled for you:

* **Personal library on Google Play (no registration fee):** Select **Add your app to personal library** and connect your personal Google Account (`@gmail.com`). AI Studio signs your build and generates a QR code that opens a private listing in [your personal library on Google Play](https://support.google.com/googleplay/android-developer/answer/18765789), with no USB cables, developer options, or $25 registration fee. When you make edits later, click **Update app** to deliver the update through Google Play.
* **Internal testing for up to 100 testers:** Ready to share with friends, family, or teammates? Select **Publish your app to internal testing** to connect a Google Play Console developer account ($25 one-time fee) and distribute signed Android App Bundles to up to 100 testers.

### Provision sign-in, cloud sync, and protected Gemini calls in chat {#provision-sign-in-cloud-sync-and-protected-gemini-calls-in-chat}

Mobile apps that use AI often hit a wall as soon as they need real data or model calls. Embedding a raw Gemini API key inside an Android APK exposes it to extraction, and standing up a custom backend server slows down small apps.

When you ask for accounts, saved data, or AI features, an in-chat card lets you click **Enable Firebase** on the free-of-cost Firebase Spark plan without leaving AI Studio:

* **Client-safe Gemini with Firebase AI Logic and App Check:** Call Gemini Live, speech, and vision models from your Android app without putting raw API keys in client code. AI Studio configures an App Check debug token automatically for browser and USB testing, and switches Google Play builds to release verification automatically.
* **One-tap Google Sign-In and Cloud Firestore:** AI Studio registers your app's signing certificate, wires Google Sign-In, and sets up Cloud Firestore with generated security rules so notes, photos, and collections sync across devices and work offline.

> **Info:**
> 
> **Google Play personal library:** Adding personal apps to Google Play is available at no cost for personal *@gmail.com* accounts in select countries and regions (in beta), with more regions rolling out soon.
> 
> [Read the Google Play personal library FAQs](https://support.google.com/googleplay/android-developer/answer/18765789) for eligibility and supported regions.

### Live HD emulator stream {#live-hd-emulator-stream}

Under the hood, AI Studio Build generates single-activity Kotlin and Jetpack Compose apps with Material 3 theming, grounded in the latest Android SDK documentation via the Android CLI. That grounding keeps Gradle dependencies aligned and avoids deprecated Compose APIs as you iterate across multiple turns.

The cloud emulator beside your chat is built for tight visual and audio feedback loops:

* **HD display and live browser audio:** Toggle **HD** on the floating emulator toolbar to check fonts and visual polish. Unmute emulator audio to test Gemini Live voice sessions and spoken narration in your browser.
* **Screenshot-to-agent visual fixes:** Spot an awkward margin or clipped card? Click the camera icon in the preview bar to attach a live emulator frame to your prompt so the agent can inspect and fix the UI, or ask for bundled Google Fonts in chat.

### Move between browser previews, phone hardware, and Android Studio {#move-between-browser-previews-phone-hardware-and-android-studio}

Use the browser emulator for fast layout, navigation, rotation, and audio iteration, then move to a physical phone as soon as you want real hardware sensors. Camera photo capture, Bluetooth, NFC, live GPS, and Google Play services like Google Sign-In and Google Maps run once your app is installed on an Android device via Google Play or over WebUSB using **Install**.

You own the generated project at every step.

Open the **Code** tab to inspect or edit files directly, download the full Gradle ZIP from the **Export** menu, or [sync your app with GitHub](/learn/sync-your-ai-studio-apps-with-github) to keep building in Android Studio.

## Start from a pre-filled Android prompt {#start-from-a-pre-filled-android-prompt}

Each link opens Build mode for Android with the prompt pre-filled so you can customize it or hit run right away.

[Wayword travel phrasebook](/apps?features=build_android_app&prompt=Build%20a%20travel%20phrasebook%20called%20Wayword%2C%20always-light%20warm%20paper%20with%20a%20cobalt%20accent%20and%20serif%20headings.%20Center%20a%20spacious%20Tokyo%20flashcard%20with%20single-line%20script%2C%20phonetics%2C%20white-text%20Normal%20and%20Slow%20voice%20buttons%2C%20one%20city%20picker%20pill%20above%2C%20and%20a%20translator%20sheet.%20No%20chip%20rows%20or%20emoji.) — Travel + voice — Flip through spoken city flashcards with single-line script, Normal and Slow voice playback, and a quick phrase translator sheet.

[Sunpath golden-hour planner](/apps?features=build_android_app&prompt=Build%20a%20golden-hour%20app%20called%20Sunpath%2C%20always-light%20sand%20with%20an%20amber%20accent.%20Draw%20a%20bold%20continuous%20amber%20sun%20arc%20from%20sunrise%20to%20sunset%20with%20the%20sun%20at%20golden%20hour%2C%20sunrise%20and%20sunset%20cards%20below%2C%20city%20picker%2C%20and%20photo-walk%20sheet.%20No%20emoji%20or%20floating%20buttons.) — Horizon + walks — Track the sun in your local area so you never miss the perfect golden-hour walk opportunity, city switching, and a suggested walk itinerary sheet.

[Walking voice brain-dump](/apps?features=build_android_app&prompt=Make%20a%20walking%20voice-note%20app.%20Let%20me%20hold%20one%20big%20button%20to%20ramble%20messy%20thoughts%20out%20loud%2C%20turn%20them%20into%20clean%20titled%20notes%20and%20next%20steps%2C%20and%20let%20me%20sign%20in%20so%20everything%20stays%20synced%20across%20my%20phones.) — Voice + sync — Hold one big button on a walk to ramble thoughts out loud, organize next steps, and keep notes synced across phones.

## Frequently asked questions {#faq}

**Does it cost anything to install my Android app from Google Play?**

No. Adding personal apps to your personal library on Google Play is free-of-cost with a personal Google Account (`@gmail.com`) in [supported countries and regions](https://support.google.com/googleplay/android-developer/answer/18765789), with no $25 registration fee. Sharing with up to 100 testers through internal testing uses a standard Google Play Console developer account ($25 one-time fee).

**How are Gemini API calls protected inside my Android app?**

AI Studio configures Firebase AI Logic with Firebase App Check instead of embedding a raw API key in your app bundle. Browser previews and USB installs use a managed debug token automatically, while Google Play builds verify requests from your app without a custom backend server.

**Do I need a credit card to set up Firebase in Google AI Studio?**

No. Provisioning Google Sign-In, Cloud Firestore, and Firebase AI Logic from chat runs on the free-of-cost Firebase Spark plan with no billing required. You can add sign-in, synced cloud storage, and Gemini calls before attaching a payment method.

**Where do I find my app in Google Play after scanning the QR code?**

Scanning the QR code opens your private app listing in the Google Play Store. To find it again later on your Android phone, open Google Play, tap your profile picture, and select **Manage apps and device** > **Your personal library**. See the [personal library apps on Google Play](https://support.google.com/googleplay/android-developer/answer/18765789) Help Center FAQs for eligibility and troubleshooting details.

**Can I export my Android app code to GitHub or Android Studio?**

Yes. AI Studio generates a standard Kotlin and Jetpack Compose project that you own completely. Open the **Code** view and select **Download as .zip file** from the **Export** menu, or [sync your app with GitHub](/learn/sync-your-ai-studio-apps-with-github) to keep building in Android Studio.

Put your next app idea on your home screen — Create a custom Android app with Gemini and Firebase, then scan a QR code to install it from Google Play. — [Start building](/apps?features=build_android_app)

