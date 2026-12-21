# 01 First API call

Course lessons 1-3 of Claude Platform 101: send a request, read the response, choose a model.

## What it does

`first_call.py` sends one request through the Python `anthropic` SDK. The function `ask` returns the answer text, the input and output token counts and the stop reason. `main` calls it with two models and prints both results, so you can compare them.

| Model | Model ID | Price per million tokens (input / output) |
| --- | --- | --- |
| Haiku 5.5 | `claude-haiku-5-5` | from $0.10 / $0.50 |
| Sonnet 5.5 | `claude-sonnet-5-5` | $2 / $10 |

Prices come from the [models overview](https://platform.claude.com/docs/en/models/overview). Haiku is the cheapest and fastest; Sonnet trades cost for more capability. Pick the cheapest model that answers your task well.

## Run the test

The test uses a fake client, so it needs no network and no API key.

```powershell
pip install -r courses/claude-platform-101/requirements.txt
python -m pytest courses/claude-platform-101/01-first-api-call -q
```

## Run it by hand

This sends two real requests and spends a few cents of credit at most.

1. Copy `courses/claude-platform-101/.env.example` to `.env` at the repo root and set `ANTHROPIC_API_KEY`.
2. Run the script:

```powershell
python courses/claude-platform-101/01-first-api-call/first_call.py
```

## Reading the output

- `tokens in/out`: tokens billed for the prompt and for the answer. The same text counts as more tokens on the newer tokenizer used by these models.
- `stop reason`: `end_turn` means the model finished. `max_tokens` means the answer was cut at the limit; raise `max_tokens`, since thinking counts toward it.
