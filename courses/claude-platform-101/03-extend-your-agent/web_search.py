"""Exercise 03: one Messages API call that lets Claude search the web."""

import os

from dotenv import load_dotenv

MODEL = "claude-haiku-5-5"
QUESTION = "What is the latest stable version of Python? Answer in one sentence."
# max_uses caps the paid searches (10 USD per 1,000) for one turn.
WEB_SEARCH = {"type": "web_search_20250305", "name": "web_search", "max_uses": 1}


def ask(client, question):
    """Return the answer text, the cited URLs and the number of searches billed."""
    response = client.messages.create(
        model=MODEL,
        max_tokens=512,
        messages=[{"role": "user", "content": question}],
        tools=[WEB_SEARCH],
    )
    texts = [b for b in response.content if b.type == "text"]
    answer = "".join(b.text for b in texts)
    sources = sorted({c.url for b in texts for c in (getattr(b, "citations", None) or [])})
    tool_usage = getattr(response.usage, "server_tool_use", None)
    searches = tool_usage.web_search_requests if tool_usage else 0
    return answer, sources, searches


def main():
    import anthropic

    load_dotenv()
    if not os.getenv("ANTHROPIC_API_KEY"):
        raise SystemExit("Set ANTHROPIC_API_KEY in .env first.")
    answer, sources, searches = ask(anthropic.Anthropic(), QUESTION)
    print(answer)
    print(f"\nSearches billed: {searches}")
    for url in sources:
        print(f"Source: {url}")


if __name__ == "__main__":
    main()
