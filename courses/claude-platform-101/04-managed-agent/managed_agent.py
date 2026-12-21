"""Exercise 04: create a managed agent, run one session and delete it."""

import os

from dotenv import load_dotenv

MODEL = "claude-haiku-5-5"
TASK = "Write a Python script that prints the first 10 Fibonacci numbers, run it and show the output."


def run_session(client, task):
    """Create an agent, an environment and a session; stream until idle; return the text."""
    agent = client.beta.agents.create(
        name="Exercise 04 agent",
        model=MODEL,
        system="You are a concise coding assistant.",
        tools=[
            {
                "type": "agent_toolset_20260401",
                # The task needs no web access, so turn both tools off.
                "configs": [
                    {"name": "web_search", "enabled": False},
                    {"name": "web_fetch", "enabled": False},
                ],
            }
        ],
    )
    environment = client.beta.environments.create(
        name="exercise-04-env",
        config={"type": "cloud", "networking": {"type": "limited", "allow_package_managers": True}},
    )
    session = client.beta.sessions.create(agent=agent.id, environment_id=environment.id, title="Exercise 04")
    parts = []
    try:
        # Open the stream first so no event is missed, then send the task.
        with client.beta.sessions.events.stream(session.id) as stream:
            client.beta.sessions.events.send(
                session.id,
                events=[{"type": "user.message", "content": [{"type": "text", "text": task}]}],
            )
            for event in stream:
                if event.type == "agent.message":
                    parts.extend(b.text for b in event.content if b.type == "text")
                elif event.type == "session.status_idle":
                    break
    finally:
        # Transcripts persist on Anthropic's servers until deleted.
        client.beta.sessions.delete(session.id)
    return "".join(parts)


def main():
    import anthropic

    load_dotenv()
    if not os.getenv("ANTHROPIC_API_KEY"):
        raise SystemExit("Set ANTHROPIC_API_KEY in .env first.")
    print(run_session(anthropic.Anthropic(), TASK))


if __name__ == "__main__":
    main()
