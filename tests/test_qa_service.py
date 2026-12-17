from unittest.mock import patch

from core.qa_service import prepare_document, answer_question


@patch("core.qa_service.build_index")
@patch("core.qa_service.chunk_pages")
@patch("core.qa_service.extract_pdf_pages")
def test_prepare_document(
    mock_extract,
    mock_chunk,
    mock_index
):

    mock_extract.return_value = [
        {"page": 1, "text": "Python is powerful."}
    ]

    mock_chunk.return_value = [
        {
            "chunk_id": 1,
            "page": 1,
            "text": "Python is powerful."
        }
    ]

    mock_index.return_value = ("fake_vectorizer", "fake_vectors")

    document = prepare_document("test.pdf")

    assert len(document["chunks"]) == 1

    assert document["vectorizer"] == "fake_vectorizer"

    mock_extract.assert_called_once()


@patch("core.qa_service.generate_answer")
@patch("core.qa_service.build_messages")
@patch("core.qa_service.search_chunks")
def test_answer_question(
    mock_search,
    mock_prompt,
    mock_generate
):

    mock_search.return_value = [
        {
            "chunk_id": 1,
            "page": 5,
            "text": "Python is powerful.",
            "score": 0.8
        }
    ]

    mock_prompt.return_value = [{"role": "user", "content": "Explain Python."}]

    mock_generate.return_value = "Python is a programming language."

    document = {
        "chunks": [],
        "vectorizer": None,
        "document_vectors": None
    }

    with patch(
        "core.qa_service.has_sufficient_evidence",
        return_value=True
    ):
     result = answer_question("Explain Python.", document)
    assert result["answer"] == "Python is a programming language."

    assert result["sources"][0]["page"] == 5


def test_empty_question():

    document = {}

    import pytest

    with pytest.raises(ValueError):
        answer_question("", document)
