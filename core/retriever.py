from sklearn.feature_extraction.text import TfidfVectorizer


def build_index(chunks):

    if not chunks:
        raise ValueError("No chunks provided")

    texts = [chunk["text"] for chunk in chunks]

    if not any(text.strip() for text in texts):
        raise ValueError("No searchable text found")

    vectorizer = TfidfVectorizer()

    document_vectors = vectorizer.fit_transform(texts)

    return vectorizer, document_vectors
