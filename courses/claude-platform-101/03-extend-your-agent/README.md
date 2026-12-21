# 03 Extend your agent

Module 03 of Claude Platform 101 (lessons 7-10): search the web, follow your procedures, use other apps and handle longer tasks.

## What the script does

`web_search.py` makes one Messages API call with the server-side web search tool. It prints the answer, the cited URLs and how many searches were billed.

| Idea | API feature | Beta header | Run here |
| --- | --- | --- | --- |
| Search the web | `web_search_20250305` tool | none | yes |
| Follow your procedures | Agent Skills in `container` plus `code_execution_20250825` | none | no |
| Use other apps | MCP connector: `mcp_servers` plus an `mcp_toolset` | `mcp-client-2025-11-20` | no |
| Handle longer tasks | Compaction: `compact_20260112` in `context_management` | `compact-2026-01-12` | no |

The course titles do not say which lesson covers which feature. This mapping comes from the Claude Platform docs.

The last three are shown below and not run. Each needs something that costs credits or lives outside the repo: an uploaded skill, a public MCP server with a token, or a conversation past 50,000 input tokens.

### Skills

```python
response = client.messages.create(
    model="claude-haiku-5-5",
    max_tokens=1024,
    container={"skills": [{"type": "custom", "skill_id": "skill_...", "version": "latest"}]},
    messages=[{"role": "user", "content": "Apply my procedure to this report."}],
    tools=[{"type": "code_execution_20250825", "name": "code_execution"}],
)
```

### MCP connector

```python
response = client.beta.messages.create(
    model="claude-haiku-5-5",
    max_tokens=1024,
    messages=[{"role": "user", "content": "What tools do you have?"}],
    mcp_servers=[{"type": "url", "url": "https://...", "name": "my-mcp", "authorization_token": "..."}],
    tools=[{"type": "mcp_toolset", "mcp_server_name": "my-mcp"}],
    betas=["mcp-client-2025-11-20"],
)
```

### Compaction

```python
response = client.beta.messages.create(
    model="claude-haiku-5-5",
    max_tokens=1024,
    messages=messages,
    context_management={"edits": [{"type": "compact_20260112", "trigger": {"type": "input_tokens", "value": 50000}}]},
    betas=["compact-2026-01-12"],
)
```

The trigger defaults to 150,000 input tokens and cannot go below 50,000.

## Run it

```powershell
pip install -r ../requirements.txt
python web_search.py
```

The script reads `ANTHROPIC_API_KEY` from `.env` (copy `../.env.example`).

## Cost of a manual run

Under 0.02 USD: one search at 10 USD per 1,000, plus a few thousand tokens on Haiku 5.5 (0.10 USD per million input, 0.50 per million output). `max_uses=1` caps the search charge.

## Tests

```powershell
python -m pytest -q
```

The tests use a fake client, so they make no network calls and spend no credits.
