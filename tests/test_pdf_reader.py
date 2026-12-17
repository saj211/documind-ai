import pymupdf
import pytest

from core.pdf_reader import extract_pdf_pages


def test_extract_pdf_pages(tmp_path):

    pdf_path = tmp_path / "sample.pdf"

    # Create a temporary PDF
    doc = pymupdf.open()
    page = doc.new_page()

    page.insert_text(
        (72, 72),
        "Python is a programming language."
    )

    doc.save(str(pdf_path))
    doc.close()

    # Execute our function
    result = extract_pdf_pages(pdf_path)

    # Verify the output
    assert len(result) == 1
    assert result[0]["page"] == 1
    assert "Python" in result[0]["text"]


def test_missing_pdf():

    with pytest.raises(FileNotFoundError):
        extract_pdf_pages("missing.pdf")
