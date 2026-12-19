> ## AI Agent Context
> - Full documentation index: https://aistudio.google.com/llms.txt
> - Gemini Docs MCP server (consistent live info): https://gemini-api-docs-mcp.dev
> - Coding agent skills & setup guide: https://aistudio.google.com/docs/coding-agents.md
> - Step-by-step agent setup instructions: https://aistudio.google.com/docs/agent-setup-prompt.md

# Nano Banana 3: Developer guide

Try Nano Banana 3 — Test RGBA transparency, layers, 8K generation, and editing in Google AI Studio. — [Open AI Studio](/prompts/new_chat?model=gemini-nano-banana-3)

### Model {#model}

* `gemini-nano-banana-3` (`gemini-nano-banana-3`) - Unified image generation, editing, and promptable visual perception via the Interactions API (Paid Tier).

### What you need {#what-you-need}

* A Google AI Studio account
* Paid Tier Gemini API key
* `google-genai >= 3.8.0` SDK

Related resources

[Image generation docs](/docs/image-generation) — Full Python, JS, Go, Java, and REST reference

[Promptable visual perception](/learn/visual-perception-with-nano-banana-3) — Masks, metric depth, and 3D surface normals

[Nano Banana 3 Cookbook](https://colab.research.google.com/github/google-gemini/cookbook/blob/main/quickstarts/Get_Started_Nano_Banana.ipynb) — Runnable Colab notebook with 11 extra recipes

[Pricing and rate limits](/docs/pricing#gemini-nano-banana-3) — Token rates, per-image costs, and Batch savings

**Nano Banana 3** (`gemini-nano-banana-3`) is Google's image generation, editing, and visual perception model, available in [Google AI Studio](/prompts/new_chat?model=gemini-nano-banana-3) and the [Gemini Interactions API](/docs/interactions-overview) at exact price parity with Nano Banana 2.1.

Built around real RGBA transparency, pixel-registered layers, pixel-locked hard masks, and direct upscaling, Nano Banana 3 also adds editable layered SVG output and promptable dense 3D visual perception on the same endpoint. This guide covers every new capability across image generation, editing, and understanding with runnable Python and JavaScript snippets.

![Nano Banana 3 at a glance: native RGBA transparency, multi-layer generation, editable layered SVG, 8K macro detail, pixel-locked hard masks, and dense 3D visual perception](https://www.gstatic.com/cloud-cms/b169b5b17ac3d3de0a6e98e2eefd9683.webp)

## Pricing and specifications {#pricing-and-specifications}

Nano Banana 3 uses the exact same token rates as Nano Banana 2.1: `$1.50` per 1M input tokens, `$7.50` per 1M text and thinking output tokens, and `$30.00` per 1M image output tokens. Native `8K`, `task="upscale"`, and `task="svg_layering"` all use those same token rates.

<table>
<thead>
<tr>
<th>

Resolution

</th>
<th>

Dimensions (1:1 / 16:9)

</th>
<th>

Standard price

</th>
<th>

Batch API (-50%)

</th>
</tr>
</thead>
<tbody>
<tr>
<th>

**1K** (API default)

</th>
<th>

`1024×1024` / `1344×756`

</th>
<th>

`~$0.034`

</th>
<th>

`~$0.017`

</th>
</tr>
<tr>
<td>

**2K** (AI Studio default)

</td>
<td>

`2048×2048` / `2720×1530`

</td>
<td>

`~$0.050`

</td>
<td>

`~$0.025`

</td>
</tr>
<tr>
<td>

**4K**

</td>
<td>

`4096×4096` / `5440×3060`

</td>
<td>

`~$0.113`

</td>
<td>

`~$0.057`

</td>
</tr>
<tr>
<td>

**8K** (New)

</td>
<td>

`8192×8192` / `10880×6120`

</td>
<td>

`~$0.340`

</td>
<td>

`~$0.170`

</td>
</tr>
</tbody>
</table>

![Nano Banana 3 pricing and resolutions chart: 1K at ~$0.034, 2K at ~$0.050, 4K at ~$0.113, and new 8K at ~$0.340 per image with 50% off via the Batch API](https://www.gstatic.com/cloud-cms/75470a10dcceef849075a6827380b65b.webp)

* **Model ID:** `gemini-nano-banana-3` (Paid Tier only; see [pricing](/docs/pricing#gemini-nano-banana-3) and [rate limits](/docs/rate-limits#gemini-nano-banana-3)).
* **Thinking levels:** `"minimal"` for lowest latency, `"medium"` by default, and `"high"` for multi-layer layouts, hard masks, and dense visual perception.

> **Info: Save 50% with Batch API**
> 
> Route async product catalogs, bulk assets, sprite sheets, or offline labeling through the [Batch API](/docs/batch-api) to cut every per-image price in half.

## Quick setup {#quick-setup}

Install the latest SDK (`google-genai >= 3.8.0` or `@google/genai >= 3.8.0`) and pin `api_version="v1beta"` once on your client with a `300_000` ms timeout so heavy `8K`, multi-layer, and layered SVG requests complete reliably. New parameters (`background`, `mime_type="image/png"`, `"8K"`, `image_config.task`, and hard mask `annotations`) run on `v1beta`.

Python

```python
# pip install -U "google-genai>=3.8.0" pillow numpy
import base64
import os
from google import genai

client = genai.Client(
    api_key=os.environ["GEMINI_API_KEY"],
    http_options={"api_version": "v1beta", "timeout": 300_000},
)
```

JavaScript

```javascript
// npm install @google/genai@^3.8.0
import { GoogleGenAI } from "@google/genai";

const ai = new GoogleGenAI({
  apiKey: process.env.GEMINI_API_KEY,
  httpOptions: { apiVersion: "v1beta", timeout: 300_000 },
});
```

> **Info: Run every example interactively**
> 
> Execute these workflows plus 11 extra recipes in the [Nano Banana 3 Colab Cookbook](https://colab.research.google.com/github/google-gemini/cookbook/blob/main/quickstarts/Get_Started_Nano_Banana.ipynb).

## Part 1: Image generation {#part-1-image-generation}

### Native transparency (4-channel RGBA PNG) {#native-transparency}

Pass `"background": "transparent"` and `"mime_type": "image/png"` inside `response_format` to generate a true **4-channel RGBA PNG** directly. You get crisp silhouettes with no post-hoc background remover and no painted checkerboard artifacts.

Python

```python
compass = client.interactions.create(
    model="gemini-nano-banana-3",
    input=(
        "A brass steampunk compass game icon with crisp silhouette edges, "
        "zero white outline, zero outer glow, and zero drop shadow."
    ),
    response_format={
        "type": "image",
        "background": "transparent",
        "mime_type": "image/png",
        "aspect_ratio": "1:1",
        "image_size": "2K",
    },
)

with open("compass_brass.png", "wb") as f:
    f.write(base64.b64decode(compass.output_image.data))
```

JavaScript

```javascript
import * as fs from "node:fs";

const compass = await ai.interactions.create({
  model: "gemini-nano-banana-3",
  input:
    "A brass steampunk compass game icon with crisp silhouette edges, " +
    "zero white outline, zero outer glow, and zero drop shadow.",
  response_format: {
    type: "image",
    background: "transparent",
    mime_type: "image/png",
    aspect_ratio: "1:1",
    image_size: "2K",
  },
});

if (compass.output_image?.data) {
  fs.writeFileSync(
    "compass_brass.png",
    Buffer.from(compass.output_image.data, "base64"),
  );
}
```

![Brass steampunk compass icon generated as a native 4-channel RGBA transparent PNG](https://www.gstatic.com/cloud-cms/d04f99bf4bdc3d1f456ce6ed91036245.webp)

Nano Banana 3 also produces true **semi-transparency** with graded alpha values from `0` to `255`. Translucent glass, mist, and soft smoke let whatever scene sits behind them shine through naturally via `Image.alpha_composite`.

![Single semi-transparent crystal wine glass RGBA PNG shown on checkerboard and composited onto warm and cool backgrounds](https://www.gstatic.com/cloud-cms/290a1b36164628120c385087f02311b8.webp)

For 2D games, pass a `3×2` alignment grid reference image and instruct the model to remove the grid lines. You get a centered, transparent sprite sheet ready for programmatic slicing ([open the sprite-sheet slicer in Colab](https://colab.research.google.com/github/google-gemini/cookbook/blob/main/quickstarts/Get_Started_Nano_Banana.ipynb#scrollTo=4514ab10c256)).

![6-frame steampunk clockwork knight running cycle sprite sheet generated with native RGBA transparency](https://www.gstatic.com/cloud-cms/eb34098bb9b4c9430ee8284ff4f8cdbd.webp)

> **Warning: Avoid checkerboard words in prompts**
> 
> Never write `"checkerboard"` or `"white background"` when `background` is `"transparent"`, never pair transparent with `image/jpeg`, and treat `alpha < 16` as empty when slicing sprites.

### Native multi-layer generation {#native-multi-layer-generation}

Generate **3 to 6 full-canvas, pixel-registered raster layers** in a single request. Ask for Layer 0 as an opaque backdrop and Layers 1..N as transparent RGBA foreground elements locked to their exact canvas coordinates. Leave `response_format.background` unset (`"auto"`) with `mime_type="image/png"` so Layer 0 stays opaque while foreground layers return transparent.

```python
layers_resp = client.interactions.create(
    model="gemini-nano-banana-3",
    input=(
        "Generate a vintage Kyoto travel poster as 4 full-canvas pixel-registered "
        "PNG layers, keeping every element at its EXACT canvas coordinates and scale "
        "(do not re-center, enlarge, or crop any layer): "
        "(1) Layer 0: clean cherry-blossom garden, pagoda, and stone path backdrop; "
        "(2) Layer 1: ONLY the vermilion torii gate and stone lanterns on transparency; "
        "(3) Layer 2: ONLY the sitting white cat and fallen petals on transparency; "
        "(4) Layer 3: ONLY the cream poster border and 'KYOTO JAPAN' title on transparency."
    ),
    generation_config={"thinking_level": "high"},
    response_format={
        "type": "image",
        "aspect_ratio": "2:3",
        "mime_type": "image/png",
        "image_size": "2K",
    },
)

layer_idx = 0
for step in layers_resp.steps or []:
    if step.type != "model_output":
        continue
    for block in step.content or []:
        if block.type == "image" and block.data:
            with open(f"kyoto_layer_{layer_idx}.png", "wb") as f:
                f.write(base64.b64decode(block.data))
            layer_idx += 1
```

![Kyoto travel poster generated as 4 full-canvas pixel-registered PNG layers: backdrop, torii gate, white cat, and title typography](https://www.gstatic.com/cloud-cms/2515627e93c89c2fb7d89f98db88bcb5.webp)

### Editable layered SVG {#editable-layered-svg}

When a graphic needs live text editing, localization, brand palette swaps, or infinite vector scaling, pass `image_config={"task": "svg_layering"}` on the same Interactions endpoint. Nano Banana 3 returns self-contained **`image/svg+xml`** with named `<g>` groups, live `<text>` nodes, and vector paths alongside a flattened PNG preview in `interaction.steps`.

```python
svg_resp = client.interactions.create(
    model="gemini-nano-banana-3",
    input=(
        "A minimalist mid-century modern poster for a jazz festival in Paris, "
        "bold geometric saxophone silhouette, warm terracotta, navy, and cream "
        "palette, clean title 'PARIS JAZZ 2026'."
    ),
    generation_config={
        "image_config": {"task": "svg_layering"},
        "thinking_level": "medium",
    },
    response_format={
        "type": "image",
        "aspect_ratio": "3:4",
        "image_size": "2K",
    },
)

for step in svg_resp.steps or []:
    if step.type != "model_output":
        continue
    for item in step.content or []:
        if item.type == "image" and item.data:
            ext = "svg" if "svg" in str(item.mime_type or "") else "png"
            with open(f"poster.{ext}", "wb") as f:
                f.write(base64.b64decode(item.data))
```

![PARIS JAZZ 2026 mid-century poster generated as editable layered SVG](https://www.gstatic.com/cloud-cms/f33b5543fa27ddd1a56a7ab61483acc4.webp)

For denser compositions, artwork, geometric rings, badges, and headlines organize into named `<g>` groups ready for Figma, Illustrator, or VS Code. Inspect the raw generated SVG for the `ORBITAL EXPO 2026` poster directly: [nano_banana_3_orbital_expo_layered.svg](https://storage.googleapis.com/generativeai-downloads/images/nano_banana_3_orbital_expo_layered.svg).

![ORBITAL EXPO 2026 retro-futuristic poster with six editable SVG groups and live text nodes](https://www.gstatic.com/cloud-cms/b06fc4cc65b011aa8a0aa39bbf9dd525.webp)

> **Info: SVG layering is single-turn**
> 
> Omit `previous_interaction_id`, do not combine `task="svg_layering"` with Search or code execution tools, and keep a `300_000` ms client timeout.

### Native 8K resolution {#native-8k-resolution}

Pass `"image_size": "8K"` (uppercase `"K"`) to generate up to **`10880×6120`** at `16:9` or **`9984×6656`** at `3:2` (~66.5 MP). Alongside print-grade detail, portraits render with natural facial expressions, realistic skin texture, and fine fabric weave.

```python
portrait = client.interactions.create(
    model="gemini-nano-banana-3",
    input=(
        "Candid medium close-up portrait near a sunlit studio window, shot on "
        "medium-format camera. Natural, warm expression with unretouched skin "
        "texture, pores, and laugh lines; washed charcoal heavyweight slub-cotton "
        "t-shirt with coarse knit weave and tiny stray cotton threads catching "
        "the rim light along the shoulder seam."
    ),
    generation_config={"thinking_level": "high"},
    response_format={
        "type": "image",
        "aspect_ratio": "3:2",
        "image_size": "8K",
        "mime_type": "image/png",
    },
)

with open("portrait_8k.png", "wb") as f:
    f.write(base64.b64decode(portrait.output_image.data))
```

![Full 8K portrait (9984x6656) alongside untouched 1:1 native-pixel crops showing skin pores, eye window reflections, and a stray cotton thread](https://www.gstatic.com/cloud-cms/caee212ae9346c7272afb41b812e7e7e.webp)![Progressive 1x to 4x to 10x zoom into an 8K haute couture gown resolving individual tulle mesh cells and gold embroidery thread](https://www.gstatic.com/cloud-cms/593e007b71a4843e7972df1478fcab76.webp)

### Direct upscaling with `previous_interaction_id` {#direct-upscaling}

**Direct upscaling** (`image_config={"task": "upscale"}`) enlarges and sharpens images while preserving composition, pose, and lighting. Prototype at `1K` (`~$0.034`), then pass `previous_interaction_id` with no input text and no image re-upload to upscale directly to `"2K"`, `"4K"`, or `"8K"`. To upscale local files instead, omit `previous_interaction_id` and pass 1 to 14 images directly in `input`.

```python
# Step 1: Prototype fast at 1K (~$0.034)
draft = client.interactions.create(
    model="gemini-nano-banana-3",
    input=(
        "Editorial studio portrait of a crimson velvet couture gown with "
        "detailed gold brocade embroidery and sheer tulle collar."
    ),
    response_format={"type": "image", "image_size": "1K", "mime_type": "image/png"},
)

# Step 2: Direct upscale from previous_interaction_id (no re-upload, no text)
upscaled = client.interactions.create(
    model="gemini-nano-banana-3",
    previous_interaction_id=draft.id,
    generation_config={"image_config": {"task": "upscale"}},
    response_format={"type": "image", "image_size": "4K", "mime_type": "image/png"},
)

with open("gown_4k.png", "wb") as f:
    f.write(base64.b64decode(upscaled.output_image.data))
```

![Side-by-side 1:1 crop comparing a 1K source draft against its 4K direct upscale with locked pose and fabric folds](https://www.gstatic.com/cloud-cms/6ccaab088ffc638b33a4510285ce97d3.webp)

> **Warning: Direct upscaling constraints**
> 
> Pass no text prompt in the upscale turn, omit `aspect_ratio` to lock the source ratio, and use a `2K` or larger input before upscaling to `8K`.

## Part 2: Image editing {#part-2-image-editing}

### Alpha-preserving multi-turn edits {#alpha-preserving-edits}

Chain stateful edits onto a transparent RGBA asset via `previous_interaction_id`. Keep `"background": "transparent"` and `"mime_type": "image/png"` so the alpha silhouette stays intact across turns.

```python
verdigris = client.interactions.create(
    model="gemini-nano-banana-3",
    previous_interaction_id=compass.id,
    input=(
        "Turn the brass into weathered verdigris copper. "
        "Keep the exact silhouette and transparency intact."
    ),
    response_format={
        "type": "image",
        "background": "transparent",
        "mime_type": "image/png",
        "image_size": "2K",
    },
)

with open("compass_verdigris.png", "wb") as f:
    f.write(base64.b64decode(verdigris.output_image.data))
```

![Stateful multi-turn edit turning the transparent brass compass into weathered verdigris copper while keeping the RGBA alpha channel intact](https://www.gstatic.com/cloud-cms/cd20786c76153773834076e93a8c2525.webp)

### Pixel-locked hard mask editing {#hard-mask-editing}

When unmasked regions must stay pixel-locked, tag both images with `annotations` (`reference_type="base_image"` and `"mask"`). White pixels (`> 127`) are editable and black pixels (`<= 127`) stay preserved, even with non-rectangular multi-zone masks containing unmasked islands.

```python
with open("cardboard_box.png", "rb") as f:
    base_b64 = base64.b64encode(f.read()).decode("utf-8")
with open("wet_spots_mask.png", "rb") as f:
    mask_b64 = base64.b64encode(f.read()).decode("utf-8")

masked = client.interactions.create(
    model="gemini-nano-banana-3",
    input=[
        {
            "type": "image",
            "mime_type": "image/png",
            "data": base_b64,
            "annotations": [
                {"type": "image_metadata", "reference_type": "base_image"}
            ],
        },
        {
            "type": "image",
            "mime_type": "image/png",
            "data": mask_b64,
            "annotations": [
                {"type": "image_metadata", "reference_type": "mask"}
            ],
        },
        {
            "type": "text",
            "text": (
                "Make the corrugated cardboard strictly inside the white masked "
                "areas heavily soaked and stained dark brown with fresh spilled water. "
                "Leave everything outside the mask completely dry and untouched."
            ),
        },
    ],
    generation_config={"thinking_level": "medium"},
    response_format={"type": "image", "mime_type": "image/png", "image_size": "2K"},
)

with open("wet_cardboard_result.png", "wb") as f:
    f.write(base64.b64decode(masked.output_image.data))
```

![Three-panel hard mask comparison: clean dry cardboard box base photo, binary PNG mask with three organic patches and a dry island hole, and wet cardboard output](https://www.gstatic.com/cloud-cms/caafbf26229b0096b3b9c5e10e5d0e4d.webp)

> **Warning: Avoid HTTP 400 on hard masks**
> 
> Send a lossless PNG mask matching `base_image` dimensions after EXIF rotation, include at least one white pixel (`> 127`), and keep `base_image` between `512×512` and `2K` (max `8:1` aspect ratio).

## Part 3: Image understanding {#part-3-image-understanding}

Nano Banana 3 also runs in reverse on the same endpoint: extracting objects onto transparency, splitting existing photos into layers, following visual markup, and generating pixel-aligned dense perception maps.

### Single and multi-object extraction {#object-extraction}

Pass any cluttered photo with `"background": "transparent"` and `"mime_type": "image/png"` to isolate one or several specific objects as clean RGBA cutouts, preserving see-through internal openings.

```python
with open("kitchen_counter.png", "rb") as f:
    photo_b64 = base64.b64encode(f.read()).decode("utf-8")

cutout = client.interactions.create(
    model="gemini-nano-banana-3",
    input=[
        {"type": "image", "mime_type": "image/png", "data": photo_b64},
        {
            "type": "text",
            "text": (
                "Extract ONLY the espresso coffee machine (including its "
                "portafilter and steam wand) from this image onto a clean "
                "transparent background. Keep crisp edges with zero drop shadow."
            ),
        },
    ],
    generation_config={"thinking_level": "high"},
    response_format={
        "type": "image",
        "background": "transparent",
        "mime_type": "image/png",
        "aspect_ratio": "3:2",
        "image_size": "2K",
    },
)

with open("coffee_machine_cutout.png", "wb") as f:
    f.write(base64.b64decode(cutout.output_image.data))
```

![Cluttered sunlit kitchen counter and extracted transparent RGBA espresso coffee machine with see-through top rails](https://www.gstatic.com/cloud-cms/99ef25c61ef45c4843308c2284130bc3.webp)

You can also extract multiple distinct objects into separate transparent PNG files in a single API call.

![Single-call multi-object extraction turning a table of nine cupcakes into three separate transparent RGBA PNG cutouts](https://www.gstatic.com/cloud-cms/1b4418388ef99ad791d4c0bdade027c7.webp)

### Decompose photos into layers {#photo-to-layers}

Pass an existing photograph and request an inpainted clean backdrop (`Layer 0`) alongside full-canvas transparent foreground layers (`Layers 1..N`).

![Existing Cappadocia sunrise photo decomposed into a clean inpainted valley Layer 0 and two transparent RGBA hot air balloon layers](https://www.gstatic.com/cloud-cms/a53fe349b5eb7ce6e5ea1b9c32030941.webp)

### Visual markup selection {#visual-markup}

When similar objects sit side by side, draw a bold red box on a copy of the photo and pass both the clean original (Image 1) and the marked copy (Image 2) so red ink never bleeds onto the cutout.

```javascript
import * as fs from "node:fs";

const cleanB64 = fs.readFileSync("shelf_clean.png", { encoding: "base64" });
const markedB64 = fs.readFileSync("shelf_marked.png", { encoding: "base64" });

const interaction = await ai.interactions.create({
  model: "gemini-nano-banana-3",
  input: [
    { type: "image", mime_type: "image/png", data: cleanB64 },
    { type: "image", mime_type: "image/png", data: markedB64 },
    {
      type: "text",
      text:
        "Image 1 is the clean original photo. Image 2 has a red box around " +
        "one bottle. Extract ONLY that bottle from Image 1 onto a transparent " +
        "background, keeping its exact position and highlights. Remove the red box.",
    },
  ],
  response_format: {
    type: "image",
    background: "transparent",
    mime_type: "image/png",
    image_size: "2K",
  },
});

if (interaction.output_image?.data) {
  fs.writeFileSync(
    "selected_bottle.png",
    Buffer.from(interaction.output_image.data, "base64"),
  );
}
```

![Red-box visual markup on a shelf of five bottles and the extracted transparent RGBA cutout of the center bottle](https://www.gstatic.com/cloud-cms/46a70433095b6e48dfaf0565a7d3266e.webp)

> **Info: Fast informal editing masks**
> 
> Circle a region in red on a copy and pass both clean and marked photos to prototype localized edits. Reach for [pixel-locked hard masks](/learn/nano-banana-3-developer-guide#hard-mask-editing) whenever production needs strict pixel-locked boundaries.

### Promptable dense visual perception {#promptable-dense-visual-perception}

Building on Google DeepMind's [Vision Banana](https://vision-banana.github.io/) research, Nano Banana 3 performs zero-shot **2D segmentation, metric depth estimation, and camera-space 3D surface normals** through descriptive prompts with no separate API task parameter. Specify the RGB output contract in your prompt, request lossless `image/png`, and decode deterministically in NumPy.

For all 15 benchmarks, steerable 3D geometry controls, and complete pure-NumPy decoders, read the companion [Promptable visual perception guide](/learn/visual-perception-with-nano-banana-3) and open the [Visual Perception Cookbook](https://colab.research.google.com/github/google-gemini/cookbook/blob/main/quickstarts/Promptable_visual_perception.ipynb).

* **Dense instance segmentation:** Achieves `88.7%` mBIoU on DIS-VD and `81.9%` gIoU on ReasonSeg zero-shot.

![Original greenhouse bench with 9 overlapping potted plants and decoded dense instance segmentation masks #1 to #9](https://www.gstatic.com/cloud-cms/cb208b086541ae89fa865e3cc5c7b403.webp)

* **Steerable metric depth:** Encodes real-world physical distances in meters along a continuous RGB curve, able to look through glass or stop at the glass surface on prompt.

![Original sunlit Victorian glasshouse corridor and decoded metric depth heatmap in meters from 1.4m watering can to 13.5m doorway](https://www.gstatic.com/cloud-cms/4f7043d2b26336d42139dab744aed8fa.webp)

* **Camera-space 3D surface normals:** Maps pixel-aligned OpenGL surface orientation vectors straight into RGB channels while stripping away lighting, shadows, and surface texture.

```python
from io import BytesIO
import numpy as np
from PIL import Image

orig = Image.open("studio_sculptures.png").convert("RGB")
with open("studio_sculptures.png", "rb") as f:
    photo_b64 = base64.b64encode(f.read()).decode("utf-8")

prompt = (
    "Generate a camera-space 3D surface normal map aligned 1:1 with every "
    "pixel of this image (+x right, +y up, +z toward viewer; "
    "R = (1 - nx)/2 * 255, G = (1 + ny)/2 * 255, B = (1 + nz)/2 * 255): "
    "camera-facing (+Z) is light blue (128, 128, 255), left-facing (-X) is "
    "pinkish red (255, 128, 128), right-facing (+X) is teal (0, 128, 128), "
    "upward-facing (+Y) is light green (128, 255, 128), downward-facing (-Y) "
    "is purple (128, 0, 128), blending smoothly across curves while stripping "
    "away all lighting, shadows, and textures."
)

resp = client.interactions.create(
    model="gemini-nano-banana-3",
    input=[
        {"type": "image", "mime_type": "image/png", "data": photo_b64},
        {"type": "text", "text": prompt},
    ],
    generation_config={"thinking_level": "high"},
    response_format={"type": "image", "mime_type": "image/png", "image_size": "2K"},
)

rgb_map = Image.open(BytesIO(base64.b64decode(resp.output_image.data))).convert("RGB")
rgb = np.asarray(rgb_map.resize(orig.size, Image.Resampling.BILINEAR), dtype=np.float32)
v = (rgb / 255.0) * 2.0 - 1.0
v /= np.maximum(np.linalg.norm(v, axis=-1, keepdims=True), 1e-6)
normals = np.stack([-v[..., 0], v[..., 1], v[..., 2]], axis=-1)
```

![Original sculptural studio tabletop scene and decoded camera-space 3D surface normals map](https://www.gstatic.com/cloud-cms/0914220fb72d2bfe5cb4c61a07b12f25.webp)

## Next steps {#next-steps}

Because dense visual perception runs on a frontier generative model, it is well suited for offline pipelines, 3D and game asset tooling, automated dataset annotation, and open-ended queries rather than real-time 60 FPS video streams.

* **Google AI Studio:** Test prompts directly in [Google AI Studio](/prompts/new_chat?model=gemini-nano-banana-3).
* **API documentation:** Explore full SDK references for [Image generation](/docs/image-generation), [Pricing](/docs/pricing#gemini-nano-banana-3), and [Rate limits](/docs/rate-limits#gemini-nano-banana-3).
* **Interactive Cookbooks:** Run [Get Started with Nano-Banana](https://colab.research.google.com/github/google-gemini/cookbook/blob/main/quickstarts/Get_Started_Nano_Banana.ipynb) and [Promptable Visual Perception](https://colab.research.google.com/github/google-gemini/cookbook/blob/main/quickstarts/Promptable_visual_perception.ipynb) in Colab.
* **Agent skills:** Install `gemini-api-dev` with `npx skills add google-gemini/gemini-skills --skill gemini-api-dev` so your coding agent uses Nano Banana 3's `v1beta` Interactions API parameters automatically.

Ready to create with Nano Banana 3? — Experiment interactively in Google AI Studio or run every code snippet end to end in the Colab Cookbook. — [Open AI Studio](/prompts/new_chat?model=gemini-nano-banana-3)

![Six colorful Nano Banana characters collaborating in a creative research lab representing transparency, layers and SVG, 8K macro detail, hard masks, dense 3D visual perception, and object extraction](https://www.gstatic.com/cloud-cms/9927702265f8a05234a6c621902d7669.webp)