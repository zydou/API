> ## AI Agent Context
> - Full documentation index: https://aistudio.google.com/llms.txt
> - Gemini Docs MCP server (consistent live info): https://gemini-api-docs-mcp.dev
> - Coding agent skills & setup guide: https://aistudio.google.com/docs/coding-agents.md
> - Step-by-step agent setup instructions: https://aistudio.google.com/docs/agent-setup-prompt.md

# XR Blocks in AI Studio: Turn Ideas into Extended Reality (XR) with Gemini

Try XR Blocks in AI Studio — Vibe-code interactive 3D and Android XR apps with Gemini and test them immediately in the built-in WebXR simulator. — [Open AI Studio](/apps?features=build_xr_blocks_app)

### At a glance {#at-a-glance}

* Zero-install WebXR in Chrome
* Built-in desktop WebXR simulator
* Android XR headsets & wired glasses
* Three.js + Rapier 3D + LiteRT.js
* 3D Holograms skill (Paid API key)

### Core capabilities {#core-capabilities}

* **World Mesh & Physics**: Real-world tabletop and wall collisions powered by Rapier 3D and depth sensing.
* **Hand Tracking & Pinch**: Natural hand rays, pinch gestures, and direct hand-to-object physical impulses.
* **3D Holograms Skill**: Generate 360-degree turntable holograms from text prompts or 2D photos.

Related resources

[XR Blocks Documentation](https://xrblocks.github.io/) — SDK docs & interactive WebXR samples

[XR Blocks GitHub](https://github.com/google/xrblocks) — Open-source WebXR & LiteRT.js framework

[Vibe Coding XR Research](https://research.google/blog/vibe-coding-xr-accelerating-ai-xr-prototyping-with-xr-blocks-and-gemini/) — Google Research blog & paper (AS3, 034, 045)

[Android XR Developer Portal](https://d.android.com/xr) — Build spatial experiences for Android XR

Building for extended reality (XR) has traditionally meant wiring together heavy 3D game engines, low-level perception pipelines, and device-specific SDKs before you can even test a simple hand-pinch interaction. Earlier this year, we introduced [Vibe Coding XR](https://research.google/blog/vibe-coding-xr-accelerating-ai-xr-prototyping-with-xr-blocks-and-gemini/) to demonstrate how large language models can translate natural language directly into interactive spatial experiences in one shot.

Today, coinciding with the launch of XREAL [AURA](https://www.xreal.com/us/aura), we are bringing the [Auggie-award-winning](https://www.awexr.com/blog/auggie-Award-Winners-at-AWE-USA-2026) framework, [XR Blocks](https://xrblocks.github.io/), into **Google AI Studio Build**. Powered by Gemini, you can now vibe-code complete, physics-aware WebXR applications from a single prompt, either directly in the Chrome browser on your wired XR glasses or XR headset powered by Android XR (such as XREAL [AURA](https://www.xreal.com/us/aura) and Samsung [Galaxy XR](https://www.samsung.com/us/xr/galaxy-xr/galaxy-xr/)), or right from your computer using XR Blocks’s built-in desktop simulator.

> **Info:**
> 
> **Zero-Install, share instantly:** Because the entire workflow runs in Chrome over WebXR, you can iterate from natural language prompt to live hand tracking, real-world depth mesh collisions, hand gestures, and spatial UI within AI Studio, share your apps via links, and publish directly through AI Studio.

In this guide, we explore how the XR Blocks framework in Google AI Studio works, share best practices for structuring spatial prompts, and walk through live, remixable XR applications - complete with the exact prompts and spatial interaction patterns used to create them.

## Select the XR Blocks framework in AI Studio Build {#select-the-xr-blocks-framework-in-ai-studio-build}

You can start building in Google AI Studio [here](/apps?features=build_xr_blocks_app) by selecting the **“Build an XR Blocks app”** chip, or by choosing the **XR Blocks** framework in the Settings. Then, your workspace is automatically pre-configured with the latest XR Blocks SDK, spatial UI and hologram skills, and Android XR-compatible ergonomic defaults. In **Settings**, you can seamlessly swap among Gemini models depending on the complexity of your 3D world.

[https://www.youtube.com/watch?v=ZzmWNUtVHB8](https://www.youtube.com/watch?v=ZzmWNUtVHB8)

## Structuring an XR prompt: Stage, Interact, and Feedback {#structuring-an-xr-prompt-stage-interact-and-feedback}

Unlike a flat 2D web app, an XR experience lives inside the user's physical room and responds to 6DoF head movement, hand rays, and real-world surfaces. In Google AI Studio, the XR Blocks engine manages the [WebXR](https://immersiveweb.dev/) session lifecycle, [three.js](https://threejs.org/) rendering loop, [Rapier 3D physics](https://threejs.org/docs/#RapierPhysics), and [LiteRT.js](https://ai.google.dev/edge/litert/web) on-device machine learning libraries behind the scenes.

To get the most reliable results, split your spatial prompt into three clean parts:

1. **Set the XR app’s scene and goal.** Define what exists in the room and where it spawns. For example: *“Build a tabletop domino toy”*.
2. **Specify interactions and controls.** Detail how hand rays, gestures, and virtual objects interface with the world. For example: *“Spatial Dominoes lets the user place upright dominoes on sensed room surfaces with the hand ray. Each ray click creates one physics domino at the mesh hit. The domino starts stable and upright, then responds naturally when the user's hand collides with it.”*
3. **Design spatial UIs and user journeys.** Describe the floating spatial interfaces that guide the user, and how the user interaction works. For example: *“Start with no dominoes and no placement previews. A ray click on a valid horizontal world-mesh surface places one domino with its base near the ray hit. Direct contact from either user hand must apply a physics impulse that moves and can topple the domino.”*

## Stage, Interact, and Feedback {#stage-interact-and-feedback}

Structure your spatial prompts into three modular layers so Gemini wires up scene geometry, physics collisions, and floating spatial UI cleanly.

[Set the Scene & Goal](/apps?features=build_xr_blocks_app) — Part 01 • Stage — Define what exists in the physical room and where it spawns (e.g., on sensed tabletops, vertical walls, or floating at eye level).

[Describe Spatial Mechanics](/apps?features=build_xr_blocks_app) — Part 02 • Interact — Detail how hand rays, pinches, two-hand bimanual scaling, or direct hand collisions apply physical forces to virtual objects.

[Design Spatial UI & HUDs](/apps?features=build_xr_blocks_app) — Part 03 • Feedback — Specify the floating spatial cards, exploded layer callouts, chemical equations, live scoreboards, and reset controls.

Additionally, you may describe the floating heads-up display (HUD) or educational card that guides the user, such as live counters, chemical equations, probability badges, and reset controls. You may feel inspired by trying out our example prompts in [Vibe Coding XR](https://research.google/blog/vibe-coding-xr-accelerating-ai-xr-prototyping-with-xr-blocks-and-gemini/) and GenXR-Bench.

## Vibe-coded XR apps you can try and remix today {#vibe-coded-xr-apps-you-can-try-and-remix-today}

Every application below was generated in Google AI Studio using the XR Blocks framework. Click **Launch** or **Remix** on any card to test it immediately in your desktop browser (WASD to move, mouse to aim and right click to look around) or open the link in Chrome on an Android XR device and pinch **“Enter XR”**.

[Spatial Dominoes](https://ai.studio/apps/b112dea2-35ef-4539-b8a6-4dbd90fe9a8a?showPreview=true&showAssistant=true) — Prompted with the three-part Stage/Interact/Feedback structure and styled with Google colors. On an Android XR device, users pinch with their hands to place upright dominoes across sensed tables and floors, then physically push the first domino to trigger a chain reaction.

[Wall Dart Game](https://ai.studio/apps/e3f37783-475b-4853-8ec8-a665fcc484f1?showPreview=true&showAssistant=true) — Prompted with: “Wall Darts lets the user place a dartboard on a sensed wall and throw virtual darts with natural hand velocity. Pinching creates and holds a dart. Opening the hand releases it. Board hits stick and increase the score. Replay clears the darts and scores without moving the board.”

[XR Chemistry Lab](https://ai.studio/apps/32eb40d6-42c9-4acf-9368-eb4ee0b6a9e5?showPreview=true&showAssistant=true) — Conduct combustion and condensation experiments safely on your desk without physical lab hazards. Users pinch to ignite methane, hold a cold dry beaker over the flame to observe water-droplet condensation, and inspect balanced chemical equations. See full prompt AS3 in our Vibe Coding XR paper.

[Solar systems](https://ai.studio/apps/9051dd91-9404-4851-9693-59d5269e7e18?showPreview=true&showAssistant=true) — A simple prompt like “teach me about solar systems in 3D” yielded an interactive visualization for immersive education.

[Voxel Garden](https://ai.studio/apps/d9db43f1-8961-46c4-85a8-4b2ea62bd45e?showPreview=true&showAssistant=true) — Decorate your real office chairs, desks, and floors with procedural voxel flora. Aiming at any sensed room surface and pinching grows animated voxel sunflowers, roses, and grass accompanied by musical piano chords and buzzing voxel bees. See full prompt 045 in our Vibe Coding XR paper.

[Hologram Museum](https://ai.studio/apps/b528d1a4-65a4-4f92-bdec-e36936f5c281?showPreview=true&showAssistant=true) — We next present two examples of “holograms”, with technical details explained in the next section. This museum exhibit features two floating 3D holograms, Pharaoh’s Golden Mask inlaid with lapis lazuli and raised hieroglyphs, and an Imperial Dragon & Phoenix Vase.

**Prompt used to generate Hologram Museum in Google AI Studio**

```prompt
Build an interactive "Hologram Museum: Ancient Royal Treasury" spatial exhibit featuring two 360-degree holograms that visitors can switch between and inspect from all angles:

Exhibit 1  -  Pharaoh's Golden Mask: An ancient Egyptian golden pharaoh funerary mask and royal striped headdress inlaid with deep lapis lazuli, carnelian, and obsidian, with intricate raised hieroglyphs carved across the back of the mask.

Exhibit 2  -  Imperial Dragon & Phoenix Vase: An ornate Ming-dynasty cobalt-blue and white porcelain ceremonial vase adorned with a sculpted golden dragon coiling around the front and gilded bronze phoenix handles and royal seal inscriptions on the back.

Display the active 360-degree hologram floating in air, no other effect. Include a spatial Curator Plaque card on the left where visitors can switch between Exhibit 1 and Exhibit 2 and read historical notes about the front and rear craftsmanship of each artifact, alongside the 360-degree hologram control card on the right for adjusting chroma-key thresholds, despill, frame blending, and auto-spin.
```

[Hologram Memories](https://ai.studio/apps/73e6014f-f8f3-4fbc-a69b-80dad64b2192?showPreview=true&showAssistant=true) — Transforms two attached 2D images into floating 3D holograms hovering in mid-air inside your room, with a spatial control panel to toggle between memories and inspect them from every viewing angle. Prompted with: “Generate 360 hologram video from the attached two images. The holograms should hover in air, with no extra effects. Allow toggle/switch between two memories from the control panel.”

[Schrödinger's Cat](https://ai.studio/apps/186d2a5b-fee2-4ce6-a304-c02fed3f6df0?showPreview=true&showAssistant=true) — Visualizes quantum superposition and wave-function collapse on your tabletop. Before opening the chamber, a translucent dual-state probability cloud shimmers inside; pinching to open collapses the state with live probability readout cards. See full prompt 034 in our Vibe Coding XR paper.

## Holograms skill in XR Blocks {#holograms-skill-in-xr-blocks}

In the XR Blocks framework, you can generate 3D Holograms (360-degree turntable holographic assets) directly from an input text prompt or attached reference image for high-fidelity spatial viewing from any angle in mid-air. Simply prompt with `“Generate a 3D hologram for …”` or attach reference photos as shown in [Hologram Museum](https://ai.studio/apps/b528d1a4-65a4-4f92-bdec-e36936f5c281) and [Hologram Memories](https://ai.studio/apps/73e6014f-f8f3-4fbc-a69b-80dad64b2192) above.

> **Info:**
> 
> **Model & API Key Note:** The 3D Holograms skill orchestrates image and video generation models under the hood, which requires linking a Paid Gemini API Key in Google AI Studio.

[3D Holograms skill in XR Blocks generating 360-degree turntable holographic assets in Google AI Studio](https://www.gstatic.com/cloud-cms/1b4edc2537ba96af0b1c392a9be5a109.mp4) — Generating and inspecting 360-degree 3D holograms in mid-air with the Holograms skill in XR Blocks.

## Ready to turn your ideas into Extended Reality? {#ready-to-turn-your-ideas-into-extended-reality}

You can start vibe-coding your own WebXR experiences today in [Google AI Studio](/apps?features=build_xr_blocks_app), remix any of the eight featured apps above, or explore the open-source [XR Blocks GitHub repository](https://github.com/google/xrblocks), [interactive sample gallery](https://xrblocks.github.io/docs/samples/), and [Android XR developer docs](https://d.android.com/xr) for deeper dives into on-device LiteRT.js perception, depth sensing, and Android XR development.

Try XR Blocks in AI Studio — Vibe-code interactive 3D and Android XR apps with Gemini 4 and test them immediately in the built-in WebXR simulator. — [Open AI Studio](/apps?features=build_xr_blocks_app)

