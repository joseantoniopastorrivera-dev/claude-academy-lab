from pathlib import Path


def test_sdk_imports():
    import anthropic

    assert anthropic.Anthropic


def test_env_example_has_no_key():
    lines = (Path(__file__).parent / ".env.example").read_text().splitlines()
    assert "ANTHROPIC_API_KEY=" in lines
