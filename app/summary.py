"""Summarises a customer message with Claude before it is classified."""

MODEL = "claude-sonnet-5-5"


def build_prompt(text: str) -> str:
    return f"Summarise this customer message in one sentence:\n\n{text}"


def summarise(text: str) -> str:
    import anthropic  # needs ANTHROPIC_API_KEY when it runs

    client = anthropic.Anthropic()
    message = client.messages.create(
        model=MODEL,
        max_tokens=200,
        messages=[{"role": "user", "content": build_prompt(text)}],
    )
    return message.content[0].text
