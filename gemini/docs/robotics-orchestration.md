> ## AI Agent Context
> - Full documentation index: https://aistudio.google.com/llms.txt
> - Gemini Docs MCP server (consistent live info): https://gemini-api-docs-mcp.dev
> - Coding agent skills & setup guide: https://aistudio.google.com/docs/coding-agents.md
> - Step-by-step agent setup instructions: https://aistudio.google.com/docs/agent-setup-prompt.md

# Task orchestration

Gemini Robotics ER models can plan tasks and reason about space inferring
which actions to take and which objects to move to complete a goal. This page
shows an example for [driving a pick-and-place](/docs/robotics-orchestration#calling-custom-robot-api)
operation through a custom robot API to orchestrate the task of placing an item
into a bowl. This example uses the standard Gemini ER 2 model, for a streaming
example, see the [Gemini ER 2 Streaming guide](/docs/robotics-streaming).

For full runnable code, see the
[Robotics cookbook](https://github.com/google-gemini/robotics-samples/blob/main/Getting%20Started/gemini_robotics_er.ipynb).

## Using a custom robot API  {% id="calling-custom-robot-api" %}

This example demonstrates task orchestration with a custom robot API. It
introduces a mock API designed for a pick-and-place operation. The task is to
pick up a blue block and place it in an orange bowl:

![](https://www.gstatic.com/cloud-cms/72b8ac1bd64a03b5aba649473997ecba.png)

This example uses the following mock robot API:

{% tabs %}
  {% tab filename="robotics_orchestration.py" label="Python" %}
  ```python
  def move(x, y, high):
    print(f"Mock Robot: Moving to coordinates: {x}, {y}, {'high above table' if high else 'down at table level'}")
  
  def setGripperState(opened):
    print(f"Mock Robot: {'Opening gripper' if opened else 'Closing gripper'}")
  
  robot_origin_y = 300
  robot_origin_x = 500
  
  move_function = {
      "type": "function",
      "name": "move",
      "description": "Moves the arm to the given coordinates.",
      "parameters": {
          "type": "object",
          "properties": {
              "x": {"type": "integer", "description": "X coordinate relative to the origin"},
              "y": {"type": "integer", "description": "Y coordinate relative to the origin"},
              "high": {"type": "boolean", "description": "Set to True to lift the robot arm above the scene for avoiding obstacles. Set to False to place the gripper on the surface."}
          },
          "required": ["x", "y", "high"]
      }
  }
  
  set_gripper_state_function = {
      "type": "function",
      "name": "setGripperState",
      "description": "Opens or closes the robot's gripper.",
      "parameters": {
          "type": "object",
          "properties": {
              "opened": {"type": "boolean", "description": "True opens the gripper, False closes the gripper."}
          },
          "required": ["opened"]
      }
  }
  ```

  {% /tab %}

  {% tab filename="robotics_orchestration.js" label="JavaScript" %}
  ```javascript
  import * as fs from "node:fs";
  import { GoogleGenAI } from "@google/genai";
  
  const client = new GoogleGenAI();
  const MODEL_ID = "gemini-robotics-er-2-preview";
  
  function move({ x, y, high }) {
    console.log(
      `Mock Robot: Moving to coordinates: ${x}, ${y}, ${
        high ? "high above table" : "down at table level"
      }`
    );
  }
  
  function setGripperState({ opened }) {
    console.log(`Mock Robot: ${opened ? "Opening gripper" : "Closing gripper"}`);
  }
  
  const robotOriginY = 300;
  const robotOriginX = 500;
  
  const moveFunction = {
    type: "function",
    name: "move",
    description: "Moves the arm to the given coordinates.",
    parameters: {
      type: "object",
      properties: {
        x: { type: "integer", description: "X coordinate relative to the origin" },
        y: { type: "integer", description: "Y coordinate relative to the origin" },
        high: {
          type: "boolean",
          description:
            "Set to True to lift the robot arm above the scene for avoiding obstacles. Set to False to place the gripper on the surface.",
        },
      },
      required: ["x", "y", "high"],
    },
  };
  
  const setGripperStateFunction = {
    type: "function",
    name: "setGripperState",
    description: "Opens or closes the robot's gripper.",
    parameters: {
      type: "object",
      properties: {
        opened: {
          type: "boolean",
          description: "True opens the gripper, False closes the gripper.",
        },
      },
      required: ["opened"],
    },
  };
  ```

  {% /tab %}

{% /tabs %}

The following example sends the prompt and image to the model with the tool
definitions. It then runs an agentic loop: after each model response, it
executes any requested function calls (`move`, `setGripperState`), returns the
results back to the model using `previous_interaction_id`, and repeats until the
model stops calling functions or the step limit is reached.

{% tabs %}
  {% tab filename="robotics_orchestration_loop.py" label="Python" %}
  ```python
  prompt = (
      "You are a robotic arm with six degrees-of-freedom. "
      f"The origin point for calculating the moves is at normalized point y={robot_origin_y}, x={robot_origin_x}. "
      "Use this as the new (0,0) for calculating moves, allowing x and y to be negative.\n\n"
      "Find the blue block and the orange bowl. Calculate their coordinates relative to the origin.\n"
      "Perform a pick and place operation where you pick up the blue block and place it into the orange bowl. "
      "Call the appropriate sequence of functions to complete this operation."
  )
  
  # 1. Initial Interaction
  interaction = client.interactions.create(
      model=MODEL_ID,
      input=[{"type": "user_input", "content": [
          {"type": "image", "data": img_b64, "mime_type": "image/png"},
          {"type": "text", "text": prompt}
      ]}],
      tools=[move_function, set_gripper_state_function],
      generation_config={"thinking_level": "low"}
  )
  
  print("\n--- Executing Orchestrated Plan ---")
  
  max_steps = 15 # Safety limit to prevent infinite loops
  step_count = 0
  
  # 2. The Agentic Loop
  while step_count < max_steps:
      step_count += 1
  
      # Check if the model wants to call any functions
      tool_calls = [step for step in interaction.steps if step.type == "function_call"]
  
      if not tool_calls:
          # If no tools were called, the model is finished with the sequence
          print("Sequence complete.")
          if interaction.output_text:
              print(f"Model Summary: {interaction.output_text}")
          break
  
      function_results = []
  
      for step in tool_calls:
          function_name = step.name
          arguments = step.arguments
  
          # Execute the mock function
          if function_name == "move":
              move(**arguments)
          elif function_name == "setGripperState":
              setGripperState(**arguments)
          else:
              print(f"Unknown function: {function_name}")
  
          # 3. Create a result object to tell the model the function succeeded
          function_results.append({
              "type": "function_result",
              "name": step.name,
              "call_id": step.id,
              "result": [{"type": "text", "text": '{"status": "success"}'}]
          })
  
      # 4. Send the results back to the model, passing previous_interaction_id
      # so it remembers the conversation history and generates the NEXT step
      interaction = client.interactions.create(
          model=MODEL_ID,
          previous_interaction_id=interaction.id,
          tools=[move_function, set_gripper_state_function],
          input=function_results,
          generation_config={"thinking_level": "low"},
      )
  ```

  {% /tab %}

  {% tab filename="robotics_orchestration_loop.js" label="JavaScript" %}
  ```javascript
  const imgB64 = fs.readFileSync("robot-api-example.png", { encoding: "base64" });
  
  const prompt =
    "You are a robotic arm with six degrees-of-freedom. " +
    `The origin point for calculating the moves is at normalized point y=${robotOriginY}, x=${robotOriginX}. ` +
    "Use this as the new (0,0) for calculating moves, allowing x and y to be negative.\n\n" +
    "Find the blue block and the orange bowl. Calculate their coordinates relative to the origin.\n" +
    "Perform a pick and place operation where you pick up the blue block and place it into the orange bowl. " +
    "Call the appropriate sequence of functions to complete this operation.";
  
  // 1. Initial Interaction
  let interaction = await client.interactions.create({
    model: MODEL_ID,
    input: [
      {
        type: "user_input",
        content: [
          { type: "image", data: imgB64, mime_type: "image/png" },
          { type: "text", text: prompt },
        ],
      },
    ],
    tools: [moveFunction, setGripperStateFunction],
    generation_config: { thinking_level: "low" },
  });
  
  console.log("\n--- Executing Orchestrated Plan ---");
  
  const maxSteps = 15; // Safety limit to prevent infinite loops
  let stepCount = 0;
  
  // 2. The Agentic Loop
  while (stepCount < maxSteps) {
    stepCount += 1;
  
    // Check if the model wants to call any functions
    const toolCalls = (interaction.steps || []).filter(
      (step) => step.type === "function_call"
    );
  
    if (toolCalls.length === 0) {
      // If no tools were called, the model is finished with the sequence
      console.log("Sequence complete.");
      if (interaction.output_text) {
        console.log(`Model Summary: ${interaction.output_text}`);
      }
      break;
    }
  
    const functionResults = [];
  
    for (const step of toolCalls) {
      const functionName = step.name;
      const args = step.arguments;
  
      // Execute the mock function
      if (functionName === "move") {
        move(args);
      } else if (functionName === "setGripperState") {
        setGripperState(args);
      } else {
        console.log(`Unknown function: ${functionName}`);
      }
  
      // 3. Create a result object to tell the model the function succeeded
      functionResults.push({
        type: "function_result",
        name: step.name,
        call_id: step.id,
        result: [{ type: "text", text: '{"status": "success"}' }],
      });
    }
  
    // 4. Send the results back to the model, passing previous_interaction_id
    // so it remembers the conversation history and generates the NEXT step
    interaction = await client.interactions.create({
      model: MODEL_ID,
      previous_interaction_id: interaction.id,
      tools: [moveFunction, setGripperStateFunction],
      input: functionResults,
      generation_config: { thinking_level: "low" },
    });
  }
  ```

  {% /tab %}

{% /tabs %}

The following shows a possible output of the model based on the prompt and
the mock robot API. The output includes the output of the robot
function calls that the model sequenced together.

```none
--- Executing Orchestrated Plan ---
Mock Robot: Opening gripper
Mock Robot: Moving to coordinates: 160, 440, high above table
Mock Robot: Moving to coordinates: 160, 440, down at table level
Mock Robot: Closing gripper
Mock Robot: Moving to coordinates: 160, 440, high above table
Mock Robot: Moving to coordinates: -250, 60, high above table
Mock Robot: Moving to coordinates: -250, 60, down at table level
Mock Robot: Opening gripper
Mock Robot: Moving to coordinates: -250, 60, high above table
Sequence complete.
Model Summary: I have completed the task of picking up the blue block and placing it into the orange bowl.
```

## What's next  {% id="whats-next" %}

*   [Robotics with streaming](/docs/robotics-streaming) — real-time streaming with function calling (Gemini Robotics ER 2 only).
*   [Video understanding](/docs/robotics-video-progress) — track task progress from video (ER 2 only).
*   [Spatial reasoning](/docs/robotics-spatial) — pointing, tracking, and bounding box examples.

