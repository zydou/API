> ## AI Agent Context
> - Full documentation index: https://aistudio.google.com/llms.txt
> - Gemini Docs MCP server (consistent live info): https://gemini-api-docs-mcp.dev
> - Coding agent skills & setup guide: https://aistudio.google.com/docs/coding-agents.md
> - Step-by-step agent setup instructions: https://aistudio.google.com/docs/agent-setup-prompt.md

# Getting started with the Gemini Decisions API

Ready to build with Gemini Decision 2? — Create a Gemini API key in Google AI Studio on the free-of-cost tier. — [Get API key](/apikey)

Official resources

[Decisions API documentation](/docs/decisions-api) — Schemas, criteria tips, Python, JS, and REST

[Gemini Decision 2 model](/docs/models/gemini-decision-2) — Capabilities, pricing, and rate limits

[Decisions Playground](/apps/bundled/gemini-decisions-api-playground?fullscreenApplet=true) — Test questions interactively and export code

[Dynamic tool retrieval](/learn/dynamic-tool-retrieval-gemini-api) — Client-side tool filtering with Decision 2

The [Gemini Decisions API](/docs/decisions-api), powered by [Gemini Decision 2](/docs/models/gemini-decision-2), evaluates typed questions in a single forward pass and returns calibrated probabilities and confidence scores directly.

With the Decisions API, you can:

* Route support tickets, queries, or agent turns to the right queue, model, or tool.
* Run dozens of safety, compliance, or policy checks in parallel over one input.
* Score photos, PDFs, audio, or video against a rubric without separate OCR or transcription steps.

## How it works {#how-it-works}

Each request sends one shared `input` and a map of up to 1,000 independent `questions`. The shared input uses the same content block format as the [Interactions API](/docs/interactions-overview) and can combine text, serialized JSON, PDFs, images, audio, and video up to 262,144 tokens.

![Animated diagram showing multimodal inputs and typed questions flowing into Gemini Decision and returning calibrated answers with zero output tokens](https://www.gstatic.com/cloud-cms/dd687a7da9f24e5567d8d87c8ea1cb33.gif)

* Questions run in parallel and stay isolated from each other in a single forward pass with zero output tokens.
* Every answer returns a value and a `confidence` score from 0 to 1. Use the value to pick an action and `confidence` to automate or escalate.
* Keep each question atomic and combine answers with normal `if` statements in code.

<table>
<thead>
<tr>
<th>

Question type

</th>
<th>

Goal

</th>
<th>

Key outputs

</th>
<th>

Limits

</th>
</tr>
</thead>
<tbody>
<tr>
<th>

`noul` (yes/no)

</th>
<th>

Check whether a statement holds

</th>
<th>

`noul` (0 to 1), `confidence`

</th>
<th>

Optional true and false criteria

</th>
</tr>
<tr>
<td>

`choice`

</td>
<td>

Pick one option from a fixed list

</td>
<td>

`choice`, `probabilities`, `confidence`

</td>
<td>

2 to 255 options

</td>
</tr>
<tr>
<td>

`score`

</td>
<td>

Rate input on an ordered rubric

</td>
<td>

`score`, `probabilities`, `legend`, `confidence`

</td>
<td>

2 to 255 levels (2 to 10 recommended)

</td>
</tr>
</tbody>
</table>

## The three question types {#the-three-question-types}

Each example below shows calibrated probabilities and request schemas for `POST /v1beta/decisions` using `gemini-decision-2`.

### Yes or no (noul) {#yes-or-no-noul}

Use `noul` for binary gates such as damage inspection, voice sentiment escalation, or agent confirmation checks.

Robot arm

*Question:* Did the robot place the mug cleanly?

Yes · noul 0.95 — Clean placement: robot lowers the ceramic mug onto the cork coaster and retracts cleanly. — ![Robot arm smoothly lowering a cobalt-blue ceramic mug onto a cork coaster and retracting cleanly](https://www.gstatic.com/cloud-cms/39db96b2b8edf9a66b7f4316b4165de4.webp)

No · noul 0.07 — Failed placement: gripper catches the rim off-center and leaves the mug tipped on its side. — ![Robot gripper closing off-center on a ceramic mug rim and tipping it over on its side](https://www.gstatic.com/cloud-cms/09f9c8bde128b1b3f123e1b3eb8b52e8.webp)

Python

```python
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})

result = client.decisions.create(
    model="gemini-decision-2",
    input=[
        {"type": "video", "uri": "https://example.com/robot-place-mug.mp4", "mime_type": "video/mp4", "resolution": "low"},
    ],
    questions={
        "clean_placement": {
            "type": "noul",
            "instructions": "Did the robot place the mug cleanly?",
        },
    },
)

ans = result.answers["clean_placement"]
print(f"P(clean)={ans.noul:.2f} confidence={ans.confidence:.2f}")
```

JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const ai = new GoogleGenAI({ apiVersion: "v1beta" });

const result = await ai.decisions.create({
  model: "gemini-decision-2",
  input: [
    { type: "video", uri: "https://example.com/robot-place-mug.mp4", mime_type: "video/mp4", resolution: "low" },
  ],
  questions: {
    clean_placement: {
      type: "noul",
      instructions: "Did the robot place the mug cleanly?",
    },
  },
});

const ans = result.answers?.clean_placement;
if (ans?.type === "noul") console.log(`P(clean)=${ans.noul} confidence=${ans.confidence}`);
```

REST

```bash
curl -X POST "https://generativelanguage.googleapis.com/v1beta/decisions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemini-decision-2",
    "input": [
      {
        "type": "video",
        "uri": "https://example.com/robot-place-mug.mp4",
        "mime_type": "video/mp4",
        "resolution": "low"
      }
    ],
    "questions": {
      "clean_placement": {
        "type": "noul",
        "instructions": "Did the robot place the mug cleanly?"
      }
    }
  }'
```

Parcel damage

*Question:* Does this delivery photo show parcel damage?

Yes · noul 0.94 — Crushed cardboard box with ripped flaps exposing bubble wrap inside. — ![Crushed parcel with ripped open flaps exposing bubble wrap](https://www.gstatic.com/cloud-cms/c2d861f88003cc74bc8b6dd50ff67ce7.webp)

No · noul 0.08 — Intact sealed cardboard box resting cleanly on a doorstep mat. — ![Intact sealed cardboard box on coir mat](https://www.gstatic.com/cloud-cms/d06aeffe2db5dac46fcc755c49f15826.webp)

Python

```python
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})

result = client.decisions.create(
    model="gemini-decision-2",
    input=[
        {"type": "image", "uri": "https://example.com/delivery-photo.jpg", "mime_type": "image/jpeg", "resolution": "low"},
    ],
    questions={
        "parcel_damage": {
            "type": "noul",
            "instructions": "Does this delivery photo show parcel damage?",
        },
    },
)

ans = result.answers["parcel_damage"]
print(f"P(damaged)={ans.noul:.2f} confidence={ans.confidence:.2f}")
```

JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const ai = new GoogleGenAI({ apiVersion: "v1beta" });

const result = await ai.decisions.create({
  model: "gemini-decision-2",
  input: [
    { type: "image", uri: "https://example.com/delivery-photo.jpg", mime_type: "image/jpeg", resolution: "low" },
  ],
  questions: {
    parcel_damage: {
      type: "noul",
      instructions: "Does this delivery photo show parcel damage?",
    },
  },
});

const ans = result.answers?.parcel_damage;
if (ans?.type === "noul") console.log(`P(damaged)=${ans.noul} confidence=${ans.confidence}`);
```

REST

```bash
curl -X POST "https://generativelanguage.googleapis.com/v1beta/decisions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemini-decision-2",
    "input": [
      {
        "type": "image",
        "uri": "https://example.com/delivery-photo.jpg",
        "mime_type": "image/jpeg",
        "resolution": "low"
      }
    ],
    "questions": {
      "parcel_damage": {
        "type": "noul",
        "instructions": "Does this delivery photo show parcel damage?"
      }
    }
  }'
```

Voice tone

*Question:* Does the user sound angry?

Yes · noul 0.95

“Are you kidding me?! This is the third time your courier left my package in a puddle and nobody is fixing it!”

[Play clip (6.0s)](https://www.gstatic.com/cloud-cms/d07cb6726c719de061eaa573c89d6324.mp3)

No · noul 0.04

“Hi there! Just calling to thank your driver for tucking the box under the porch roof before the rain started.”

[Play clip (6.6s)](https://www.gstatic.com/cloud-cms/e74f7ae009249146706e367e4166c405.mp3)

Python

```python
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})

result = client.decisions.create(
    model="gemini-decision-2",
    input=[
        {"type": "audio", "uri": "https://example.com/support-call.mp3", "mime_type": "audio/mpeg"},
    ],
    questions={
        "sounds_angry": {
            "type": "noul",
            "instructions": "Does the user sound angry?",
        },
    },
)

ans = result.answers["sounds_angry"]
print(f"P(angry)={ans.noul:.2f} confidence={ans.confidence:.2f}")
```

JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const ai = new GoogleGenAI({ apiVersion: "v1beta" });

const result = await ai.decisions.create({
  model: "gemini-decision-2",
  input: [
    { type: "audio", uri: "https://example.com/support-call.mp3", mime_type: "audio/mpeg" },
  ],
  questions: {
    sounds_angry: {
      type: "noul",
      instructions: "Does the user sound angry?",
    },
  },
});

const ans = result.answers?.sounds_angry;
if (ans?.type === "noul") console.log(`P(angry)=${ans.noul} confidence=${ans.confidence}`);
```

REST

```bash
curl -X POST "https://generativelanguage.googleapis.com/v1beta/decisions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemini-decision-2",
    "input": [
      {
        "type": "audio",
        "uri": "https://example.com/support-call.mp3",
        "mime_type": "audio/mpeg"
      }
    ],
    "questions": {
      "sounds_angry": {
        "type": "noul",
        "instructions": "Does the user sound angry?"
      }
    }
  }'
```

### Pick one option (choice) {#pick-one-option-choice}

Use `choice` to route requests across 2 to 255 fixed categories and get normalized probabilities for every option.

Call router

*Question:* Which department should handle this phone call?

Billing · 0.98

“I am not seeing my previous payment in my latest statement. Can someone check my invoice?”

[Play call (6.1s)](https://www.gstatic.com/cloud-cms/3ff840b56e68cadd8d0a4c33980d143c.mp3)

Shipping · 1.00

“My overnight shipment shows delivered on the tracker, but nothing arrived at reception.”

[Play call (5.4s)](https://www.gstatic.com/cloud-cms/39e4684ad3d20182bbd57a5a5820cf7c.mp3)

IT · 0.99

“I am having trouble resetting my account password, and the two-factor code keeps failing.”

[Play call (6.8s)](https://www.gstatic.com/cloud-cms/2ad7620000396ad9194b116498647be6.mp3)

Sales · 0.98

“We'd like to upgrade from fifteen to sixty Enterprise seats and need an annual quote.”

[Play call (4.6s)](https://www.gstatic.com/cloud-cms/0df23f262d952a4c26dde4bd53ec785c.mp3)

Python

```python
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})

result = client.decisions.create(
    model="gemini-decision-2",
    input=[
        {"type": "audio", "uri": "https://example.com/inbound-call.mp3", "mime_type": "audio/mpeg"},
    ],
    questions={
        "department": {
            "type": "choice",
            "instructions": "Which department should handle this phone call?",
            "criteria": {
                "billing": "Payments, invoices, and statements.",
                "it": "Password resets, 2FA, and account access.",
                "shipping": "Deliveries, tracking, and missing packages.",
                "sales": "Plan upgrades, seats, and enterprise quotes.",
            },
        },
    },
)

ans = result.answers["department"]
print(ans.choice, ans.probabilities)
```

JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const ai = new GoogleGenAI({ apiVersion: "v1beta" });

const result = await ai.decisions.create({
  model: "gemini-decision-2",
  input: [
    { type: "audio", uri: "https://example.com/inbound-call.mp3", mime_type: "audio/mpeg" },
  ],
  questions: {
    department: {
      type: "choice",
      instructions: "Which department should handle this phone call?",
      criteria: {
        billing: "Payments, invoices, and statements.",
        it: "Password resets, 2FA, and account access.",
        shipping: "Deliveries, tracking, and missing packages.",
        sales: "Plan upgrades, seats, and enterprise quotes.",
      },
    },
  },
});

const ans = result.answers?.department;
if (ans?.type === "choice") console.log(ans.choice, ans.probabilities);
```

REST

```bash
curl -X POST "https://generativelanguage.googleapis.com/v1beta/decisions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemini-decision-2",
    "input": [
      {
        "type": "audio",
        "uri": "https://example.com/inbound-call.mp3",
        "mime_type": "audio/mpeg"
      }
    ],
    "questions": {
      "department": {
        "type": "choice",
        "instructions": "Which department should handle this phone call?",
        "criteria": {
          "billing": "Payments, invoices, and statements.",
          "it": "Password resets, 2FA, and account access.",
          "shipping": "Deliveries, tracking, and missing packages.",
          "sales": "Plan upgrades, seats, and enterprise quotes."
        }
      }
    }
  }'
```

Browser action

*Question:* Which action should the browser agent take next?

Click primary CTA · 1.00 — Checkout summary with the primary Complete order button ready. — ![Checkout summary with highlighted primary Complete order button](https://www.gstatic.com/cloud-cms/6643e282ce6baec0b8c20d12dabcc52d.webp)

Dismiss overlay · 0.99 — Article page blocked by a cookie settings modal with a close button. — ![Article page blocked by cookie modal with highlighted close button](https://www.gstatic.com/cloud-cms/d7e859a9c60a213209333eaac36551d7.webp)

Fill required field · 1.00 — Signup form highlighting an empty required Work email input. — ![Signup form highlighting empty required Work email input field](https://www.gstatic.com/cloud-cms/12086ea98876e59e4e309b6db05131dd.webp)

Escalate to human · 1.00 — Hardware security key 2FA prompt requiring human handoff. — ![Hardware security key 2FA verification prompt requiring human handoff](https://www.gstatic.com/cloud-cms/5fc947864068e1c9851c093094ab6536.webp)

Python

```python
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})

result = client.decisions.create(
    model="gemini-decision-2",
    input=[
        {"type": "image", "uri": "https://example.com/checkout-screen.png", "mime_type": "image/png", "resolution": "medium"},
    ],
    questions={
        "next_action": {
            "type": "choice",
            "instructions": "Which action should the browser agent take next?",
            "criteria": {
                "click_primary_cta": "Proceed by clicking the main button.",
                "dismiss_overlay": "Close a modal, cookie banner, or popup.",
                "fill_required_field": "Enter missing input before continuing.",
                "escalate_to_human": "CAPTCHA, payment auth, or ambiguous state.",
            },
        },
    },
)

print(result.answers["next_action"].choice)
```

JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const ai = new GoogleGenAI({ apiVersion: "v1beta" });

const result = await ai.decisions.create({
  model: "gemini-decision-2",
  input: [
    { type: "image", uri: "https://example.com/checkout-screen.png", mime_type: "image/png", resolution: "medium" },
  ],
  questions: {
    next_action: {
      type: "choice",
      instructions: "Which action should the browser agent take next?",
      criteria: {
        click_primary_cta: "Proceed by clicking the main button.",
        dismiss_overlay: "Close a modal, cookie banner, or popup.",
        fill_required_field: "Enter missing input before continuing.",
        escalate_to_human: "CAPTCHA, payment auth, or ambiguous state.",
      },
    },
  },
});

const ans = result.answers?.next_action;
if (ans?.type === "choice") console.log(ans.choice);
```

REST

```bash
curl -X POST "https://generativelanguage.googleapis.com/v1beta/decisions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemini-decision-2",
    "input": [
      {
        "type": "image",
        "uri": "https://example.com/checkout-screen.png",
        "mime_type": "image/png",
        "resolution": "medium"
      }
    ],
    "questions": {
      "next_action": {
        "type": "choice",
        "instructions": "Which action should the browser agent take next?",
        "criteria": {
          "click_primary_cta": "Proceed by clicking the main button.",
          "dismiss_overlay": "Close a modal, cookie banner, or popup.",
          "fill_required_field": "Enter missing input before continuing.",
          "escalate_to_human": "CAPTCHA, payment auth, or ambiguous state."
        }
      }
    }
  }'
```

Claim triage

*Question:* Which claims adjuster should inspect this photo?

Auto collision · 1.00 — Silver sedan with rear bumper corner dent and scuff marks. — ![Silver sedan with visible dent and scuff marks on rear bumper corner](https://www.gstatic.com/cloud-cms/32e58c8d72664305f25bf3fbdcadee90.webp)

Windshield glass · 1.00 — Star-shaped spiderweb rock chip crack on front windshield glass. — ![Star-shaped spiderweb rock chip crack on car windshield glass](https://www.gstatic.com/cloud-cms/553100269d1dc66fa07c68d162ff9171.webp)

Water & roof · 1.00 — Ceiling drywall showing brown-ringed water leak stain and peeling paint. — ![Residential ceiling drywall showing brown-ringed water leak stain and peeling paint](https://www.gstatic.com/cloud-cms/07686a00754326ff91be548d1f6be0c8.webp)

Tire & roadside · 1.00 — Car parked on asphalt shoulder with a completely flat deflated tire. — ![Car parked on asphalt shoulder with completely flat deflated tire](https://www.gstatic.com/cloud-cms/7a54a2d2edac805526a620f7005ea92d.webp)

Python

```python
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})

result = client.decisions.create(
    model="gemini-decision-2",
    input=[
        {"type": "image", "uri": "https://example.com/claim-photo.jpg", "mime_type": "image/jpeg", "resolution": "low"},
    ],
    questions={
        "adjuster": {
            "type": "choice",
            "instructions": "Which claims adjuster should inspect this photo?",
            "criteria": {
                "auto_collision": "Body panels, bumpers, or frame damage.",
                "windshield_glass": "Cracked or shattered auto glass.",
                "water_and_roof": "Leaks, flooding, or roof damage.",
                "tire_and_roadside": "Flat tires, rims, or towing needs.",
            },
        },
    },
)

ans = result.answers["adjuster"]
print(ans.choice, round(ans.confidence, 2))
```

JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const ai = new GoogleGenAI({ apiVersion: "v1beta" });

const result = await ai.decisions.create({
  model: "gemini-decision-2",
  input: [
    { type: "image", uri: "https://example.com/claim-photo.jpg", mime_type: "image/jpeg", resolution: "low" },
  ],
  questions: {
    adjuster: {
      type: "choice",
      instructions: "Which claims adjuster should inspect this photo?",
      criteria: {
        auto_collision: "Body panels, bumpers, or frame damage.",
        windshield_glass: "Cracked or shattered auto glass.",
        water_and_roof: "Leaks, flooding, or roof damage.",
        tire_and_roadside: "Flat tires, rims, or towing needs.",
      },
    },
  },
});

const ans = result.answers?.adjuster;
if (ans?.type === "choice") console.log(ans.choice, ans.confidence);
```

REST

```bash
curl -X POST "https://generativelanguage.googleapis.com/v1beta/decisions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemini-decision-2",
    "input": [
      {
        "type": "image",
        "uri": "https://example.com/claim-photo.jpg",
        "mime_type": "image/jpeg",
        "resolution": "low"
      }
    ],
    "questions": {
      "adjuster": {
        "type": "choice",
        "instructions": "Which claims adjuster should inspect this photo?",
        "criteria": {
          "auto_collision": "Body panels, bumpers, or frame damage.",
          "windshield_glass": "Cracked or shattered auto glass.",
          "water_and_roof": "Leaks, flooding, or roof damage.",
          "tire_and_roadside": "Flat tires, rims, or towing needs."
        }
      }
    }
  }'
```

### Rate on a scale (score) {#rate-on-a-scale-score}

Use `score` to grade inputs on an ordered rubric starting at 0, returning a continuous probability-weighted score alongside per-level probabilities.

Resume fit

*Question:* How strongly does this resume match the role? (0 Weak · 1 Partial · 2 Strong)

1.98 / 2 · Strong fit — Elena Vance · 8 yrs infra — Spanner, Paxos, Raft, Go, C++, Kubernetes at 1.2M QPS. Levels: 0.00 / 0.02 / 0.98.

0.93 / 2 · Partial fit — Marcus Chen · 4 yrs product — Postgres, Redis, TypeScript, Node.js checkout API migration. Levels: 0.13 / 0.81 / 0.06.

0.03 / 2 · Weak fit — Devon Brooks · 1 yr firmware — STM32, CAN bus, bare-metal C, RTOS motor control loops. Levels: 0.97 / 0.03 / 0.00.

Python

```python
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})

result = client.decisions.create(
    model="gemini-decision-2",
    input=[
        {"type": "text", "text": "Role: Staff Distributed Systems Engineer (Spanner, Go, Kubernetes).\n"},
        {"type": "document", "uri": "https://example.com/candidate-resume.pdf", "mime_type": "application/pdf"},
    ],
    questions={
        "resume_fit": {
            "type": "score",
            "instructions": "How strongly does this resume match the role?",
            "criteria": [
                "Weak fit",
                "Partial fit",
                "Strong fit",
            ],
        },
    },
)

ans = result.answers["resume_fit"]
print(f"score={ans.score:.2f}/2 probabilities={ans.probabilities}")
```

JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const ai = new GoogleGenAI({ apiVersion: "v1beta" });

const result = await ai.decisions.create({
  model: "gemini-decision-2",
  input: [
    { type: "text", text: "Role: Staff Distributed Systems Engineer (Spanner, Go, Kubernetes).\n" },
    { type: "document", uri: "https://example.com/candidate-resume.pdf", mime_type: "application/pdf" },
  ],
  questions: {
    resume_fit: {
      type: "score",
      instructions: "How strongly does this resume match the role?",
      criteria: ["Weak fit", "Partial fit", "Strong fit"],
    },
  },
});

const ans = result.answers?.resume_fit;
if (ans?.type === "score") console.log(ans.score, ans.probabilities);
```

REST

```bash
curl -X POST "https://generativelanguage.googleapis.com/v1beta/decisions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemini-decision-2",
    "input": [
      {
        "type": "text",
        "text": "Role: Staff Distributed Systems Engineer (Spanner, Go, Kubernetes).\n"
      },
      {
        "type": "document",
        "uri": "https://example.com/candidate-resume.pdf",
        "mime_type": "application/pdf"
      }
    ],
    "questions": {
      "resume_fit": {
        "type": "score",
        "instructions": "How strongly does this resume match the role?",
        "criteria": [
          "Weak fit",
          "Partial fit",
          "Strong fit"
        ]
      }
    }
  }'
```

RAG grounding

*Question:* How well is the draft answer grounded in the source? (0 Ungrounded · 1 Partial · 2 Grounded)

1.94 / 2 · Grounded — Pro plan storage & overage — Draft matches the 500 GB limit and $0.08/GB overage rate verbatim. Levels: 0.01 / 0.04 / 0.95.

0.91 / 2 · Partial — EU-West maintenance window — Gets Sunday 02:00–04:00 UTC right, but invents a database upgrade cause. Levels: 0.12 / 0.85 / 0.03.

0.04 / 2 · Ungrounded — API key rotation policy — Invents 14-day auto-rotation and backup emails absent from the source. Levels: 0.96 / 0.04 / 0.00.

Python

```python
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})

result = client.decisions.create(
    model="gemini-decision-2",
    input=(
        "Source: Pro plan includes 500 GB storage; overages bill at $0.08/GB.\n"
        "Draft: Your Pro plan comes with 500 GB of storage, and extra usage is $0.08 per GB."
    ),
    questions={
        "grounding": {
            "type": "score",
            "instructions": "How well is the draft answer grounded in the source?",
            "criteria": [
                "Ungrounded",
                "Partial support",
                "Fully grounded",
            ],
        },
    },
)

ans = result.answers["grounding"]
print(f"score={ans.score:.2f}/2 confidence={ans.confidence:.2f}")
```

JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const ai = new GoogleGenAI({ apiVersion: "v1beta" });

const result = await ai.decisions.create({
  model: "gemini-decision-2",
  input:
    "Source: Pro plan includes 500 GB storage; overages bill at $0.08/GB.\n" +
    "Draft: Your Pro plan comes with 500 GB of storage, and extra usage is $0.08 per GB.",
  questions: {
    grounding: {
      type: "score",
      instructions: "How well is the draft answer grounded in the source?",
      criteria: ["Ungrounded", "Partial support", "Fully grounded"],
    },
  },
});

const ans = result.answers?.grounding;
if (ans?.type === "score") console.log(ans.score, ans.confidence);
```

REST

```bash
curl -X POST "https://generativelanguage.googleapis.com/v1beta/decisions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemini-decision-2",
    "input": "Source: Pro plan includes 500 GB storage; overages bill at $0.08/GB.\nDraft: Your Pro plan comes with 500 GB of storage, and extra usage is $0.08 per GB.",
    "questions": {
      "grounding": {
        "type": "score",
        "instructions": "How well is the draft answer grounded in the source?",
        "criteria": [
          "Ungrounded",
          "Partial support",
          "Fully grounded"
        ]
      }
    }
  }'
```

Bug severity

*Question:* How severe is this issue for the user? (0 Cosmetic · 1 Workaround · 2 Blocked)

1.98 / 2 · Blocked — Checkout submit 500 — “Checkout submit returns 500 for all accounts with no fallback.” Levels: 0.00 / 0.02 / 0.98.

1.12 / 2 · Workaround — Safari export failure — “Export fails in Safari but works in Chrome.” Levels: 0.03 / 0.83 / 0.15.

0.04 / 2 · Cosmetic — Mobile checkbox overlap — “Two checkboxes overlap by 2px on narrow mobile viewports.” Levels: 0.96 / 0.04 / 0.00.

Python

```python
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})

result = client.decisions.create(
    model="gemini-decision-2",
    input="Export fails in Safari but works in Chrome.",
    questions={
        "severity": {
            "type": "score",
            "instructions": "How severe is this issue for the user?",
            "criteria": [
                "Cosmetic",
                "Workaround available",
                "Fully blocked",
            ],
        },
    },
)

ans = result.answers["severity"]
print(f"score={ans.score:.2f}/2 confidence={ans.confidence:.2f}")
```

JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const ai = new GoogleGenAI({ apiVersion: "v1beta" });

const result = await ai.decisions.create({
  model: "gemini-decision-2",
  input: "Export fails in Safari but works in Chrome.",
  questions: {
    severity: {
      type: "score",
      instructions: "How severe is this issue for the user?",
      criteria: ["Cosmetic", "Workaround available", "Fully blocked"],
    },
  },
});

const ans = result.answers?.severity;
if (ans?.type === "score") console.log(ans.score, ans.confidence);
```

REST

```bash
curl -X POST "https://generativelanguage.googleapis.com/v1beta/decisions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemini-decision-2",
    "input": "Export fails in Safari but works in Chrome.",
    "questions": {
      "severity": {
        "type": "score",
        "instructions": "How severe is this issue for the user?",
        "criteria": [
          "Cosmetic",
          "Workaround available",
          "Fully blocked"
        ]
      }
    }
  }'
```

## Full multimodal quickstart {#full-multimodal-quickstart}

Install `google-genai` 3.2 or later (`pip install -U google-genai`) and set `api_version` to `v1beta`. This working example combines an image, an audio clip, and a PDF invoice in one request and evaluates all three question types in a single forward pass:

Python

```python
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})

result = client.decisions.create(
    model="gemini-decision-2",
    input=[
        {
            "type": "image",
            "uri": "https://storage.googleapis.com/generativeai-downloads/images/spill.jpg",
            "mime_type": "image/jpeg",
            "resolution": "low",
        },
        {
            "type": "audio",
            "uri": "https://storage.googleapis.com/generativeai-downloads/audio/rehearsing.wav",
            "mime_type": "audio/wav",
        },
        {
            "type": "document",
            "uri": "https://raw.githubusercontent.com/rominirani/gcp-gemini-decisions-hybrid-gateway/1e66c3e70d44800be29d3a57760941514b5c2498/03-multimodal-triage/sample_invoice_8812.pdf",
            "mime_type": "application/pdf",
        },
    ],
    questions={
        "has_spill": {
            "type": "noul",
            "instructions": "Does the photo show an uncleaned liquid spill on a counter?",
        },
        "expense_category": {
            "type": "choice",
            "instructions": "Which expense category fits the PDF invoice?",
            "criteria": {
                "cloud_infrastructure": "Servers, GPU compute, hosting, or storage.",
                "software_licenses": "SaaS subscriptions or seat licenses.",
                "travel": "Flights, hotels, meals, or ground transport.",
                "other": "Anything outside these categories.",
            },
        },
        "delivery_readiness": {
            "type": "score",
            "instructions": "How fluent and prepared does the speaker in the audio clip sound?",
            "criteria": [
                "Hesitant, searching for notes, or self-correcting.",
                "Mostly steady with minor pauses.",
                "Polished, fluent, and confident throughout.",
            ],
        },
    },
)

a = result.answers
print(f"spill={a['has_spill'].noul:.2f} (conf={a['has_spill'].confidence:.2f})")
print(f"category={a['expense_category'].choice} (conf={a['expense_category'].confidence:.2f})")
print(f"delivery={a['delivery_readiness'].score:.2f}/2 (conf={a['delivery_readiness'].confidence:.2f})")
print(f"input_tokens={result.usage.total_input_tokens} output_tokens={result.usage.total_output_tokens}")
```

JavaScript

```javascript
import { GoogleGenAI } from "@google/genai";

const ai = new GoogleGenAI({ apiVersion: "v1beta" });

const result = await ai.decisions.create({
  model: "gemini-decision-2",
  input: [
    {
      type: "image",
      uri: "https://storage.googleapis.com/generativeai-downloads/images/spill.jpg",
      mime_type: "image/jpeg",
      resolution: "low",
    },
    {
      type: "audio",
      uri: "https://storage.googleapis.com/generativeai-downloads/audio/rehearsing.wav",
      mime_type: "audio/wav",
    },
    {
      type: "document",
      uri: "https://raw.githubusercontent.com/rominirani/gcp-gemini-decisions-hybrid-gateway/1e66c3e70d44800be29d3a57760941514b5c2498/03-multimodal-triage/sample_invoice_8812.pdf",
      mime_type: "application/pdf",
    },
  ],
  questions: {
    has_spill: {
      type: "noul",
      instructions: "Does the photo show an uncleaned liquid spill on a counter?",
    },
    expense_category: {
      type: "choice",
      instructions: "Which expense category fits the PDF invoice?",
      criteria: {
        cloud_infrastructure: "Servers, GPU compute, hosting, or storage.",
        software_licenses: "SaaS subscriptions or seat licenses.",
        travel: "Flights, hotels, meals, or ground transport.",
        other: "Anything outside these categories.",
      },
    },
    delivery_readiness: {
      type: "score",
      instructions: "How fluent and prepared does the speaker in the audio clip sound?",
      criteria: [
        "Hesitant, searching for notes, or self-correcting.",
        "Mostly steady with minor pauses.",
        "Polished, fluent, and confident throughout.",
      ],
    },
  },
});

const { has_spill, expense_category, delivery_readiness } = result.answers ?? {};
console.log(has_spill, expense_category, delivery_readiness);
```

REST

```bash
curl -X POST "https://generativelanguage.googleapis.com/v1beta/decisions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemini-decision-2",
    "input": [
      {
        "type": "image",
        "uri": "https://storage.googleapis.com/generativeai-downloads/images/spill.jpg",
        "mime_type": "image/jpeg",
        "resolution": "low"
      },
      {
        "type": "audio",
        "uri": "https://storage.googleapis.com/generativeai-downloads/audio/rehearsing.wav",
        "mime_type": "audio/wav"
      },
      {
        "type": "document",
        "uri": "https://raw.githubusercontent.com/rominirani/gcp-gemini-decisions-hybrid-gateway/1e66c3e70d44800be29d3a57760941514b5c2498/03-multimodal-triage/sample_invoice_8812.pdf",
        "mime_type": "application/pdf"
      }
    ],
    "questions": {
      "has_spill": {
        "type": "noul",
        "instructions": "Does the photo show an uncleaned liquid spill on a counter?"
      },
      "expense_category": {
        "type": "choice",
        "instructions": "Which expense category fits the PDF invoice?",
        "criteria": {
          "cloud_infrastructure": "Servers, GPU compute, hosting, or storage.",
          "software_licenses": "SaaS subscriptions or seat licenses.",
          "travel": "Flights, hotels, meals, or ground transport.",
          "other": "Anything outside these categories."
        }
      },
      "delivery_readiness": {
        "type": "score",
        "instructions": "How fluent and prepared does the speaker in the audio clip sound?",
        "criteria": [
          "Hesitant, searching for notes, or self-correcting.",
          "Mostly steady with minor pauses.",
          "Polished, fluent, and confident throughout."
        ]
      }
    }
  }'
```

Set `resolution` (`low`, `medium`, or `high` on image, video, and document blocks, or `ultra_high` on images only) to control token spend. See the [Decisions API documentation](/docs/decisions-api) for the full schema reference.

## Try out apps using the Gemini Decisions API {#try-out-apps-using-the-gemini-decisions-api}

Test routing, photo inspection, and real-time scoring in Google AI Studio.

[Decisions Playground](/apps/bundled/gemini-decisions-api-playground?fullscreenApplet=true) — Try in AI Studio — Test noul, choice, and score questions on custom text and media, then export runnable code. — ![Gemini Decisions API Playground app in Google AI Studio](https://www.gstatic.com/cloud-cms/1b30cb5359e4b3c984909b8ac5134746.png)

[Doorstep Parcels](/apps/bundled/doorstep-parcels-qa?fullscreenApplet=true) — Try in AI Studio — Classify delivery photos for package condition and placement with calibrated probabilities. — ![Doorstep Parcels delivery photo inspection app in Google AI Studio](https://www.gstatic.com/cloud-cms/6ac941fce8228f419c9076dcfdb74090.png)

[Find the Zoo Keeper](/apps/bundled/find-the-zoo-keeper?fullscreenApplet=true) — Play in AI Studio — Score visual attributes across crowded scene candidates in a single forward pass. — ![Find the Zoo Keeper pixel-art game in Google AI Studio](https://www.gstatic.com/cloud-cms/b9acc64497d3fe5c9bf5f58def1cbbca.png)

[Speed Sketch](/apps/bundled/speed-sketch?fullscreenApplet=true) — Play in AI Studio — Real-time sketch recognition ranking live strokes against 255 classes. — ![Speed Sketch quick-draw game in Google AI Studio](https://www.gstatic.com/cloud-cms/e0e999795d521be847d1752a90221c67.png)

[Browse the app gallery](/apps)

## Capabilities and pricing {#capabilities-and-pricing}

Gemini Decision 2 (`gemini-decision-2`) bills shared input once per request at $0.10 per 1M input tokens and $0 for output tokens across text, image, audio, video, and PDF inputs, with a free tier in Google AI Studio.

<table>
<thead>
<tr>
<th>

Property

</th>
<th>

Value

</th>
</tr>
</thead>
<tbody>
<tr>
<th>

Model ID

</th>
<th>

`gemini-decision-2`

</th>
</tr>
<tr>
<td>

Endpoint

</td>
<td>

`POST /v1beta/decisions`

</td>
</tr>
<tr>
<td>

Context window

</td>
<td>

262,144 input tokens, 0 output tokens

</td>
</tr>
<tr>
<td>

Batch size

</td>
<td>

1 to 1,000 independent questions per request

</td>
</tr>
<tr>
<td>

Paid-tier pricing

</td>
<td>

$0.10 per 1M input tokens, $0 output tokens

</td>
</tr>
</tbody>
</table>

## What's next {#what-s-next}

Calibrate your probability and `confidence` thresholds per model version on labeled examples from your own traffic, and keep a human review step on high-stakes actions. If you're upgrading from Gemini Decision 1 to Gemini Decision 2, see [Model calibration and migration](/docs/decisions-api#calibration-migration) for `noul` output range and `score` confidence changes.

* [Decisions API documentation](/docs/decisions-api)
* [Gemini Decision 2 model page](/docs/models/gemini-decision-2)
* [Decisions Playground](/apps/bundled/gemini-decisions-api-playground?fullscreenApplet=true)
* [Getting Started with the Gemini Decisions API Codelab](https://codelabs.developers.google.com/getting-started-with-gemini-decisions-api)
* [Dynamic tool retrieval in the Gemini API](/learn/dynamic-tool-retrieval-gemini-api)

## Frequently asked questions {#faq}

**How is the Gemini Decisions API different from structured outputs in the Gemini API?**

Structured outputs still generate JSON one token at a time, adding latency and output-token cost. The Gemini Decisions API skips token generation altogether and scores yes-or-no, multiple-choice, and rubric scoring questions in a single forward pass, returning calibrated probabilities and confidence scores with zero output tokens.

**What types of files and media can Gemini Decision models accept in a request?**

You can send plain text, structured data, photos, audio clips, video files, and multi-page PDF documents in the same shared input. Every question in your request reads that shared context once, up to 262,144 input tokens in a single call.

**How many questions can I ask about the same input at once?**

You can send anywhere from 1 to 1,000 separate questions in a single request. Each question is scored on its own without seeing the others, so asking dozens of policy checks or routing rules takes nearly the same time as asking one.

