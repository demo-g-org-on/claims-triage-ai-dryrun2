from app.summary import build_prompt


def test_build_prompt_includes_the_message():
    assert "late payment" in build_prompt("My claim for late payment")
