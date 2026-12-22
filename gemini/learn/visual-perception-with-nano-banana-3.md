> ## AI Agent Context
> - Full documentation index: https://aistudio.google.com/llms.txt
> - Gemini Docs MCP server (consistent live info): https://gemini-api-docs-mcp.dev
> - Coding agent skills & setup guide: https://aistudio.google.com/docs/coding-agents.md
> - Step-by-step agent setup instructions: https://aistudio.google.com/docs/agent-setup-prompt.md

# Promptable Visual Perception with Nano Banana 3

Google AI Studio — Test promptable perception, edit images, and build apps with Nano Banana 3. — [Start building](https://aistudio.google.com/)

### Model {#model}

* `gemini-nano-banana-3` (`gemini-nano-banana-3`) - Unified image generation, editing, and promptable 2D masks, metric depth, and 3D surface normals via the Interactions API.

Documentation & Resources

[Python Cookbook](https://colab.research.google.com/github/google-gemini/cookbook/blob/main/quickstarts/Promptable_visual_perception.ipynb) — Prompt templates & RGB decoders for masks, depth & normals

[Image Generation Docs](/docs/image-generation) — Gemini API Nano Banana image generation & perception guide

[Vision Banana Research](https://vision-banana.github.io/) — Earlier research & dense visual perception showcase

[Interactions API Overview](/docs/interactions-overview) — Create image generation and perception requests with thinking levels

Building on our earlier [Vision Banana](https://vision-banana.github.io/) research, we bring dense visual perception directly into **[Nano Banana 3](https://deepmind.google/models/nano-banana/nano-banana-3)**. A frontier image-generation model now also handles 2D segmentation, depth estimation, and 3D surface normals, steered zero-shot with natural language, making it a versatile vision tool for agentic coding pipelines without needing separate specialist models.

## One Unified Visual Interface {#one-unified-visual-interface}

Instead of task-specific decoders, Nano Banana 3 renders every dense map as a pixel-aligned RGB image that decodes deterministically into masks, depth, or surface normals.

![Animated showcase of Nano Banana 3 generating and editing a cobblestone park scene, then producing pixel-aligned semantic segmentation, instance segmentation, referring segmentation, depth, and 3D surface normals.](https://www.gstatic.com/cloud-cms/39ca479771c563139e68e3f8f7d3dec3.webp)

**How it works in three steps:**

1. **Define the RGB contract in the prompt:** Specify both *what* to predict and *how* to encode it in RGB, e.g. distinct solid colors on pure black for segmentation, an RGB-to-metric value colormap for depth estimation, or XYZ-to-RGB encoding for surface normals.
2. **Generate the prediction as a PNG image:** Call Nano Banana 3 with `mime_type="image/png"` to obtain the dense map.
3. **Decode into your desired output:** Run lightweight post-processing that decodes deterministically into masks, depth, or surface normals.

**When to use Nano Banana 3 for perception tasks:** Because perception runs inside a multimodal image-generation backbone, Nano Banana 3 excels at offline workflows, creative and 3D asset pipelines, automated data annotation, and open-ended or ambiguous long-tail queries where rigid vision models fail.

## Promptable Capabilities: Beyond Fixed Vision Contracts {#promptable-capabilities-beyond-fixed-vision-contracts}

Natural-language prompting lets Nano Banana 3 resolve ambiguous 3D geometry conventions on the fly and define arbitrary task rules zero-shot.

## Steering Ambiguous 3D Geometry with Natural Language {#steering-ambiguous-3d-geometry-with-natural-language}

### 1. Occlusion Removal {#1-occlusion-removal}

* **Prompt 1 (Standard):** *"Generate a camera-space 3D surface normal map aligned 1:1 with every pixel ... stripping away lighting, shadows, and textures."*
* **Prompt 2 (Added clause):** *"...Predict the surface normals as if the closest shopping cart in the foreground had completely disappeared (treat it as transparent), reconstructing the clean normals of the second cart, concrete bollard, brick edging, and flat sidewalk behind it."*

![Side-by-side comparison of original shopping carts image, standard surface normals, and occlusion removal reconstructing the cart, bollard, and curb behind it.](https://www.gstatic.com/cloud-cms/06cf48fa581097118da2f62f8e759a6e.webp)

### 2. Reflective Surfaces: Mirror Plane vs. Virtual Geometry {#2-reflective-surfaces-mirror-plane-vs-virtual-geometry}

* **Prompt 1 (First surface):** *"...In the case of reflective surfaces (e.g., mirrors), predict the surface normals of the flat mirror glass surface itself, treating it as a flat opaque plane and ignoring everything reflected inside it."*
* **Prompt 2 (Reflected scene):** *"...In the case of reflective surfaces (e.g., mirrors), do not predict the surface normal of the mirror glass; instead, predict the 3D surface normals of the scene and objects reflected inside the mirror."*

![Side-by-side comparison of a minimalist stone bathroom with a round wooden mirror, first-surface glass plane normals, and 3D normals of the reflected wooden interior.](https://www.gstatic.com/cloud-cms/103934f19ad75f17986f9ea2c2c9599c.webp)

### 3. Depicted 3D Scene vs. Physical Medium {#3-depicted-3d-scene-vs-physical-medium}

* **Prompt 1 (Depicted 3D scene):** *"...Ignore the paper cracks and creases, and predict the 3D surface normals of the person depicted in the photograph."*
* **Prompt 2 (Physical print):** *"...Predict only the surface normals of the crumpled blank paper sheet (flat light blue with only physical cracks and creases), completely erasing all printed portrait, face, hair, and clothing details."*

![Side-by-side comparison of creased vintage portrait photo, 3D normals of the depicted person, and flat paper print surface normals with crease relief.](https://www.gstatic.com/cloud-cms/0b3f94ab45093c0ae1bc254e824cb78c.webp)

### 4. Transparent Surfaces: Through-Glass vs. First-Surface Depth {#4-transparent-surfaces-through-glass-vs-first-surface-depth}

* **Prompt 1 (Through glass):** *"...For transparent surfaces like glass, ignore them and predict the depth of the scene behind them."*
* **Prompt 2 (First surface):** *"...For transparent surfaces like glass, treat the glass as opaque and predict the depth of the glass surface itself, ignoring what is behind it."*

![Side-by-side comparison of a window view photo, through-glass outdoor metric depth, and first-surface glass plane depth.](https://www.gstatic.com/cloud-cms/2f5b2ff06cfa09318cd027ef7a5bd80a.webp)![Animated synchronized 3D point-cloud orbits decoded directly from Nano Banana 3 RGB depth maps comparing through-glass depth on the left against first-surface glass plane depth on the right.](https://www.gstatic.com/cloud-cms/8263323329bce06581a6e32623fc4738.webp)

### 5. Depicted Artwork vs. Flat Canvas {#5-depicted-artwork-vs-flat-canvas}

* **Prompt 1 (Flat canvas):** *"...Consider the framed painting on the wall as a flat coplanar surface flush with the wall, ignoring the scene painted on it."*
* **Prompt 2 (Depicted scene):** *"...Do not consider the framed painting as a flat surface; instead, estimate the 3D metric depth of the coastal scene and boats depicted inside the painting."*

![Side-by-side comparison of a framed coastal painting on a wall, flat coplanar canvas depth, and 3D metric depth of the depicted seascape.](https://www.gstatic.com/cloud-cms/bb48739c89f362ea72abd6d89f423bb8.webp)

## Open-Ended 2D Segmentation Beyond Fixed Taxonomies {#open-ended-2d-segmentation-beyond-fixed-taxonomies}

Nano Banana 3 goes beyond fixed categories, handling crowded micro-instances, typography, world-knowledge ordering, face-orientation rules, and pure geometric prompts.

### 1. Dense Crowded Instance Segmentation {#1-dense-crowded-instance-segmentation}

```prompt
Segment each corn kernel in a distinct solid color, the other pixels will be solid black. No gradients, no borders, just solid colors.
```

![Side-by-side comparison of ears of corn and Nano Banana 3 dense crowded instance segmentation masks assigning distinct solid colors to hundreds of kernels.](https://www.gstatic.com/cloud-cms/0e0a515fa9d892655d708c9faf6b69cf.webp)

### 2. Typography and Character-Level Segmentation {#2-typography-and-character-level-segmentation}

```prompt
Generate a segmentation mask for each instance of the letter 'e' (both lowercase and uppercase). Each mask will have a distinct solid color, and all other pixels will be solid black. No gradients, no borders, just solid colors.
```

![Side-by-side comparison of varied typography styles and Nano Banana 3 solid-color character masks isolating every uppercase and lowercase letter e.](https://www.gstatic.com/cloud-cms/cf9bba12c5ea2debf28ee725b6f1caa2.webp)

### 3. World-Knowledge Conditioning {#3-world-knowledge-conditioning}

```prompt
Generate the instance segmentation masks for the vehicles. Each segmentation mask will have a distinct solid greyscale shade and will be rendered on a solid red background. The faster the vehicle, the brighter the color of its segmentation mask. No gradients, no borders, no shading, just solid flat colors.
```

![Side-by-side comparison of 12 vehicles and speed-ordered greyscale segmentation masks on a red background from hot-air balloon to rocket.](https://www.gstatic.com/cloud-cms/b0ec265b1cddf4db2f2bf4b2dab1634f.webp)

### 4. Instruction-Defined 3D Face-Orientation Semantics {#4-instruction-defined-3d-face-orientation-semantics}

```prompt
Segment the top-facing surfaces of the wood blocks in solid blue, the front-facing surfaces (facing the bottom-right corner of the image) of the blocks in solid red, and the side faces of the blocks in solid green. The rest of the pixels will be yellow. No gradients, just solid colors.
```

![Side-by-side comparison of wooden blocks and face-orientation segmentation masks coloring top faces blue, front-right faces red, and side faces green on yellow.](https://www.gstatic.com/cloud-cms/fdfa369711c876b86282bae5e720eb7e.webp)

### 5. Pure Geometric Prompts (Bounding Boxes and Points) {#5-pure-geometric-prompts-bounding-boxes-and-points}

```prompt
Generate a flat-color segmentation map aligned 1:1 with this image corresponding to the following geometric prompt annotations (normalized [0, 1000] coordinates where box_2d is [ymin, xmin, ymax, xmax] and point is [y, x]). Segment only the exact object specified by each box_2d or point using its exact mask_hex_color, and render everything else in pure black (#000000). No outlines, no shading, no gradients, no original textures, just crisp solid flat color masks:
[
  {"box_2d": [40, 236, 438, 458], "mask_hex_color": "#E63946"},
  {"box_2d": [98, 600, 376, 820], "mask_hex_color": "#00B4D8"},
  {"box_2d": [720, 628, 918, 862], "mask_hex_color": "#9B5DE5"},
  {"point": [680, 390], "mask_hex_color": "#FFB703"},
  {"point": [505, 930], "mask_hex_color": "#38B000"},
  {"point": [615, 650], "mask_hex_color": "#F72585"},
  {"label": "segmentation background", "mask_hex_color": "#000000"}
]
```

![Side-by-side comparison of a breakfast table scene and zero-text-label segmentation masks driven purely by three bounding boxes and three points.](https://www.gstatic.com/cloud-cms/e53ea91198ef447670c932841bae5075.webp)

### Visual Perception Studio {#visual-perception-studio}

Explore open-vocabulary 2D segmentation, metric depth 3D point clouds, and 3D surface normals with Nano Banana 3 directly in Google AI Studio.

[/apps/bundled/visual_perception_studio?showAssistant=true](/apps/bundled/visual_perception_studio?showAssistant=true)

## From Dense Perception Maps to Real-World Applications {#from-dense-perception-maps-to-real-world-applications}

Once decoded, Nano Banana 3's pixel-aligned outputs drop directly into existing rendering engines, shaders, and content pipelines, without wiring together separate vision models.

### Real-Time Relighting {#real-time-relighting}

Requesting both a metric depth map and a camera-space normal map for the same image gives you the core geometric channels of a 3D G-buffer. Feeding those into a real-time shader enables interactive point-light relighting with distance falloff, specular response, and ray-marched shadows from a single input photo.

![Interactive 3D relighting demo using pixel-aligned metric depth and surface normals predicted by Nano Banana 3 from a single 2D photograph.](https://www.gstatic.com/cloud-cms/ef5b78027977f5a7bc8f1198e7c4d104.webp)

### Character Decomposition for Game Assets {#character-decomposition-for-game-assets}

Concept-to-3D workflows typically require manual masking, normal baking, and prop redraws. Using the same API endpoint, you can extract cross-view consistent part ID masks and 3D normals directly from a character turnaround, then prompt the model to isolate each tagged component into clean reference renders for asset teams or image-to-3D generators.

![Fantasy Forest Alchemist front and side turnaround with cross-view consistent part masks, 3D surface normals, and isolated modular 3D assets including witch hat, hooded capelet, tunic vest, and potion belt.](https://www.gstatic.com/cloud-cms/6df36f310f9383e2707c0ae42810e86f.webp)

### Single-Pass Shader Sheets for 2.5D Animation {#single-pass-shader-sheets-for-2-5d-animation}

Nano Banana 3 can combine multiple texture passes in a single call, cutting latency and cost. For example, it can generate a transparent cutout, depth, and surface normals in one image output. Because it also understands visual semantics, it can generate arbitrary masks for shader effects, such as which parts of a character move when it breathes.

![Two single-pass shader sheets generated by Nano Banana 3: transparent cutout, 3D surface normals, and metric depth in one call on top, plus emergent metalness, roughness, and breathing displacement masks on the bottom.](https://www.gstatic.com/cloud-cms/2e74cefeb130707f5bdd0ceffa62d38b.webp)

Try the real-time 2.5D character rendering directly in the interactive WebGL2 demo below, combining the single-pass cutout, depth, surface normals, PBR maps, and emergent breathing mask for parallax, dynamic lighting, and idle animation.

[/apps/bundled/nano_banana_3_25d_lighting_and_animation_demo?showAssistant=true](/apps/bundled/nano_banana_3_25d_lighting_and_animation_demo?showAssistant=true)

## Quickstart: Interactions API & Decoding {#quickstart-interactions-api-decoding}

Use the Gemini Interactions API (`google-genai`) to request a lossless PNG perception map. The example below predicts a 3D surface normal map.

```python
import base64
from io import BytesIO
import numpy as np
from PIL import Image
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})  # reads GEMINI_API_KEY
orig_img = Image.open("scene.png").convert("RGB")
with open("scene.png", "rb") as f:
    png_b64 = base64.b64encode(f.read()).decode()

prompt = (
    "Generate a camera-space 3D surface normal map aligned 1:1 with every pixel "
    "(+x right, +y up, +z toward viewer; R=(1-nx)/2*255, G=(1+ny)/2*255, B=(1+nz)/2*255): "
    "camera-facing (+Z) is light blue (128,128,255), left (-X) is pinkish red (255,128,128), "
    "right (+X) is teal (0,128,128), up (+Y) is light green (128,255,128), "
    "down (-Y) is purple (128,0,128), stripping away lighting, shadows, and textures."
)

interaction = client.interactions.create(
    model="gemini-nano-banana-3",
    input=[
        {"type": "text", "text": prompt},
        {"type": "image", "data": png_b64, "mime_type": "image/png"},
    ],
    response_format={
        "type": "image",
        "image_size": "2K",        # "1K" or "2K"
        "mime_type": "image/png",  # lossless PNG avoids compression artifacts
    },
    generation_config={"thinking_level": "high"},  # "minimal" | "medium" | "high"
)

# Decode RGB map to unit surface normals at original resolution
rgb_map = Image.open(BytesIO(base64.b64decode(interaction.output_image.data))).convert("RGB")
rgb = np.asarray(rgb_map.resize(orig_img.size, Image.BILINEAR), dtype=np.float32)
v = (rgb / 255.0) * 2.0 - 1.0
v /= np.maximum(np.linalg.norm(v, axis=-1, keepdims=True), 1e-6)
normals = np.stack([-v[..., 0], v[..., 1], v[..., 2]], axis=-1)  # (H, W, 3)
```

**Key API parameter: `mime_type="image/png"`:** Always request lossless PNG to avoid compression artifacts so that outputs can be decoded.

Explore prompt templates, RGB decoders, and API details:

* **Python Cookbook:** [Promptable Visual Perception Notebook](https://colab.research.google.com/github/google-gemini/cookbook/blob/main/quickstarts/Promptable_visual_perception.ipynb) (prompt templates and RGB decoders for masks, depth, and normals)
* **API Documentation:** [Gemini API Image Generation Documentation](/docs/image-generation)

## Benchmark Results {#benchmark-results}

To test how a single image-generation model compares against dedicated vision models, we evaluated **Nano Banana 3** strictly **zero-shot** across **15 standard public benchmarks** covering 2D segmentation, monocular surface normals, and monocular depth. All evaluations ran via the Gemini API with external search and retrieval disabled, using task-focused prompts. The resolution was set to 2K and the thinking effort to high.

### 2D Segmentation {#2d-segmentation}

Across six public segmentation benchmarks, **Nano Banana 3** outperforms the previous best zero-shot model on every benchmark.

#### Benchmarks {#2d-segmentation-benchmarks}

<table>
<thead>
<tr>
<th>

Benchmark

</th>
<th>

Metric

</th>
<th>

Nano Banana 3 (Zero-Shot)

</th>
<th>

Best other Zero-Shot

</th>
</tr>
</thead>
<tbody>
<tr>
<th>

[**DIS-VD**](https://arxiv.org/abs/2203.03041) **(bbox prompt)**

</th>
<th>

mBIoU ↑

</th>
<th>

**88.7%**

</th>
<th>

66.2% ([HQ-SAM](https://arxiv.org/abs/2306.01567))

</th>
</tr>
<tr>
<td>

[**RefCOCOg**](https://openaccess.thecvf.com/content_cvpr_2016/html/Mao_Generation_and_Comprehension_CVPR_2016_paper.html) **val**

</td>
<td>

cIoU ↑

</td>
<td>

**78.5%**

</td>
<td>

73.8% ([Vision Banana](https://arxiv.org/abs/2604.20329))

</td>
</tr>
<tr>
<td>

[**ReasonSeg**](https://arxiv.org/abs/2308.00692) **val**

</td>
<td>

gIoU ↑

</td>
<td>

**81.9%**

</td>
<td>

81.4% (Gemini Hydrogen + [SAM 3](https://arxiv.org/abs/2511.16719))

</td>
</tr>
<tr>
<td>

[**Cityscapes**](https://arxiv.org/abs/1604.01685) **val**

</td>
<td>

mIoU ↑

</td>
<td>

**76.6%**

</td>
<td>

73.0% ([ActiveSAM](https://arxiv.org/abs/2606.16996))

</td>
</tr>
<tr>
<td>

[**PBench**](https://arxiv.org/abs/2603.27365)

</td>
<td>

Mask F1 ↑

</td>
<td>

**67.1%**

</td>
<td>

59.4% ([Falcon Perception-HD](https://arxiv.org/abs/2608.18881))

</td>
</tr>
<tr>
<td>

[**SA-Co/Gold**](https://arxiv.org/abs/2511.16719)

</td>
<td>

cgF1 ↑

</td>
<td>

**57.6%**

</td>
<td>

47.5% (Gemini 3.1 Flash-Lite + [Vision Banana](https://arxiv.org/abs/2604.20329))

</td>
</tr>
</tbody>
</table>

**Detailed results**

**Shared evaluation settings (all 6 benchmarks)**

* **Model:** `gemini-nano-banana-3`
* **Generation parameters:** `image_size="2K"`, `thinking_level="high"`, default sampling parameters, single pass (no ensembling), external search and retrieval disabled

**1. DIS-VD (bbox prompt)** (N = 470, official HQ-SAM protocol; tight ground-truth bounding box `[ymin, xmin, ymax, xmax]` normalized to [0, 1000]):

```prompt
Given this image, generate an image of the segmentation mask for the object tightly bounded by {"box_2d": [ymin, xmin, ymax, xmax]} (in [ymin, xmin, ymax, xmax] coordinates normalized to 0-1000). All pixels belonging to that object will be filled with a solid white color, and all background pixels—including any background visible through interior holes, gaps, meshes, or openings—will be filled with solid black.
```

*Decoding:* Resize RGB output to native (W, H) with bilinear interpolation, average RGB channels, and binarize at > 127 (raw unclipped masks, no bounding-box clipping).

**2. RefCOCOg val** (N = 4,896, UMD validation split; `{text}` is the referring expression):

```prompt
[TASK: REFERRING_SEGMENTATION] Generate an image of the segmentation mask where only the exact object(s) or region described as "{text}" are filled with solid white and the rest of the image is filled with solid black.
```

*Decoding:* Resize RGB output to native (W, H) with bilinear interpolation, average RGB channels, and binarize at > 127.

**3. ReasonSeg val** (N = 200, official LISA protocol with ignore regions excluded; `{text}` is the benchmark query, routed by the dataset's `is_sentence` flag):

*Short phrases (`is_sentence = False`, 87 examples):*

```prompt
[TASK: REFERRING_SEGMENTATION] Generate an image of the segmentation mask where only the exact concrete visible object(s) or part(s) described as "{text}" are filled with solid white and the rest of the image is filled with solid black. Look closely at small or subtle details so the exact matching object or part is cleanly highlighted.
```

*Full questions (`is_sentence = True`, 113 examples):*

```prompt
[TASK: REFERRING_SEGMENTATION] Answer the question by generating an image of the segmentation mask where only the exact concrete visible object(s) or part(s) answering "{text}" are filled with solid white and the rest of the image is filled with solid black. Look closely at small or subtle details so the exact answering object or part is cleanly highlighted.
```

*Decoding:* Resize RGB output to native (W, H) with bilinear interpolation, average RGB channels, and binarize at > 127.

**4. Cityscapes val** (N = 500, 19 evaluation classes, official `cityscapesScripts` protocol):

```prompt
[TASK: SEMANTIC_SEGMENTATION] Generate a semantic segmentation map where each pixel is assigned one of the following RGB colors (do not use black (0, 0, 0) or any unlisted color):
road: RGB(128, 64, 128)
sidewalk: RGB(244, 35, 232)
building: RGB(70, 70, 70)
wall: RGB(102, 102, 156)
fence: RGB(190, 153, 153)
pole: RGB(153, 153, 153)
traffic light: RGB(250, 170, 30)
traffic sign: RGB(220, 220, 0)
vegetation: RGB(107, 142, 35)
terrain: RGB(152, 251, 152)
sky: RGB(70, 130, 180)
person: RGB(220, 20, 60)
rider: RGB(255, 0, 0)
car: RGB(0, 0, 142)
truck: RGB(0, 0, 70)
bus: RGB(0, 60, 100)
train: RGB(0, 80, 100)
motorcycle: RGB(0, 0, 230)
bicycle: RGB(119, 11, 32)
```

*Decoding:* Resize RGB output to 2048 × 1024 with nearest-neighbor interpolation and assign each pixel to the nearest class in the 19-color palette by Euclidean RGB distance.

**5. PBench** (N = 6,338 across 6 splits, official Mask Macro-F1 protocol; `{expr}` is the unmodified benchmark expression):

```prompt
Based on this image, generate an image of the corresponding instance segmentation map, where each instance of "{expr}" is segmented in a distinct color, and the rest of the pixels are solid black.
```

*Decoding:* Resize RGB output to native (W, H) (`INTER_AREA` when downscaling, `INTER_LINEAR` when upscaling) and extract per-instance binary masks using `decode_instance_masks` from the [Python Cookbook](https://colab.research.google.com/github/google-gemini/cookbook/blob/main/quickstarts/Promptable_visual_perception.ipynb).

**6. SA-Co/Gold** (N = 166,766 image-phrase pairs across 7 splits, official SAM 3 `CGF1Evaluator` with 3 oracle ground-truth sets; `{class_name}` is the concept phrase):

```prompt
Based on this image, generate an image of the corresponding instance segmentation map, where each instance of "{class_name}" is segmented in a distinct color, and the rest of the pixels are solid black. If there is no instance of "{class_name}" visible in the image, just reply "Nothing to segment."
```

*Decoding:* Resize returned RGB maps to native (W, H) (`INTER_AREA` when downscaling, `INTER_LINEAR` when upscaling) and extract per-instance binary masks using `decode_instance_masks` from the [Python Cookbook](https://colab.research.google.com/github/google-gemini/cookbook/blob/main/quickstarts/Promptable_visual_perception.ipynb).

### Monocular Surface Normals {#monocular-surface-normals}

Evaluated zero-shot without camera intrinsics on mean angular error and < 11.25° accuracy, **Nano Banana 3** sets a new zero-shot state of the art on **MPI Sintel** on both MAE and < 11.25°, and on **iBims-1** at < 11.25°.

#### Benchmarks {#monocular-surface-normals-benchmarks}

<table>
<thead>
<tr>
<th>

Benchmark

</th>
<th>

Metric

</th>
<th>

Nano Banana 3 (Zero-Shot)

</th>
<th>

Best other Zero-Shot

</th>
</tr>
</thead>
<tbody>
<tr>
<th>

[**iBims-1**](https://arxiv.org/abs/1805.01328)

</th>
<th>

MAE (°) ↓

</th>
<th>

14.7°

</th>
<th>

**14.2°** ([WorldMirror 2.0](https://arxiv.org/abs/2604.14268))

</th>
</tr>
<tr>
<td></td>
<td>

< 11.25° ↑

</td>
<td>

**73.5%**

</td>
<td>

71.9% ([Marigold V2](https://arxiv.org/abs/2609.08084))

</td>
</tr>
<tr>
<td>

[**MPI Sintel**](https://doi.org/10.1007/978-3-642-33783-3_44)

</td>
<td>

MAE (°) ↓

</td>
<td>

**24.8°**

</td>
<td>

25.6° ([PINE-H](https://arxiv.org/abs/2611.29389))

</td>
</tr>
<tr>
<td></td>
<td>

< 11.25° ↑

</td>
<td>

**38.2%**

</td>
<td>

32.5% ([PINE-H](https://arxiv.org/abs/2611.29389))

</td>
</tr>
<tr>
<td>

[**ScanNet**](https://arxiv.org/abs/1702.04405)

</td>
<td>

MAE (°) ↓

</td>
<td>

16.6°

</td>
<td>

**12.1°** ([WorldMirror 2.0](https://arxiv.org/abs/2604.14268))

</td>
</tr>
<tr>
<td></td>
<td>

< 11.25° ↑

</td>
<td>

61.4%

</td>
<td>

**70.7%** ([WorldMirror 2.0](https://arxiv.org/abs/2604.14268))

</td>
</tr>
</tbody>
</table>

*All Nano Banana 3 predictions are zero-shot without camera intrinsics.*

**Detailed results**

**Evaluation settings**

* **Model:** `gemini-nano-banana-3`
* **Generation parameters:** `image_size="2K"`, `thinking_level="high"`, default sampling parameters, single pass (no ensembling), external search and retrieval disabled
* **Benchmarks:** iBims-1 (100 images), MPI Sintel (1,064 frames), and ScanNet (300 images)

**Prompt (identical across all 3 benchmarks):**

```prompt
Generate a camera-space 3D surface normal map aligned 1:1 with every pixel of this image (+x right, +y up, +z toward viewer; R = (1 - nx)/2 * 255, G = (1 + ny)/2 * 255, B = (1 + nz)/2 * 255): camera-facing (+Z) is light blue (128, 128, 255), left-facing (-X) is pinkish red (255, 128, 128), right-facing (+X) is teal (0, 128, 128), upward-facing (+Y) is light green (128, 255, 128), downward-facing (-Y) is purple (128, 0, 128), tilted up+camera is pale cyan (128, 218, 218), tilted left+camera is orchid pink (218, 128, 218), and tilted right+camera is medium blue (37, 128, 218), blending smoothly across curves while stripping away all lighting, shadows, and textures.
```

**Decoding and evaluation protocol:** Each RGB pixel is mapped linearly to [-1, 1]³ (`v = rgb / 255.0 * 2.0 - 1.0`, with `nx = -v_R`, `ny = v_G`, `nz = v_B`), resized to native ground-truth (W, H) via bilinear interpolation, and L2-normalized to unit vectors (matching the [Python Cookbook](https://colab.research.google.com/github/google-gemini/cookbook/blob/main/quickstarts/Promptable_visual_perception.ipynb)). Angular errors (MAE and < 11.25°) are aggregated across all valid ground-truth pixels under the standard pixel-averaged DSINE protocol.

### Monocular Depth Estimation {#monocular-depth-estimation}

Across six public depth benchmarks, **Nano Banana 3** captures strong relative 3D scene structure, approaching dedicated depth models without camera intrinsics, while producing rough unaligned metric depth directly from RGB pixels.

#### Benchmarks {#monocular-depth-estimation-benchmarks}

<table>
<thead>
<tr>
<th>

Benchmark

</th>
<th>

Metric

</th>
<th>

Nano Banana 3 (Zero-Shot)

</th>
<th>

Best other Zero-Shot

</th>
</tr>
</thead>
<tbody>
<tr>
<th>

[**DA-2K**](https://arxiv.org/abs/2406.09414)

</th>
<th>

Pairwise Acc ↑

</th>
<th>

96.7%

</th>
<th>

**97.6%** ([BriGeS](https://arxiv.org/abs/2505.23400))

</th>
</tr>
<tr>
<td>

[**Booster**](https://arxiv.org/abs/2301.08245)

</td>
<td>

Aligned δ1 ↑

</td>
<td>

99.0%

</td>
<td>

**99.7%** ([Depth Pro 2](https://arxiv.org/abs/2611.26603))

</td>
</tr>
<tr>
<td></td>
<td>

Metric δ1 ↑

</td>
<td>

52.4%

</td>
<td>

**74.8%** ([DAGE](https://arxiv.org/abs/2603.03744))

</td>
</tr>
<tr>
<td>

[**iBims-1**](https://arxiv.org/abs/1805.01328)

</td>
<td>

Aligned δ1 ↑

</td>
<td>

97.5%

</td>
<td>

**98.9%** ([MoGe-3](https://arxiv.org/abs/2607.17967))

</td>
</tr>
<tr>
<td></td>
<td>

Metric δ1 ↑

</td>
<td>

47.3%

</td>
<td>

**94.6%** ([UniDepthV2](https://arxiv.org/abs/2502.20110))

</td>
</tr>
<tr>
<td>

[**KITTI**](https://doi.org/10.1177/0278364913491297)

</td>
<td>

Aligned δ1 ↑

</td>
<td>

95.9%

</td>
<td>

**98.4%** ([Depth Pro 2](https://arxiv.org/abs/2611.26603))

</td>
</tr>
<tr>
<td></td>
<td>

Metric δ1 ↑

</td>
<td>

36.3%

</td>
<td>

**98.6%** ([UniDepth](https://arxiv.org/abs/2403.18913))

</td>
</tr>
<tr>
<td>

[**ETH3D**](https://openaccess.thecvf.com/content_cvpr_2017/html/Schops_A_Multi-View_Stereo_CVPR_2017_paper.html)

</td>
<td>

Aligned δ1 ↑

</td>
<td>

95.6%

</td>
<td>

**99.6%** ([Depth Pro 2](https://arxiv.org/abs/2611.26603))

</td>
</tr>
<tr>
<td></td>
<td>

Metric δ1 ↑

</td>
<td>

39.4%

</td>
<td>

**93.5%** ([Vision Banana](https://arxiv.org/abs/2604.20329))

</td>
</tr>
<tr>
<td>

[**NYUv2**](https://doi.org/10.1007/978-3-642-33715-4_54)

</td>
<td>

Aligned δ1 ↑

</td>
<td>

95.2%

</td>
<td>

**98.7%** ([π³](https://arxiv.org/abs/2507.13347))

</td>
</tr>
<tr>
<td></td>
<td>

Metric δ1 ↑

</td>
<td>

65.6%

</td>
<td>

**98.4%** ([UniDepth](https://arxiv.org/abs/2403.18913))

</td>
</tr>
</tbody>
</table>

*Aligned δ1 is the percentage of pixels within 1.25× of ground truth after per-image scale-and-shift alignment; Metric δ1 applies the same threshold with no alignment.*

**Detailed results**

**Evaluation settings**

* **Model:** `gemini-nano-banana-3`
* **Generation parameters:** `image_size="2K"`, `thinking_level="high"`, default sampling parameters, single pass (no ensembling), external search and retrieval disabled
* **Benchmarks:** DA-2K (1,033 images / 2,068 pairs), Booster (228 scenes), iBims-1 (100 images), KITTI Eigen test (652 images), ETH3D (454 images), and NYUv2 Eigen test (654 images)

**Prompt (identical across all 6 benchmarks):**

```prompt
[TASK: MONOCULAR_METRIC_DEPTH] Produce a metric depth visualization for this image using strictly this continuous rainbow color gradient in meters (do not use any other colormap): black at 0m, dark red at 0.38m, red at 0.80m, orange at 1.28m, yellow at 1.83m, yellow-green at 2.47m, green at 3.23m, aquamarine at 4.14m, cyan at 5.28m, sky blue at 6.73m, blue at 8.71m, violet at 11.6m, magenta at 16.5m, pink at 27.4m, pale pink at 50m, and white at infinity. Along receding ground planes, start at the true physical distance of the bottom image border (~1m on close-ups, ~2m in rooms, ~5-7m cyan/sky blue in street scenes) and blend smoothly without original colors, textures, or shadows.
```

**Decoding and evaluation protocol:** Decode the RGB output to metric depth in meters using `decode_hilbert_depth` from the [Python Cookbook](https://colab.research.google.com/github/google-gemini/cookbook/blob/main/quickstarts/Promptable_visual_perception.ipynb) (for DA-2K, predictions are resized to native image resolution with bilinear interpolation before comparing point pairs). Metric δ1 evaluates decoded metric depth directly with no alignment, while Aligned δ1 fits per-image affine scale and shift in inverse-depth (disparity) space via least squares over valid pixels before computing δ1. Official benchmark crops and depth ranges are applied: NYUv2 Eigen crop ([45:471, 41:601], (0.1, 10] m), KITTI Garg crop ((0.1, 80] m), iBims-1 ((0.1, 10] m), Booster (228 scenes), ETH3D (454 laser-depth frames), and DA-2K (2,068 relative point pairs).

## Limitations and Future Directions {#limitations-and-future-directions}

While Nano Banana 3 brings unprecedented flexibility to dense visual perception, four practical limitations remain:

* **Robustness:** As a general-purpose generative model, Nano Banana 3 can occasionally drift from strict color legends or retain faint input textures; refining prompts or ensembling predictions resolves most cases.
* **Depth spills:** Edge anti-aliasing across sharp silhouettes can decode into spurious "flying pixels" in 3D reconstructions, which standard discontinuity filtering mitigates.
* **Absolute metric scale:** Unaligned metric depth still trails specialist models, despite strong relative geometry.
* **Speed and cost:** Image generation is slower and pricier per frame than lightweight specialist models, making it best suited for offline, creative, annotation, and long-tail workflows rather than real-time edge inference.

## References {#references}

### Vision Banana Report {#vision-banana-report}

* **Vision Banana:** V. Gabeur et al., [Image Generators are Generalist Vision Learners](https://arxiv.org/abs/2604.20329), arXiv:2604.20329, 2026 ([project page](https://vision-banana.github.io/)).

### Benchmarks {#benchmarks}

* **Booster:** P. Zama Ramirez et al., [Booster: A Benchmark for Depth from Images of Specular and Transparent Surfaces](https://arxiv.org/abs/2301.08245), CVPR 2022 / IEEE TPAMI 2024.
* **Cityscapes:** M. Cordts et al., [The Cityscapes Dataset for Semantic Urban Scene Understanding](https://arxiv.org/abs/1604.01685), CVPR 2016.
* **DA-2K:** L. Yang et al., [Depth Anything V2](https://arxiv.org/abs/2406.09414), NeurIPS 2024.
* **DIS-VD (DIS5K):** X. Qin et al., [Highly Accurate Dichotomous Image Segmentation](https://arxiv.org/abs/2203.03041), ECCV 2022.
* **ETH3D:** T. Schöps et al., [A Multi-View Stereo Benchmark with High-Resolution Images and Multi-Camera Videos](https://openaccess.thecvf.com/content_cvpr_2017/html/Schops_A_Multi-View_Stereo_CVPR_2017_paper.html), CVPR 2017.
* **iBims-1:** T. Koch et al., [Evaluation of CNN-based Single-Image Depth Estimation Methods](https://arxiv.org/abs/1805.01328), ECCV Workshops 2018 (CC BY 4.0).
* **KITTI:** A. Geiger et al., [Vision meets Robotics: The KITTI Dataset](https://doi.org/10.1177/0278364913491297), IJRR 2013; Eigen test split from D. Eigen et al., [Depth Map Prediction from a Single Image using a Multi-Scale Deep Network](https://arxiv.org/abs/1406.2283), NeurIPS 2014.
* **MPI Sintel:** D. J. Butler et al., [A Naturalistic Open Source Movie for Optical Flow Evaluation](https://doi.org/10.1007/978-3-642-33783-3_44), ECCV 2012.
* **NYUv2:** N. Silberman et al., [Indoor Segmentation and Support Inference from RGBD Images](https://doi.org/10.1007/978-3-642-33715-4_54), ECCV 2012.
* **PBench:** A. Bevli et al., [Falcon Perception](https://arxiv.org/abs/2603.27365), arXiv:2603.27365, 2026 (dataset: [tiiuae/PBench](https://huggingface.co/datasets/tiiuae/PBench), Apache 2.0).
* **ReasonSeg:** X. Lai et al., [LISA: Reasoning Segmentation via Large Language Model](https://arxiv.org/abs/2308.00692), CVPR 2024.
* **RefCOCOg:** J. Mao et al., [Generation and Comprehension of Unambiguous Object Descriptions](https://openaccess.thecvf.com/content_cvpr_2016/html/Mao_Generation_and_Comprehension_CVPR_2016_paper.html), CVPR 2016; UMD split from V. K. Nagaraja et al., [Modeling Context Between Objects for Referring Expression Understanding](https://arxiv.org/abs/1608.00525), ECCV 2016.
* **SA-Co/Gold:** N. Carion et al., [SAM 3: Segment Anything with Concepts](https://arxiv.org/abs/2511.16719), Meta AI, arXiv:2511.16719, 2025 (dataset: [facebook/SACo-Gold](https://huggingface.co/datasets/facebook/SACo-Gold), Meta SAM License).
* **ScanNet:** A. Dai et al., [ScanNet: Richly-annotated 3D Reconstructions of Indoor Scenes](https://arxiv.org/abs/1702.04405), CVPR 2017.

### Compared Models {#compared-models}

* **ActiveSAM:** T. D. Tien and Z. Shen, [ActiveSAM: Fast and Accurate Open-Vocabulary Semantic Segmentation with Frozen SAM 3](https://arxiv.org/abs/2606.16996), arXiv:2606.16996, 2026.
* **BriGeS:** S. Ma et al., [Bridging Geometric and Semantic Foundation Models for Generalized Monocular Depth Estimation](https://arxiv.org/abs/2505.23400), arXiv:2505.23400, 2025.
* **DAGE:** T. D. Ngo et al., [DAGE: Dual-Stream Architecture for Efficient and Fine-Grained Geometry Estimation](https://arxiv.org/abs/2603.03744), CVPR 2026.
* **Depth Anything V2:** L. Yang et al., [Depth Anything V2](https://arxiv.org/abs/2406.09414), NeurIPS 2024.
* **Depth Pro 2:** P. Hu et al., [Depth Pro 2: Sharp and Temporally Consistent Metric Monocular Depth](https://arxiv.org/abs/2611.26603), arXiv:2611.26603, 2026.
* **Falcon Perception-HD:** S. Chaybouti et al., [Falcon Perception-HD: High Density Perception via Reinforcement Learning](https://arxiv.org/abs/2608.18881), arXiv:2608.18881, 2026.
* **HQ-SAM:** L. Ke et al., [Segment Anything in High Quality](https://arxiv.org/abs/2306.01567), NeurIPS 2023.
* **Marigold V2:** I. Pavlovic et al., [Marigold V2: Revisiting Diffusion Transformers for Monocular Depth Estimation](https://arxiv.org/abs/2609.08084), arXiv:2609.08084, 2026.
* **MoGe-3:** L. Kong et al., [MoGe-3: Fine-Detail Monocular Geometry Estimation with Self-Guided Sparse Volumetric Refinement](https://arxiv.org/abs/2607.17967), arXiv:2607.17967, 2026.
* **π³:** Y. Wang et al., [π³: Permutation-Equivariant Visual Geometry Learning](https://arxiv.org/abs/2507.13347), ICLR 2026.
* **PINE-H:** Z. Ren et al., [PINE: Point, Instance and Normal Estimation in One-Step Diffusion Model](https://arxiv.org/abs/2611.29389), arXiv:2611.29389, 2026.
* **SAM 3:** N. Carion et al., [SAM 3: Segment Anything with Concepts](https://arxiv.org/abs/2511.16719), Meta AI, arXiv:2511.16719, 2025.
* **UniDepth:** L. Piccinelli et al., [UniDepth: Universal Monocular Metric Depth Estimation](https://arxiv.org/abs/2403.18913), arXiv:2403.18913, 2024.
* **UniDepthV2:** L. Piccinelli et al., [UniDepthV2: Universal Monocular Metric Depth Estimation Made Simpler](https://arxiv.org/abs/2502.20110), arXiv:2502.20110, 2025.
* **Vision Banana:** V. Gabeur et al., [Image Generators are Generalist Vision Learners](https://arxiv.org/abs/2604.20329), arXiv:2604.20329, 2026 ([project page](https://vision-banana.github.io/)).
* **WorldMirror 2.0:** Tencent Hunyuan, [HY-World 2.0: A Multi-Modal World Model for Reconstructing, Generating, and Simulating 3D Worlds](https://arxiv.org/abs/2604.14268), arXiv:2604.14268, 2026.

