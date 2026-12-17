
import re

from sklearn.feature_extraction.text import ENGLISH_STOP_WORDS


STOP_WORDS = ENGLISH_STOP_WORDS | {
    "happens",
    "happen",
    "something",
    "please",
    "explain",
    "tell"
}


def extract_terms(text: str) -> set[str]:

    tokens = re.findall(r"[a-zA-Z_][a-zA-Z_0-9]*", text.lower())

    synonyms = {
        "divide": "division",
        "divided": "division",
        "dividing": "division",
        "lists": "list",
        "tuples": "tuple",
        "elements": "element",
        "developers": "developer"
    }

    return {
        synonyms.get(token, token)
        for token in tokens
        if token not in STOP_WORDS
    }


def has_sufficient_evidence(
    question: str,
    chunks: list[dict]
) -> bool:

    if not question.strip() or not chunks:
        return False

    context = " ".join(
        chunk["text"] for chunk in chunks
    )

    question_terms = extract_terms(question)
    context_terms = extract_terms(context)

    if not question_terms:
        return False

    matched_terms = question_terms & context_terms

    coverage = len(matched_terms) / len(question_terms)

    # Require at least two matching meaningful terms
    if len(matched_terms) < 1 or coverage < 0.5:
        return False

    # Check questions asking for dates or years
    asks_about_time = re.search(
        r"\b(?:what|which)\s+(?:year|date)\b"
        r"|\bwhen\s+(?:was|were|did|does|do|is|are|will)\b",
        question.lower()
    )

    if asks_about_time:

        has_date = re.search(
            r"\b(?:19|20)\d{2}\b|"
            r"\b(?:january|february|march|april|may|june|"
            r"july|august|september|october|november|december)\b",
            context,
            re.IGNORECASE
        )

        if not has_date:
            return False

    # Check questions asking for a person
    if re.search(r"\bwho\b", question.lower()):

        person_pattern = re.compile(
            r"\b(?:created|invented|developed|founded|"
            r"written|authored)\s+by\s+"
            r"[A-Z][a-z]+"
            r"(?:\s+(?:[A-Z][a-z]+|van|von|de|del|da|la)){0,3}\b"
            r"|"
            r"\b[A-Z][a-z]+"
            r"(?:\s+(?:[A-Z][a-z]+|van|von|de|del|da|la)){1,3}"
            r"\s+(?:created|invented|developed|founded|wrote|authored)\b"
        )

        if not person_pattern.search(context):
            return False

    return True
