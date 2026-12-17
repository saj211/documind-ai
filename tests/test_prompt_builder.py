from core.prompt_builder import build_messages


def test_build_messages():

    question = "What are lists?"

    chunks = [
        {
            "page": 25,
            "text": "Lists are mutable data structures."
        }
    ]

    messages = build_messages(question, chunks)

    assert len(messages) == 2

    assert messages[0]["role"] == "system"

    assert messages[1]["role"] == "user"

    assert "Lists are mutable" in messages[1]["content"]

    assert "Page 25" in messages[1]["content"]