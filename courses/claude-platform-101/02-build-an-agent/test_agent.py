from types import SimpleNamespace

import pytest

from agent import run_agent


def tool_request(tool_id, operation, a, b):
    block = SimpleNamespace(type="tool_use", id=tool_id, name="calculator", input={"operation": operation, "a": a, "b": b})
    return SimpleNamespace(stop_reason="tool_use", content=[block])


def final_answer(text):
    return SimpleNamespace(stop_reason="end_turn", content=[SimpleNamespace(type="text", text=text)])


class ScriptedClient:
    """Returns the scripted responses in order; with repeat=True the last one repeats forever."""

    def __init__(self, responses, repeat=False):
        self.messages = self
        self.responses = list(responses)
        self.repeat = repeat
        self.calls = []

    def create(self, **kwargs):
        self.calls.append(kwargs)
        return self.responses[0] if self.repeat else self.responses.pop(0)


def test_loop_runs_tool_once_and_ends():
    client = ScriptedClient([tool_request("t1", "multiply", 6, 7), final_answer("The answer is 42.")])

    assert run_agent(client, "6 times 7?") == "The answer is 42."

    assert len(client.calls) == 2
    assert client.calls[0]["output_config"] == {"effort": "low"}
    # The second request carries the assistant turn and the tool result with the computed value.
    sent = client.calls[1]["messages"]
    assert [m["role"] for m in sent] == ["user", "assistant", "user"]
    assert sent[2]["content"] == [{"type": "tool_result", "tool_use_id": "t1", "content": "42"}]


def test_tool_error_is_reported_to_the_model():
    client = ScriptedClient([tool_request("t1", "divide", 1, 0), final_answer("Cannot divide by zero.")])

    run_agent(client, "1 divided by 0?")

    result = client.calls[1]["messages"][2]["content"][0]
    assert result["is_error"] is True
    assert "ZeroDivisionError" in result["content"]


def test_iteration_cap_stops_a_loop_that_never_ends():
    client = ScriptedClient([tool_request("t1", "add", 1, 1)], repeat=True)

    with pytest.raises(RuntimeError):
        run_agent(client, "loop forever", max_iterations=3)

    assert len(client.calls) == 3
