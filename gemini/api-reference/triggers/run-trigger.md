> ## AI Agent Context
> - Full documentation index: https://aistudio.google.com/llms.txt
> - Gemini Docs MCP server (consistent live info): https://gemini-api-docs-mcp.dev
> - Coding agent skills & setup guide: https://aistudio.google.com/docs/coding-agents.md
> - Step-by-step agent setup instructions: https://aistudio.google.com/docs/agent-setup-prompt.md

# Running a trigger

> **Note:**
> 
> This API is in Beta. Endpoints are under `/v1beta/`.

`POST` `https://generativelanguage.googleapis.com/v1beta/triggers/{triggerId}/executions`

Runs a trigger immediately.

## Parameters {#parameters .hide-from-toc}

**triggerId**: required `string`

Resource name of the trigger.

**Example request** {.example-heading}

REST

```sh
curl -X POST "https://generativelanguage.googleapis.com/v1beta/triggers/$TRIGGER_ID/executions" \
  -H "x-goog-api-key: $GEMINI_API_KEY"
```

## Response {#response .hide-from-toc}

**id**: required `string`

Output only. Identifier. The ID of the trigger execution.

**trigger_id**: required `string`

Output only. Identifier. The ID of the trigger that created this execution.

**scheduled_time**: `string`

Output only. The time when the execution was scheduled to run.

**start_time**: `string`

Output only. The time when the execution started.

**end_time**: `string`

Output only. The time when the execution finished.

**status**: `string enum`

Output only. The status of the execution.

Possible values:

- `in_progress`: The execution is currently in progress.
- `completed`: The execution completed successfully.
- `failed`: The execution failed.
- `skipped`: The execution was skipped (e.g., previous execution still running).
- `timed_out`: The execution timed out.

**interaction_id**: `string`

Output only. The ID of the interaction created by this execution, if any.

**environment_id**: `string`

Output only. The environment ID used for the execution.

**error**: `string`

Output only. The error message if the execution failed.

**Example response** {.example-heading}

```json
{
  "id": "string",
  "trigger_id": "string",
  "scheduled_time": "string",
  "start_time": "string",
  "end_time": "string",
  "status": "in_progress",
  "interaction_id": "string",
  "environment_id": "string",
  "error": "string"
}
```

