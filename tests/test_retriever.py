from core.retriever import build_index, search_chunks

chunks = [
    {
        "chunk_id": 1,
        "page": 5,
        "text": "Python lists are mutable."
    },
    {
        "chunk_id": 2,
        "page": 8,
        "text": "Python tuples are immutable."
    },
    {
        "chunk_id": 3,
        "page": 12,
        "text": "Machine learning uses training data."
    }
]

vectorizer, document_vectors = build_index(chunks)

results = search_chunks(
    "What are mutable lists?",
    chunks,
    vectorizer,
    document_vectors,
    top_k=2
)

for result in results:
    print(result)