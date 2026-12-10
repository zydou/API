> ## AI Agent Context
> - Full documentation index: https://aistudio.google.com/llms.txt
> - Gemini Docs MCP server (consistent live info): https://gemini-api-docs-mcp.dev
> - Coding agent skills & setup guide: https://aistudio.google.com/docs/coding-agents.md
> - Step-by-step agent setup instructions: https://aistudio.google.com/docs/agent-setup-prompt.md

# Agentic vision

Gemini Robotics ER models can write and execute Python code to manipulate
images and apply logic before answering. This page covers code execution
examples: object detection with zoom and crop, instrument reading, fluid
measurement, circuit board reading, and image annotation.

To adapt these examples to your own use case, replace the prompt text and the
uploaded image file with your own. You can also adjust the requested JSON
schema in the prompt to match the output structure your application needs, or
add a `system_instruction` to enforce output format and precision.

For full runnable code, see the
[Robotics cookbook](https://github.com/google-gemini/robotics-samples/blob/main/Getting%20Started/gemini_robotics_er.ipynb).

## Thinking level  {% id="thinking-level" %}

You can control the thinking level of the model to trade latency for accuracy.
Spatial tasks like object detection perform well with a low thinking level.
Complex tasks like counting or weight estimation benefit from a higher thinking
level.

The following example sets the thinking level to `high` for a complex counting
task:

{% tabs %}
  {% tab filename="robotics_thinking.py" label="Python" %}
  ```python
  from google import genai
  
  client = genai.Client()
  
  uploaded_file = client.files.upload(file="scene.jpeg")
  
  interaction = client.interactions.create(
      model="gemini-robotics-er-2-preview",
      input=[
          {
              "type": "image",
              "uri": uploaded_file.uri,
              "mime_type": uploaded_file.mime_type
          },
          {"type": "text", "text": "Identify and count all objects on the table."}
      ],
      generation_config={
          "thinking_level": "high"  # Use "minimal" or "low" for faster spatial tasks
      }
  )
  
  print(interaction.output_text)
  ```

  {% /tab %}

  {% tab filename="robotics_thinking.js" label="JavaScript" %}
  ```javascript
  import { GoogleGenAI } from "@google/genai";
  
  const client = new GoogleGenAI();
  
  const uploadedFile = await client.files.upload({ file: "scene.jpeg" });
  
  const interaction = await client.interactions.create({
    model: "gemini-robotics-er-2-preview",
    input: [
      {
        type: "image",
        uri: uploadedFile.uri,
        mime_type: uploadedFile.mimeType,
      },
      { type: "text", text: "Identify and count all objects on the table." },
    ],
    generation_config: {
      thinking_level: "high", // Use "minimal" or "low" for faster spatial tasks
    },
  });
  
  console.log(interaction.output_text);
  ```

  {% /tab %}

{% /tabs %}

See [Thinking](/docs/thinking) for details.

## Object detection (zoom and crop)  {% id="agentic-object-detection" %}

The following example uses code execution to zoom and crop an
image for a clearer view when detecting objects and returning bounding boxes.

{% tabs %}
  {% tab filename="robotics_zoom_crop.py" label="Python" %}
  ```python
  from google import genai
  
  client = genai.Client()
  
  uploaded_file = client.files.upload(file="sorting.jpeg")
  
  prompt = """
  Return JSON in the format {label: val, y: val, x: val, y2: val, x2: val} for
  the compostable objects in this scene. Please Zoom and crop the image for a
  clearer view. Return an annotated image of the final result with the bounding
  boxes drawn on it to the API caller as a part of your process.
  """
  
  interaction = client.interactions.create(
      model="gemini-robotics-er-2-preview",
      input=[
          {
              "type": "image",
              "uri": uploaded_file.uri,
              "mime_type": uploaded_file.mime_type
          },
          {"type": "text", "text": prompt}
      ],
      tools=[{"type": "code_execution"}]
  )
  
  print(interaction.output_text)
  ```

  {% /tab %}

  {% tab filename="robotics_zoom_crop.js" label="JavaScript" %}
  ```javascript
  import { GoogleGenAI } from "@google/genai";
  
  const client = new GoogleGenAI();
  
  const uploadedFile = await client.files.upload({ file: "sorting.jpeg" });
  
  const prompt = `
  Return JSON in the format {label: val, y: val, x: val, y2: val, x2: val} for
  the compostable objects in this scene. Please Zoom and crop the image for a
  clearer view. Return an annotated image of the final result with the bounding
  boxes drawn on it to the API caller as a part of your process.
  `;
  
  const interaction = await client.interactions.create({
    model: "gemini-robotics-er-2-preview",
    input: [
      {
        type: "image",
        uri: uploadedFile.uri,
        mime_type: uploadedFile.mimeType,
      },
      { type: "text", text: prompt },
    ],
    tools: [{ type: "code_execution" }],
  });
  
  console.log(interaction.output_text);
  ```

  {% /tab %}

{% /tabs %}

The model output would be similar to the following json response:

```json
[
  {"label": "compostable", "y": 256, "x": 482, "y2": 295, "x2": 546},
  {"label": "compostable", "y": 317, "x": 478, "y2": 350, "x2": 542},
  {"label": "compostable", "y": 586, "x": 556, "y2": 668, "x2": 595},
  {"label": "compostable", "y": 463, "x": 669, "y2": 511, "x2": 718},
  {"label": "compostable", "y": 178, "x": 565, "y2": 250, "x2": 609}
]
```

The following image displays the boxes returned from the model.

![](https://www.gstatic.com/cloud-cms/47f1db31ee649b09753e1a54748a0155.png)

## Read an analog gauge and apply logic  {% id="reading-gauge" %}

The following example demonstrates how to use the model to read an analog gauge
and perform time calculations. It uses a system instruction to enforce a JSON
output.

{% tabs %}
  {% tab filename="robotics_gauge.py" label="Python" %}
  ```python
  from google import genai
  
  client = genai.Client()
  
  uploaded_file = client.files.upload(file="gauge.jpeg")
  
  interaction = client.interactions.create(
      model="gemini-robotics-er-2-preview",
      system_instruction="Be precise. When JSON is requested, reply with ONLY that JSON (no preface, no code block).",
      input=[
          {
              "type": "image",
              "uri": uploaded_file.uri,
              "mime_type": uploaded_file.mime_type
          },
          {"type": "text", "text": """Read the current value from this gauge. Then, calculate how long
          it will take at the current rate for the value to reach maximum.
          Reply in JSON: {"current_value": val, "max_value": val,
          "time_to_max_minutes": val}"""}
      ],
      tools=[{"type": "code_execution"}]
  )
  
  print(interaction.output_text)
  ```

  {% /tab %}

  {% tab filename="robotics_gauge.js" label="JavaScript" %}
  ```javascript
  import { GoogleGenAI } from "@google/genai";
  
  const client = new GoogleGenAI();
  
  const uploadedFile = await client.files.upload({ file: "gauge.jpeg" });
  
  const interaction = await client.interactions.create({
    model: "gemini-robotics-er-2-preview",
    system_instruction:
      "Be precise. When JSON is requested, reply with ONLY that JSON (no preface, no code block).",
    input: [
      {
        type: "image",
        uri: uploadedFile.uri,
        mime_type: uploadedFile.mimeType,
      },
      {
        type: "text",
        text: `Read the current value from this gauge. Then, calculate how long
          it will take at the current rate for the value to reach maximum.
          Reply in JSON: {"current_value": val, "max_value": val,
          "time_to_max_minutes": val}`,
      },
    ],
    tools: [{ type: "code_execution" }],
  });
  
  console.log(interaction.output_text);
  ```

  {% /tab %}

{% /tabs %}

## Measure fluid in a container  {% id="measuring-fluid" %}

The following example demonstrates how to use code execution to measure the
level of fluid in a container.

{% tabs %}
  {% tab filename="robotics_fluid.py" label="Python" %}
  ```python
  from google import genai
  
  client = genai.Client()
  
  uploaded_file = client.files.upload(file="fluid.jpeg")
  
  interaction = client.interactions.create(
      model="gemini-robotics-er-2-preview",
      system_instruction="Be precise. When JSON is requested, reply with ONLY that JSON (no preface, no code block).",
      input=[
          {
              "type": "image",
              "uri": uploaded_file.uri,
              "mime_type": uploaded_file.mime_type
          },
          {"type": "text", "text": """Measure the amount of fluid in the container. Reply in JSON:
          {"fluid_level_ml": val, "container_capacity_ml": val,
          "percentage_full": val}"""}
      ],
      tools=[{"type": "code_execution"}]
  )
  
  print(interaction.output_text)
  ```

  {% /tab %}

  {% tab filename="robotics_fluid.js" label="JavaScript" %}
  ```javascript
  import { GoogleGenAI } from "@google/genai";
  
  const client = new GoogleGenAI();
  
  const uploadedFile = await client.files.upload({ file: "fluid.jpeg" });
  
  const interaction = await client.interactions.create({
    model: "gemini-robotics-er-2-preview",
    system_instruction:
      "Be precise. When JSON is requested, reply with ONLY that JSON (no preface, no code block).",
    input: [
      {
        type: "image",
        uri: uploadedFile.uri,
        mime_type: uploadedFile.mimeType,
      },
      {
        type: "text",
        text: `Measure the amount of fluid in the container. Reply in JSON:
          {"fluid_level_ml": val, "container_capacity_ml": val,
          "percentage_full": val}`,
      },
    ],
    tools: [{ type: "code_execution" }],
  });
  
  console.log(interaction.output_text);
  ```

  {% /tab %}

{% /tabs %}

## Read markings on a circuit board  {% id="reading-circuit-board" %}

The following example demonstrates how to use code execution to read the
markings on a circuit board.

{% tabs %}
  {% tab filename="robotics_circuit_board.py" label="Python" %}
  ```python
  from google import genai
  
  client = genai.Client()
  
  uploaded_file = client.files.upload(file="circuit_board.jpeg")
  
  interaction = client.interactions.create(
      model="gemini-robotics-er-2-preview",
      system_instruction="Be precise. When JSON is requested, reply with ONLY that JSON (no preface, no code block).",
      input=[
          {
              "type": "image",
              "uri": uploaded_file.uri,
              "mime_type": uploaded_file.mime_type
          },
          {"type": "text", "text": """Read all visible component labels and markings on this circuit
          board. Reply in JSON: {"components": [{"label": val,
          "location": [y, x]}]}"""}
      ],
      tools=[{"type": "code_execution"}]
  )
  
  print(interaction.output_text)
  ```

  {% /tab %}

  {% tab filename="robotics_circuit_board.js" label="JavaScript" %}
  ```javascript
  import { GoogleGenAI } from "@google/genai";
  
  const client = new GoogleGenAI();
  
  const uploadedFile = await client.files.upload({ file: "circuit_board.jpeg" });
  
  const interaction = await client.interactions.create({
    model: "gemini-robotics-er-2-preview",
    system_instruction:
      "Be precise. When JSON is requested, reply with ONLY that JSON (no preface, no code block).",
    input: [
      {
        type: "image",
        uri: uploadedFile.uri,
        mime_type: uploadedFile.mimeType,
      },
      {
        type: "text",
        text: `Read all visible component labels and markings on this circuit
          board. Reply in JSON: {"components": [{"label": val,
          "location": [y, x]}]}`,
      },
    ],
    tools: [{ type: "code_execution" }],
  });
  
  console.log(interaction.output_text);
  ```

  {% /tab %}

{% /tabs %}

![](https://www.gstatic.com/cloud-cms/ff8225012208552392922fd97916c147.png)

## Image annotation  {% id="image-annotation" %}

The following example demonstrates how to use code execution to annotate an
image (e.g., drawing arrows for disposal instructions) and return the modified
image.

{% tabs %}
  {% tab filename="robotics_annotation.py" label="Python" %}
  ```python
  from google import genai
  
  client = genai.Client()
  
  # Load your image
  uploaded_file = client.files.upload(file="sorting.jpeg")
  
  prompt = """
  Look at this image and return it as an annotated version using arrows of
  different colors to represent which items should go in which bins for
  disposal. You must return the final image to the API caller.
  """
  
  interaction = client.interactions.create(
      model="gemini-robotics-er-2-preview",
      input=[
          {
              "type": "image",
              "uri": uploaded_file.uri,
              "mime_type": uploaded_file.mime_type
          },
          {"type": "text", "text": prompt}
      ],
      tools=[{"type": "code_execution"}]
  )
  
  print(interaction.output_text)
  ```

  {% /tab %}

  {% tab filename="robotics_annotation.js" label="JavaScript" %}
  ```javascript
  import { GoogleGenAI } from "@google/genai";
  
  const client = new GoogleGenAI();
  
  // Load your image
  const uploadedFile = await client.files.upload({ file: "sorting.jpeg" });
  
  const prompt = `
  Look at this image and return it as an annotated version using arrows of
  different colors to represent which items should go in which bins for
  disposal. You must return the final image to the API caller.
  `;
  
  const interaction = await client.interactions.create({
    model: "gemini-robotics-er-2-preview",
    input: [
      {
        type: "image",
        uri: uploadedFile.uri,
        mime_type: uploadedFile.mimeType,
      },
      { type: "text", text: prompt },
    ],
    tools: [{ type: "code_execution" }],
  });
  
  console.log(interaction.output_text);
  ```

  {% /tab %}

{% /tabs %}

The following is an example image input.

![](https://www.gstatic.com/cloud-cms/d0fa4b3ba6a7af62eb10a2130cee364c.png)

The model output would be similar to the following:

```none
The annotated image shows the suggested disposal locations for the items on the table:
- **Green bin (Compost/Organic)**: Green chili, red chili, grapes, and cherries.
- **Blue bin (Recycling)**: Yellow crushed can and plastic container.
- **Black bin (Trash)**: Chocolate bar wrapper, Welch's packet, and white tissue.
```

## What's next  {% id="whats-next" %}

*   [Task orchestration](/docs/robotics-orchestration) — long-horizon tasks with custom robot APIs.
*   [Robotics with streaming](/docs/robotics-streaming) — real-time bidirectional streaming (Gemini Robotics ER 2 only).
*   [Video understanding](/docs/robotics-video-progress) — moment finding and progress classification (Gemini Robotics ER 2 only).

