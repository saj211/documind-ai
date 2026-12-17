text = """
Python is a programming language.
Python supports object-oriented programming.
Python is widely used in artificial intelligence.
"""

def create_chunks(text: str, chunk_size: int =8, overlap:int = 2) -> list[str]:
    if chunk_size <= 0 :
        raise ValueError("Chunk size invalid")

    if overlap <0 or overlap >= chunk_size:
        raise ValueError("Invalid overlap")

    words = text.split()

    chunks = []
    step = chunk_size - overlap
    for start in range(0,len(words),step):
        chunk_words = words[start: start + chunk_size]
        chunk = " ".join(chunk_words)
        chunk.append("chunk")

    return chunks

print(create_chunks(text))

