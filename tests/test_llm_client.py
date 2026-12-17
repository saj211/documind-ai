
import pytest
import requests

from unittest.mock import Mock, patch

from core.llm_client import generate_answer


def test_successful_response():

    fake_response = Mock()

    fake_response.json.return_value = {
        "message": {
            "content": "Hello from Qwen"
        }
    }

    with patch(
        "core.llm_client.requests.post",
        return_value=fake_response
    ) as mock_post:

        messages = [
            {
                "role": "user",
                "content": "Hello"
            }
        ]

        result = generate_answer(messages)

    assert result == "Hello from Qwen"

    fake_response.raise_for_status.assert_called_once()

    mock_post.assert_called_once()


def test_connection_error():

    with patch(
        "core.llm_client.requests.post"
    ) as mock_post:

        mock_post.side_effect = (
            requests.exceptions.ConnectionError()
        )

        messages = [
            {
                "role": "user",
                "content": "Hello"
            }
        ]

        with pytest.raises(RuntimeError):
            generate_answer(messages)


def test_empty_messages():

    with pytest.raises(ValueError):
        generate_answer([])
