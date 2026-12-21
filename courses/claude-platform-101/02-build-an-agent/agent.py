"""Exercise 02: an agent loop with one tool (a calculator)."""

import anthropic
from dotenv import load_dotenv

MODEL = "claude-haiku-5-5"
# Effort controls how much the model thinks and how many tokens it spends: low, medium, high, xhigh or max.
EFFORT = "low"
MAX_ITERATIONS = 10

CALCULATOR = {
    "name": "calculator",
    "description": "Apply one arithmetic operation to two numbers and return the result.",
    "input_schema": {
        "type": "object",
        "properties": {
            "operation": {"type": "string", "enum": ["add", "subtract", "multiply", "divide"]},
            "a": {"type": "number"},
            "b": {"type": "number"},
        },
        "required": ["operation", "a", "b"],
    },
}

OPERATIONS = {
    "add": lambda a, b: a + b,
    "subtract": lambda a, b: a - b,
    "multiply": lambda a, b: a * b,
    "divide": lambda a, b: a / b,
}


def run_tool(block):
    """Run one tool_use block and build the matching tool_result block."""
    result = {"type": "tool_result", "tool_use_id": block.id}
    try:
        args = block.input
        result["content"] = str(OPERATIONS[args["operation"]](args["a"], args["b"]))
    except (KeyError, ZeroDivisionError) as error:
        # The model reads the error and can correct itself.
        result["content"] = f"{type(error).__name__}: {error}"
        result["is_error"] = True
    return result


def run_agent(client, task, max_iterations=MAX_ITERATIONS):
    """Call the model until it stops asking for tools; return its final text."""
    messages = [{"role": "user", "content": task}]
    for _ in range(max_iterations):
        response = client.messages.create(
            model=MODEL,
            max_tokens=4096,
            tools=[CALCULATOR],
            output_config={"effort": EFFORT},
            messages=messages,
        )
        if response.stop_reason != "tool_use":
            return "".join(block.text for block in response.content if block.type == "text")
        # Send the assistant turn back unchanged, then answer every tool request in one user turn.
        messages.append({"role": "assistant", "content": response.content})
        results = [run_tool(block) for block in response.content if block.type == "tool_use"]
        messages.append({"role": "user", "content": results})
    raise RuntimeError(f"No final answer after {max_iterations} iterations")


def main():
    load_dotenv()  # reads ANTHROPIC_API_KEY from .env
    client = anthropic.Anthropic()
    print(run_agent(client, "What is (1234 * 5678) minus 99? Use the calculator for every step."))


if __name__ == "__main__":
    main()
