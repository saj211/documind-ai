
def create_chunks(
    text: str,
    chunk_size: int = 100,
    overlap: int = 20
) -> list[str]:

    if chunk_size <= 0:
        raise ValueError("Chunk size must be positive")

    if overlap < 0 or overlap >= chunk_size:
        raise ValueError("Invalid overlap")

    words = text.split()

    chunks = []

    step = chunk_size - overlap

    for start in range(0, len(words), step):

        chunk_words = words[start:start + chunk_size]

        chunk = " ".join(chunk_words)

        chunks.append(chunk)

    return chunks


def chunk_pages(
    pages: list[dict[str, int | str]],
    chunk_size: int = 100,
    overlap: int = 20
) -> list[dict[str, int | str]]:

    chunks = []
    chunk_id = 1

    for page in pages:

        page_text = page["text"]
        page_number = page["page"]

        if not isinstance(page_text, str):
            continue

        page_chunks = create_chunks(
            page_text,
            chunk_size,
            overlap
        )

        for text in page_chunks:

            chunks.append({
                "chunk_id": chunk_id,
                "page": page_number,
                "text": text
            })

            chunk_id += 1

    return chunks
