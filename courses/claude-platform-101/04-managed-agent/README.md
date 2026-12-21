# 04 Managed agent

Module 04 of Claude Platform 101 (lessons 11-13): run an agent on Anthropic's servers with Claude Managed Agents (beta), and have Claude Code write your API calls.

## What the script does

`managed_agent.py` runs the four Managed Agents concepts in order:

1. Create an **agent**: model, system prompt and the `agent_toolset_20260401` toolset with web search and web fetch turned off.
2. Create an **environment**: a cloud sandbox with limited networking.
3. Start a **session** that references both.
4. Open the event stream, send one `user.message`, print the `agent.message` text and stop at `session.status_idle`.

The session is deleted in a `finally` block, because transcripts stay on Anthropic's servers until deleted. The agent and the environment are not deleted; they cost nothing while no session runs.

## What the beta needs

- A Claude API key from the Claude Console. Access is on by default for API accounts.
- The beta header `managed-agents-2026-04-01`. The SDK sends it for every `client.beta.*` call.
- Not eligible for Zero Data Retention or HIPAA.

## Run it

```powershell
pip install -r ../requirements.txt
python managed_agent.py
```

The script reads `ANTHROPIC_API_KEY` from `.env` (copy `../.env.example`).

## Cost of a manual run

Under 0.03 USD. Tokens bill at the model rate (Haiku 5.5: 0.10 USD per million input, 0.50 per million output). Session runtime adds 0.08 USD per hour, counted only while the session is `running`, so a run of a few minutes costs a fraction of a cent.

## Have Claude Code write the API calls

The quickstart gives Claude Code a ready-made path. In a Claude Code session with the `claude-api` skill installed, type:

```text
/claude-api managed-agents-onboard
```

Claude Code then writes the agent, environment and session calls for you. The skill reads the current docs, so review the generated code against the Managed Agents quickstart before you run it.

## Tests

```powershell
python -m pytest -q
```

The tests use a fake client with the same `client.beta.agents`, `environments` and `sessions` shape. They check the call order, the stop at `session.status_idle` and that the session is deleted even when streaming fails. They make no network calls and spend no credits.
