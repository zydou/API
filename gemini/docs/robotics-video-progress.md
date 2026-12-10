> ## AI Agent Context
> - Full documentation index: https://aistudio.google.com/llms.txt
> - Gemini Docs MCP server (consistent live info): https://gemini-api-docs-mcp.dev
> - Coding agent skills & setup guide: https://aistudio.google.com/docs/coding-agents.md
> - Step-by-step agent setup instructions: https://aistudio.google.com/docs/agent-setup-prompt.md

# Video understanding

{% callout type="note" %}
  Video understanding requires Gemini Robotics ER 2
  (`gemini-robotics-er-2-preview`). It is not available on ER 1.6.

{% /callout %}

Gemini Robotics ER 2 can track task progress from continuous video feeds using
two capabilities:

*   Moment finding: identifies the precise timestamp where a key event occurs.
*   Progress classification: assigns each video to one of five completion
    brackets (0–20%, 20–40%, 40–60%, 60–80%, 80–100%).

## Moment finding  {% id="moment-finding" %}

Moment finding identifies the exact video frame where a critical event occurs —
for example, when a cup is full or a knot is tied. Robots use this to verify
success, sequence steps, and trigger corrections.

The following example prompt asks the model to identify the completion moment
for a given task in a video:

{% tabs %}
  {% tab filename="robotics_moment_finding.py" label="Python" %}
  ```python
  from google import genai
  
  client = genai.Client()
  
  uploaded_file = client.files.upload(file="task_video.mp4")
  
  prompt = """
  At what timestamp (in seconds) does the task reach successful completion?
  Return a JSON object: {"completion_time_seconds": <float>}.
  If the task is not completed, return {"completion_time_seconds": null}.
  """
  
  interaction = client.interactions.create(
      model="gemini-robotics-er-2-preview",
      input=[
          {
              "type": "video",
              "uri": uploaded_file.uri,
              "mime_type": uploaded_file.mime_type
          },
          {"type": "text", "text": prompt}
      ],
  )
  
  print(interaction.output_text)
  ```

  {% /tab %}

  {% tab filename="robotics_moment_finding.js" label="JavaScript" %}
  ```javascript
  import { GoogleGenAI } from "@google/genai";
  
  const client = new GoogleGenAI();
  
  let uploadedFile = await client.files.upload({ file: "task_video.mp4" });
  while (uploadedFile.state === "PROCESSING") {
    await new Promise((resolve) => setTimeout(resolve, 5000));
    uploadedFile = await client.files.get({ name: uploadedFile.name });
  }
  if (uploadedFile.state === "FAILED") {
    throw new Error("Video processing failed.");
  }
  
  const prompt = `
  At what timestamp (in seconds) does the task reach successful completion?
  Return a JSON object: {"completion_time_seconds": <float>}.
  If the task is not completed, return {"completion_time_seconds": null}.
  `;
  
  const interaction = await client.interactions.create({
    model: "gemini-robotics-er-2-preview",
    input: [
      {
        type: "video",
        uri: uploadedFile.uri,
        mime_type: uploadedFile.mimeType,
      },
      { type: "text", text: prompt },
    ],
  });
  
  console.log(interaction.output_text);
  ```

  {% /tab %}

{% /tabs %}

The following shows example frames from a moment-finding video, with the
model identifying the task completion timestamp:

![](https://www.gstatic.com/cloud-cms/0d2c507f7f0c9e70b859bd31bf829b9e.png)

## Progress classification  {% id="progress-classification" %}

Progress classification assigns a video to one of five completion brackets:
0–20%, 20–40%, 40–60%, 60–80%, or 80–100%. This gives robots real-time
situational awareness so they can adjust actions or retry failed steps without
restarting an entire workflow.

The following example prompt asks the model to classify the current progress
level from a video:

{% tabs %}
  {% tab filename="robotics_progress_classification.py" label="Python" %}
  ```python
  from google import genai
  
  client = genai.Client()
  
  uploaded_file = client.files.upload(file="task_video.mp4")
  
  prompt = """
  Watch this video and classify the task progress level at the final frame.
  Return a JSON object with the progress bracket:
  {"progress_level": "0-20" | "20-40" | "40-60" | "60-80" | "80-100"}.
  """
  
  interaction = client.interactions.create(
      model="gemini-robotics-er-2-preview",
      input=[
          {
              "type": "video",
              "uri": uploaded_file.uri,
              "mime_type": uploaded_file.mime_type
          },
          {"type": "text", "text": prompt}
      ],
  )
  
  print(interaction.output_text)
  ```

  {% /tab %}

  {% tab filename="robotics_progress_classification.js" label="JavaScript" %}
  ```javascript
  import { GoogleGenAI } from "@google/genai";
  
  const client = new GoogleGenAI();
  
  let uploadedFile = await client.files.upload({ file: "task_video.mp4" });
  while (uploadedFile.state === "PROCESSING") {
    await new Promise((resolve) => setTimeout(resolve, 5000));
    uploadedFile = await client.files.get({ name: uploadedFile.name });
  }
  if (uploadedFile.state === "FAILED") {
    throw new Error("Video processing failed.");
  }
  
  const prompt = `
  Watch this video and classify the task progress level at the final frame.
  Return a JSON object with the progress bracket:
  {"progress_level": "0-20" | "20-40" | "40-60" | "60-80" | "80-100"}.
  `;
  
  const interaction = await client.interactions.create({
    model: "gemini-robotics-er-2-preview",
    input: [
      {
        type: "video",
        uri: uploadedFile.uri,
        mime_type: uploadedFile.mimeType,
      },
      { type: "text", text: prompt },
    ],
  });
  
  console.log(interaction.output_text);
  ```

  {% /tab %}

{% /tabs %}

The following shows example frames from a progress classification video, with
the model assigning a progress bracket:

![](https://www.gstatic.com/cloud-cms/4c93b6e1b473ca3307b8ceeaabef7e63.png)

## Examples  {% id="full-examples" %}

For full runnable examples including multi-step task tracking, see the
[Robotics cookbook](https://github.com/google-gemini/robotics-samples/blob/main/Getting%20Started/gemini_robotics_er.ipynb).

## What's next  {% id="whats-next" %}

*   [Live API for robotics](/docs/robotics-streaming) — real-time bidirectional streaming.
*   [Task orchestration](/docs/robotics-orchestration) — long-horizon tasks with spatial reasoning.
*   [Gemini Robotics ER overview](/docs/robotics-overview) — model comparison and capabilities.

