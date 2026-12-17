from pathlib import Path
import pymupdf


def extract_pdf_pages(pdf_path: str | Path) -> list[dict[str, int | str]]:

    path = Path(pdf_path)

    # 1. Validate the file path
    if not path.exists():
        raise FileNotFoundError(
            f"PDF file not found: {path}"
        )

    # 2. Validate the extension
    if path.suffix.lower() != ".pdf":
        raise ValueError(
            "The provided file is not a PDF."
        )

    pages = []

    try:
        # 3. Open the PDF
        with pymupdf.open(str(path)) as pdf:

            if pdf.needs_pass:
                raise ValueError(
                    "Password-protected PDFs are not supported."
                )

            # 4. Iterate through pages
            for page_number, page in enumerate(pdf, start=1):

                # 5. Extract text
                text = page.get_text("text").strip()

                # 6. Store the result
                pages.append({
                    "page": page_number,
                    "text": text
                })

    except pymupdf.FileDataError as exc:
        raise ValueError(
            "The PDF file is corrupted or invalid."
        ) from exc

    return pages
