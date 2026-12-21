from types import SimpleNamespace

from first_call import ask


class FakeClient:
    """Stands in for anthropic.Anthropic: records the request, returns a canned response."""

    def __init__(self, response):
        self.messages = self
        self.response = response
        self.request = None

    def create(self, **kwargs):
        self.request = kwargs
        return self.response


def test_ask_maps_response_fields():
    response = SimpleNamespace(
        content=[
            SimpleNamespace(type="thinking", thinking="hmm"),
            SimpleNamespace(type="text", text="A token is a chunk of text."),
        ],
        usage=SimpleNamespace(input_tokens=12, output_tokens=34),
        stop_reason="end_turn",
    )
    client = FakeClient(response)

    result = ask(client, "claude-haiku-5-5", "What is a token?")

    assert result == {
        "text": "A token is a chunk of text.",
        "input_tokens": 12,
        "output_tokens": 34,
        "stop_reason": "end_turn",
    }
    assert client.request["model"] == "claude-haiku-5-5"
    assert client.request["messages"] == [{"role": "user", "content": "What is a token?"}]
