from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def build_index(chunks):

    if not chunks:
        raise ValueError("No chunks provided")

    texts = [chunk["text"] for chunk in chunks]

    if not any(text.strip() for text in texts):
        raise ValueError("No searchable text found")

    vectorizer = TfidfVectorizer()

    document_vectors = vectorizer.fit_transform(texts)

    return vectorizer, document_vectors


def search_chunks(question: str,chunks: list[dict],vectorizer,document_vectors,top_k: int = 3) -> list[dict]:

    if not question.strip():
        raise ValueError("Question cannot be empty")

    if top_k <= 0:
        raise ValueError("top_k must be positive")

    if not chunks:
        return []

    # Convert the question into a vector
    question_vector = vectorizer.transform([question])

    # Calculate similarity against all document chunks
    scores = cosine_similarity(
        question_vector,
        document_vectors
    ).flatten()

    # Rank chunks from highest to lowest similarity
    ranked_indexes = sorted(
        range(len(scores)),
        key=lambda index: scores[index],
        reverse=True
    )

    results = []

    for index in ranked_indexes:

        score = float(scores[index])

        if score <= 0:
            continue

        result = chunks[index].copy()
        result["score"] = score

        results.append(result)

        if len(results) >= top_k:
            break

    return results
