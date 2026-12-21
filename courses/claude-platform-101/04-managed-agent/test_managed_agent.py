from contextlib import contextmanager
from types import SimpleNamespace as NS

import managed_agent


class FakeClient:
    def __init__(self, events):
        self.calls = []
        record = self.calls.append
        stream_events = events

        class Agents:
            def create(_, **kw):
                record("agent")
                return NS(id="agent_1")

        class Environments:
            def create(_, **kw):
                record("environment")
                return NS(id="env_1")

        class Events:
            @contextmanager
            def stream(_, session_id):
                record("stream")
                yield iter(stream_events)

            def send(_, session_id, events):
                record("send")

        class Sessions:
            events = Events()

            def create(_, **kw):
                record("session")
                return NS(id="sess_1")

            def delete(_, session_id):
                record("delete")

        self.beta = NS(agents=Agents(), environments=Environments(), sessions=Sessions())


def message(text):
    return NS(type="agent.message", content=[NS(type="text", text=text)])


def test_run_session_collects_text_and_stops_at_idle():
    events = [
        message("Done: "),
        NS(type="agent.tool_use", name="bash"),
        message("0 1 1 2"),
        NS(type="session.status_idle"),
        message("never read"),
    ]
    client = FakeClient(events)

    text = managed_agent.run_session(client, "task")

    assert text == "Done: 0 1 1 2"
    assert client.calls == ["agent", "environment", "session", "stream", "send", "delete"]


def test_session_is_deleted_even_if_streaming_fails():
    client = FakeClient([NS(type="agent.message", content=None)])

    try:
        managed_agent.run_session(client, "task")
    except TypeError:
        pass

    assert client.calls[-1] == "delete"
