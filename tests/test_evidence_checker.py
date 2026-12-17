
from core.evidence_checker import has_sufficient_evidence


def test_supported_question():

    chunks = [
        {
            "text": (
                "Exception handling allows Python programs "
                "to handle unexpected situations. "
                "Division by zero raises a ZeroDivisionError."
            )
        }
    ]

    assert has_sufficient_evidence(
        "What happens when we divide by zero in Python?",
        chunks
    )


def test_unsupported_creator_question():

    chunks = [
        {
            "text": (
                "Python provides built-in data structures. "
                "Lists are mutable and tuples are immutable. "
                "Once created, tuple elements cannot be modified."
            )
        }
    ]

    assert not has_sufficient_evidence(
        "Who created Python, and what year was it created?",
        chunks
    )


def test_unsupported_year_question():

    chunks = [
        {
            "text": (
                "Python functions accept parameters "
                "and return values."
            )
        }
    ]

    assert not has_sufficient_evidence(
        "What year was Python created?",
        chunks
    )


def test_conditional_when_is_not_a_date_question():

    chunks = [
        {
            "text": (
                "Division by zero raises a ZeroDivisionError. "
                "Developers can handle it using try-except."
            )
        }
    ]

    assert has_sufficient_evidence(
        "What happens when we divide by zero in Python?",
        chunks
    )