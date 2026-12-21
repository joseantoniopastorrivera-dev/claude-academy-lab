from types import SimpleNamespace as NS

import web_search


class FakeMessages:
    def __init__(self, response):
        self.response = response
        self.kwargs = None

    def create(self, **kwargs):
        self.kwargs = kwargs
        return self.response


def fake_client(response):
    return NS(messages=FakeMessages(response))


def test_ask_returns_text_sources_and_search_count():
    cited = NS(type="text", text="Python 3.14.", citations=[NS(url="https://python.org")])
    response = NS(
        content=[
            NS(type="server_tool_use"),
            NS(type="web_search_tool_result"),
            NS(type="text", text="It is ", citations=None),
            cited,
        ],
        usage=NS(server_tool_use=NS(web_search_requests=1)),
    )
    client = fake_client(response)

    answer, sources, searches = web_search.ask(client, "version?")

    assert answer == "It is Python 3.14."
    assert sources == ["https://python.org"]
    assert searches == 1
    sent = client.messages.kwargs
    assert sent["model"] == "claude-haiku-5-5"
    assert sent["tools"][0]["max_uses"] == 1


def test_ask_without_search_reports_zero():
    response = NS(
        content=[NS(type="text", text="No search needed.")],
        usage=NS(server_tool_use=None),
    )

    _, sources, searches = web_search.ask(fake_client(response), "2+2?")

    assert sources == []
    assert searches == 0
