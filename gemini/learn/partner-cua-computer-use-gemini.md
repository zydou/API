> ## AI Agent Context
> - Full documentation index: https://aistudio.google.com/llms.txt
> - Gemini Docs MCP server (consistent live info): https://gemini-api-docs-mcp.dev
> - Coding agent skills & setup guide: https://aistudio.google.com/docs/coding-agents.md
> - Step-by-step agent setup instructions: https://aistudio.google.com/docs/agent-setup-prompt.md

# Computer use with Gemini and Cua Driver

Start building with Gemini — Generate a Gemini API key in two clicks on the free-of-cost tier. — [Get API key](/apikey)

### Before you start {#before-you-start}

* macOS 14+, Windows, or Linux
* A Gemini API key
* Cua Driver 0.35.2 or later
* Python 3.10+ or Node.js 20+

Related guides

[Gemini Interactions API](/docs/interactions) — Multi-turn agent state & tool loops

[Function calling guide](/docs/function-calling) — Structured tool schemas in Gemini

[Antigravity MCP setup](https://antigravity.google/docs/mcp) — Local MCP configuration & allow rules

[Cua Driver on GitHub](https://github.com/trycua/cua/tree/main/libs/cua-driver) — trycua/cua open-source repository

## Overview {#overview}

This guide shows you how to build a Gemini agent that operates real desktop apps on your computer while you keep working. [Cua Driver](https://cua.ai/docs/cua-driver) reads each app through its accessibility tree and screenshots, and sends clicks and keystrokes to that app in the background, so your keyboard, pointer, and focus stay yours.

### Choose how you want to connect Gemini to Cua Driver: {#choose-how-you-want-to-connect-gemini-to-cua-driver}

[Connect in Antigravity](/learn/partner-cua-computer-use-gemini#connect-cua-driver-in-antigravity) — Add Cua Driver as a local MCP server and let the Antigravity agent drive desktop apps with no application code. Jump to Antigravity setup

[Build a custom SDK loop](/learn/partner-cua-computer-use-gemini#build-a-custom-loop-with-the-interactions-api) — Use the google-genai SDK and Cua Driver's typed tools with the Interactions API in about 100 lines of code. Jump to custom SDK loop

## What you'll build {#what-you-ll-build}

An agent that takes a task in plain language, such as "add the people in this PDF to Contacts", and completes it in native apps in the background. While it works, you keep typing in another app. Nothing jumps to the front, and none of your keystrokes go to the agent's app.

The same approach works for any app with an accessibility tree: native apps, Electron apps, and browsers on macOS, Windows, and Linux.

## Set up Cua Driver {#set-up-cua-driver}

1. **Export your Gemini API key**

   Create an API key in [Google AI Studio](/apikey) and set `GEMINI_API_KEY` in the terminal session you plan to use. This walkthrough uses macOS 14 or later (for Windows and Linux commands, see Next steps below).

   ```bash
   export GEMINI_API_KEY="YOUR_API_KEY"
   ```

2. **Install Cua Driver**

   Run the installer script to install Cua Driver 0.35.2 or later.

   ```bash
   /bin/bash -c "$(curl -fsSL https://cua.ai/driver/install.sh)"
   ```

3. **Grant macOS accessibility and screen permissions**

   Request the permissions Cua Driver needs to inspect and operate background apps. When macOS prompts you, choose **Open System Settings** and turn on **CuaDriver** under **Accessibility** and **Screen & System Audio Recording**. On macOS 26, also choose **Allow** when asked to access your screen directly.

   ```bash
   cua-driver permissions grant
   ```

4. **Check permission status**

   Verify that both Accessibility and Screen Recording report as granted.

   ```bash
   cua-driver permissions status
   ```


## Connect Cua Driver in Antigravity {#connect-cua-driver-in-antigravity}

1. **Install the Antigravity CLI**

   [Antigravity](https://antigravity.google/docs/home) runs Gemini agents with local MCP servers, and the desktop app, IDE, and CLI share one MCP configuration. Install `agy` 1.1.16 or later (`agy mcp` requires 1.1.16+, and `modelProvider` requires 1.1.13+). To sign in with your Gemini API key instead of a Google Account, set `"modelProvider": "gemini"` in step 3.

   ```bash
   curl -fsSL https://antigravity.google/cli/install.sh | bash
   ```

2. **Register Cua Driver as a local MCP server**

   Write the server entry to `~/.gemini/config/mcp_config.json` and confirm it shows as `enabled`. If you prefer to edit that file manually, run `cua-driver mcp-config --client antigravity` to print the JSON block.

   ```bash
   agy mcp add cua-driver "$(command -v cua-driver)" mcp
   agy mcp list

   # Output:
   # NAME        TYPE   STATUS   COMMAND/URL
   # cua-driver  stdio  enabled  /Users/you/.local/bin/cua-driver mcp
   ```

3. **Allow Cua Driver tool calls automatically**

   Add an allow rule to `~/.gemini/antigravity-cli/settings.json` so Antigravity does not prompt before every Cua Driver action. It still asks before running unapproved shell commands.

   ```json
   {
     "modelProvider": "gemini",
     "permissions": {
       "allow": ["mcp(cua-driver/*)"]
     }
   }
   ```

4. **Start Antigravity and assign a background task**

   Launch `agy` with `--model gemini-4-carbon-low`, restrict it to `cua-driver` tools, and note that you are using the computer. For non-interactive runs, pass `-p` (print mode denies tools not on your allow list and explains why on `stderr`).

   ```prompt
   Use only the cua-driver tools. In Contacts, open Daniel Reyes and add this note
   to his card: "Met at the Design Systems Meetup booth." Save the card. Work in
   the background; I'm using the computer.
   ```

   Or run non-interactively in print mode:

   ```bash
   agy --model gemini-4-carbon-low -p "Use only the cua-driver tools. List the windows that are open right now."
   ```


## Build a custom loop with the Interactions API {#build-a-custom-loop-with-the-interactions-api}

1. **Install the Gemini and Cua Driver SDKs**

   To control the prompt, tool set, and execution loop yourself, pair Gemini's [Interactions API](/docs/interactions) with Cua Driver's typed Python (3.10+) or TypeScript (Node.js 20+) SDK. On macOS, also enable Accessibility and Screen Recording for your terminal app in System Settings.

   ```bash
   # Python
   pip install google-genai cua-driver

   # TypeScript
   npm install @google/genai @trycua/cua-driver
   ```

2. **Save the desktop agent script below**

   Save the implementation shown right below these steps as `gemini_cua_agent.py` (or the TypeScript tab as `gemini-cua-agent.ts`). The loop connects three parts:

3. **Run the script on a desktop task**

   Pass any plain-language desktop task on the command line while your target apps are open.

   ```bash
   # Python
   python gemini_cua_agent.py "Add each person in signups.pdf (open in Preview) to Contacts."

   # TypeScript
   npx tsx gemini-cua-agent.ts "Add each person in signups.pdf (open in Preview) to Contacts."
   ```


**Desktop agent implementation**

Python

```python
"""Save as `gemini_cua_agent.py`.

A minimal Gemini agent that operates desktop apps in the background with Cua Driver.

Gemini plans through the Interactions API; Cua Driver's typed Python SDK runs
each tool call in this process. The user can keep working while it runs.

    pip install google-genai cua-driver
    export GEMINI_API_KEY=...            # from https://aistudio.google.com/apikey
    python gemini_cua_agent.py "Add each person in signups.pdf (open in Preview) to Contacts"
"""

from __future__ import annotations

import argparse
import asyncio
import json
import os
import time

from cua_driver import CuaDriver
from google import genai

MODEL = os.environ.get("GEMINI_MODEL", "gemini-4-carbon")

# A focused subset of Cua Driver's tools. Fewer tools means shorter prompts
# and fewer wrong turns. This example expects its apps to be open already; add
# "launch_app" if the agent should open apps itself. Batch tools are added
# automatically when the installed Cua Driver offers them.
TOOLS = [
    "list_apps",
    "list_windows",
    "get_window_state",
    "click",
    "type_text",
    "set_value",
    "press_key",
    "hotkey",
    "scroll",
    "invoke_menu",
    "verify_state",
]
OPTIONAL_TOOLS = ["run_steps", "run_script"]

SYSTEM_INSTRUCTION = """\
You operate macOS apps through Cua Driver tools while the user keeps working
on the same computer.

- Stay in the background. Don't bring windows to the front, and keep the
  default background delivery for every action.
- Find the apps you need with list_apps and list_windows.
- Before acting on a window, call get_window_state(pid, window_id) and use the
  element_token values from that snapshot. Take a fresh snapshot after any
  change; old tokens go stale.
- Prefer accessibility actions (element_token, set_value, invoke_menu) over
  pixel coordinates.
- Check the result of each change in a fresh snapshot before moving on.
- When the task is done, reply with a short summary and call no more tools.
"""

TIMEOUT_S = 20 * 60  # Thinking plus long outputs can take minutes per call.


def to_function(tool: dict) -> dict:
    """Map one Cua Driver tool to a Gemini function declaration."""
    return {
        "type": "function",
        "name": tool["name"],
        "description": tool["description"],
        "parameters": tool["inputSchema"],
    }


def to_result(call, result) -> dict:
    """Map a Cua Driver ToolResult to a Gemini function_result input."""
    content = [{"type": "text", "text": result.text or "ok"}]
    if result.structured_json:  # IDs, element tokens and other details
        content.append({"type": "text", "text": result.structured_json})
    content += [
        {"type": "image", "mime_type": image.mime_type, "data": image.data_base64}
        for image in result.images
    ]
    return {
        "type": "function_result",
        "name": call.name,
        "call_id": call.id,
        "result": content,
        "is_error": result.is_error,
    }


async def run(task: str, max_turns: int, thinking_level: str) -> str:
    client = genai.Client()
    driver = CuaDriver.create()
    try:
        catalog = json.loads(await driver.list_tools_json())["tools"]
        wanted = set(TOOLS + OPTIONAL_TOOLS)
        tools = [to_function(t) for t in catalog if t["name"] in wanted]

        request = dict(
            model=MODEL,
            tools=tools,
            system_instruction=SYSTEM_INSTRUCTION,
            generation_config={"thinking_level": thinking_level},
            timeout=TIMEOUT_S,
        )
        interaction = await client.aio.interactions.create(input=task, **request)

        for turn in range(1, max_turns + 1):
            calls = [s for s in interaction.steps or [] if s.type == "function_call"]
            if not calls:
                return interaction.output_text or ""

            results = []
            for call in calls:
                started = time.monotonic()
                result = await driver.call_tool(call.name, json.dumps(call.arguments))
                status = "error" if result.is_error else "ok"
                args = json.dumps(call.arguments)[:100]
                print(f"[{turn}] {call.name} {args} -> {status} ({time.monotonic() - started:.1f}s)")
                results.append(to_result(call, result))

            interaction = await client.aio.interactions.create(
                input=results, previous_interaction_id=interaction.id, **request
            )
        return f"Stopped after {max_turns} turns."
    finally:
        await driver.shutdown()


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("task")
    parser.add_argument("--max-turns", type=int, default=100)
    parser.add_argument(
        "--thinking-level",
        default="low",
        choices=["minimal", "low", "medium", "high"],
    )
    args = parser.parse_args()
    print(asyncio.run(run(args.task, args.max_turns, args.thinking_level)))


if __name__ == "__main__":
    main()
```

TypeScript

```typescript
// Save as `gemini-cua-agent.ts`.
//
// A minimal Gemini agent that operates desktop apps in the background with Cua Driver.
//
//   npm install @google/genai @trycua/cua-driver
//   export GEMINI_API_KEY=...
//   npx tsx gemini-cua-agent.ts "Add each person in signups.pdf (open in Preview) to Contacts"

import { GoogleGenAI } from "@google/genai";
import { CuaDriver } from "@trycua/cua-driver";

const MODEL = process.env.GEMINI_MODEL ?? "gemini-4-carbon";

// This example expects its apps to be open; add "launch_app" to let the agent open apps.
const TOOLS = new Set([
  "list_apps", "list_windows", "get_window_state",
  "click", "type_text", "set_value", "press_key", "hotkey", "scroll",
  "invoke_menu", "verify_state",
  "run_steps", "run_script", // used when the installed Cua Driver offers them
]);

const SYSTEM_INSTRUCTION = `You operate macOS apps through Cua Driver tools while the user keeps working on the same computer.
- Stay in the background. Don't bring windows to the front, and keep the default background delivery.
- Find the apps you need with list_apps and list_windows.
- Before acting on a window, call get_window_state(pid, window_id) and use element_token values from that snapshot.
- Prefer accessibility actions (element_token, set_value, invoke_menu) over pixel coordinates.
- Check each change in a fresh snapshot. When done, reply with a short summary and call no more tools.`;

const TIMEOUT_MS = 20 * 60 * 1000;

async function run(task: string, maxTurns = 100): Promise<string> {
  const ai = new GoogleGenAI({});
  const driver = CuaDriver.create(undefined);
  try {
    const catalog = JSON.parse(await driver.listToolsJson()).tools as Array<{
      name: string; description: string; inputSchema: object;
    }>;
    const tools = catalog
      .filter((t) => TOOLS.has(t.name))
      .map((t) => ({
        type: "function" as const,
        name: t.name,
        description: t.description,
        parameters: t.inputSchema,
      }));

    const request = {
      model: MODEL,
      tools,
      system_instruction: SYSTEM_INSTRUCTION,
      generation_config: { thinking_level: "low" as const },
    };
    let interaction = await ai.interactions.create(
      { ...request, input: task }, { timeout: TIMEOUT_MS },
    );

    for (let turn = 1; turn <= maxTurns; turn++) {
      const calls = (interaction.steps ?? []).filter((s) => s.type === "function_call");
      if (calls.length === 0) return interaction.output_text ?? "";

      const results = [];
      for (const call of calls) {
        const result = await driver.callTool(call.name, JSON.stringify(call.arguments));
        console.log(`[${turn}] ${call.name} ${JSON.stringify(call.arguments).slice(0, 100)} -> ${result.isError ? "error" : "ok"}`);
        results.push({
          type: "function_result" as const,
          name: call.name,
          call_id: call.id,
          is_error: result.isError,
          result: [
            { type: "text" as const, text: result.text || "ok" },
            // IDs, element tokens and other details
            ...(result.structuredJson ? [{ type: "text" as const, text: result.structuredJson }] : []),
            ...result.images.map((image) => ({
              type: "image" as const,
              mime_type: image.mimeType,
              data: image.dataBase64,
            })),
          ],
        });
      }
      interaction = await ai.interactions.create(
        { ...request, input: results, previous_interaction_id: interaction.id },
        { timeout: TIMEOUT_MS },
      );
    }
    return `Stopped after ${maxTurns} turns.`;
  } finally {
    await driver.shutdown();
    // shutdown() drains the runtime; this releases the native handle.
    (driver as unknown as { uniffiDestroy(): void }).uniffiDestroy();
  }
}

console.log(await run(process.argv[2] ?? "List the apps that are running."));
```

## Example: add sign-ups to Contacts while you type {#example-add-sign-ups-to-contacts-while-you-type}

1. **Open Preview and Contacts**

   Suppose you want to add booth sign-ups from a PDF into Contacts while writing a status update in TextEdit. Download [signups.pdf](https://storage.googleapis.com/generativeai-downloads/learn/signups.pdf), open it in Preview, and open Contacts so both target apps are running.

2. **Start the background Contacts task**

   Run the agent and instruct it to stay in the background while you keep typing in TextEdit.

   ```bash
   python gemini_cua_agent.py "The PDF signups.pdf is open in Preview. Add each
   person in its table to Contacts as a new contact with their first name, last
   name, company and email. Contacts is already open. Work in the background: I'm
   typing in TextEdit, so don't bring any window to the front. When all three
   contacts are saved, tell me what you added."
   ```

3. **Keep typing in TextEdit and check the summary**

   Switch to TextEdit and keep typing. The agent reads the table from Preview's screenshot and accessibility tree, creates each card from Contacts' File menu, fills fields by element token, verifies each saved card in a fresh snapshot, and prints a summary when finished:

   ```text
   [1] list_windows {"session": "contacts_task"} -> ok (0.1s)
   [2] get_window_state {"window_id": 861, "session": "contacts_task", "pid": 39179} -> ok (0.4s)
   [3] invoke_menu {"pid": 39181, "session": "contacts_task", "window_id": 860, "path": ["File", "New Card"]} -> ok (0.5s)
   [5] set_value {"session": "contacts_task", "value": "Okafor", "pid": 39181, "element_token": "s00000003:7"} -> ok (1.1s)

   I have added and saved all three people from signups.pdf into Contacts in the background:
   1. Maya Okafor, Northwind Labs (maya.okafor@example.com)
   2. Daniel Reyes, Bluefin Studio (daniel.reyes@example.com)
   3. Priya Shah, Lumen Health (priya.shah@example.com)
   ```


[Gemini and Cua Driver background desktop automation demo](https://storage.googleapis.com/generativeai-downloads/learn/gemini_cua_driver_demo.mp4) — Screen recording: Gemini operates Contacts in the background while the user continues typing notes in TextEdit (52 seconds, sped up).

## Tips for Gemini desktop agents {#tips-for-gemini-desktop-agents}

* **Give each call room.** With thinking on, a single Gemini call can take a while, and a long plan or large output can take minutes. Set the request timeout to at least 20 minutes (`timeout=20 * 60` in Python), and give the whole task its own wall-clock budget instead of a short per-call limit.
* **Match thinking to the step.** Most UI steps are routine, so `thinking_level: "low"` keeps the loop responsive. Raise it to `"high"` when the task needs real planning, such as reconciling two documents.
* **Keep observations lean.** `get_window_state` returns the window's accessibility tree (both structured elements and a compact Markdown tree) plus a screenshot. When the agent only needs fresh element tokens, pass `include_screenshot: false` to skip the image.
* **Prefer accessibility actions.** `set_value`, `invoke_menu`, and clicks by `element_token` work on background windows and do not depend on pixel coordinates.
* **Batch steps to cut round trips.** `run_steps` and `run_script` are enabled by default since 0.35 and run several actions in one tool call.
* **Send only what is new.** With `previous_interaction_id`, Gemini keeps conversation state on the server so each turn sends only the new function results.
* **Offer a focused tool set.** Cua Driver has more than 50 tools (see the [MCP tool reference](https://cua.ai/docs/reference/cua-driver/mcp-tools)). Offering about a dozen desktop tools keeps prompts short and choices clear; add `browser_*` tools when the task is in a web page.
* **Keep risky actions supervised.** Run unattended agents in a separate OS user account or virtual machine, and keep purchases, messages, deletions, and credentials out of unattended tasks.

## Next steps: Windows, Linux, and shared computers {#next-steps-windows-linux-and-shared-computers}

Cua Driver also runs on Windows 10 and 11 and on x86_64 Linux desktops (X11 or XWayland with AT-SPI 2) using the same MCP server and SDKs; see the [Cua Driver quickstart](https://cua.ai/docs/cua-driver/quickstart) for platform details. When using the custom SDK script, update "macOS apps" in `SYSTEM_INSTRUCTION` to match your platform. For team workflows, [Cua Spaces](https://cua.ai/spaces) provides shared virtual computers that teammates and agents can observe together.

On Windows (PowerShell), install and start Cua Driver with:

```none
irm https://cua.ai/driver/install.ps1 | iex
cua-driver autostart kick
```

On Linux (Bash), install and start the local server with:

```bash
/bin/bash -c "$(curl -fsSL https://cua.ai/driver/install.sh)"
cua-driver serve
```

Start building desktop agents with Gemini — Get a Gemini API key in Google AI Studio and connect Gemini to native desktop apps with Cua Driver. — [Get API key](/apikey)

