# 02 Build an agent

Course lessons 4-6 of Claude Platform 101: give Claude a tool, run it in a loop until the task is done, and control how much it thinks.

## What it does

`agent.py` defines a `calculator` tool and an agent loop, `run_agent`:

1. Send the task, the tool definition and the effort level to the model.
2. If `stop_reason` is `tool_use`, run each requested tool and send the results back as `tool_result` blocks, together with the model's own turn.
3. Repeat until the model answers without asking for a tool, then return its text.
4. If that takes more than `max_iterations` requests (10 by default), raise `RuntimeError`, so a model that keeps calling tools cannot loop forever.

A tool that fails (for example, division by zero) returns its error to the model with `is_error: true`. The model can then correct the call or explain the problem.

## Controlling how much the model thinks

`output_config={"effort": EFFORT}` sets the effort level: `low`, `medium`, `high`, `xhigh` or `max`. Effort covers all output tokens, including thinking, tool calls and the final text. Haiku 5.5 defaults to `medium`; this exercise uses `low`, the cheapest level, which suits a short tool task. See the [effort docs](https://platform.claude.com/docs/en/build-with-claude/effort).

The older way, a fixed `budget_tokens` for extended thinking, is deprecated.

## Run the tests

The tests use a scripted fake client, so they need no network and no API key.

```powershell
pip install -r courses/claude-platform-101/requirements.txt
python -m pytest courses/claude-platform-101/02-build-an-agent -q
```

They check that the loop runs the tool once and ends, that a tool error reaches the model, and that the cap stops a loop that never ends.

## Run it by hand

This sends a few real requests and spends a few cents of credit at most.

1. Copy `courses/claude-platform-101/.env.example` to `.env` at the repo root and set `ANTHROPIC_API_KEY`.
2. Run the script:

```powershell
python courses/claude-platform-101/02-build-an-agent/agent.py
```

## Note

The loop is written by hand to show each step. The SDK also has a tool runner (`client.beta.messages.tool_runner`, in beta) that runs this loop for you.
