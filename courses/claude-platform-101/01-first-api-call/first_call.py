"""Exercise 01: one request to the Claude API, with two models side by side."""

import anthropic
from dotenv import load_dotenv

# Cheapest model first, then the next step up, to compare cost and answer quality.
MODELS = ["claude-haiku-5-5", "claude-sonnet-5-5"]
PROMPT = "In two sentences, explain what a token is in an LLM."


def ask(client, model, prompt, max_tokens=2048):
    """Send one request and return the text, token counts and stop reason."""
    response = client.messages.create(
        model=model,
        max_tokens=max_tokens,
        messages=[{"role": "user", "content": prompt}],
    )
    # content is a list of blocks; thinking blocks can come before the text block.
    text = "".join(block.text for block in response.content if block.type == "text")
    return {
        "text": text,
        "input_tokens": response.usage.input_tokens,
        "output_tokens": response.usage.output_tokens,
        "stop_reason": response.stop_reason,
    }


def main():
    load_dotenv()  # reads ANTHROPIC_API_KEY from .env
    client = anthropic.Anthropic()
    for model in MODELS:
        result = ask(client, model, PROMPT)
        print(f"== {model}")
        print(f"tokens in/out: {result['input_tokens']}/{result['output_tokens']}")
        print(f"stop reason:   {result['stop_reason']}")
        print(result["text"])
        print()


if __name__ == "__main__":
    main()
