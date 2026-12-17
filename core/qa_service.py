from pathlib import Path
from core.evidence_checker import has_sufficient_evidence
from core.pdf_reader import extract_pdf_pages
from core.text_processor import chunk_pages
from core.retriever import build_index, search_chunks
from core.prompt_builder import build_messages
from core.llm_client import generate_answer


def prepare_document(pdf_path: str | Path) -> dict:

    # 1. Extract PDF pages
    pages = extract_pdf_pages(pdf_path)

    # 2. Create chunks
    chunks = chunk_pages(pages)

    # 3. Build TF-IDF index
    vectorizer, document_vectors = build_index(chunks)

    # 4. Store everything needed for future questions
    return {
        "chunks": chunks,
        "vectorizer": vectorizer,
        "document_vectors": document_vectors
    }


def answer_question(question: str,document: dict,top_k: int = 3) -> dict:

    if not question.strip():
        raise ValueError("Question cannot be empty")

    # 1. Retrieve relevant chunks
    retrieved_chunks = search_chunks(
        question,
        document["chunks"],
        document["vectorizer"],
        document["document_vectors"],
        top_k=top_k
    )

    if not has_sufficient_evidence(question, retrieved_chunks):

        return {
            "answer": (
                "I couldn't find sufficient evidence "
                "to answer this question from the PDF."
            ),
            "sources": []
        }

    if not retrieved_chunks:
        return {
            "answer": "I couldn't find relevant information in the document.",
            "sources": []
        }

    # 2. Construct prompt
    messages = build_messages(
        question,
        retrieved_chunks
    )

    # 3. Generate answer
    answer = generate_answer(messages)
    # in case of insufficient evidence in the document
    if "INSUFFICIENT_EVIDENCE" in answer.upper():

        return {
            "answer": (
                "I couldn't find sufficient evidence "
                "to answer this question from the PDF."
            ),
            "sources": []
        }


    # 4. Preserve source information
    sources = [
        {
            "chunk_id": chunk["chunk_id"],
            "page": chunk["page"],
            "score": chunk["score"]
        }
        for chunk in retrieved_chunks
    ]

    return {
        "answer": answer,
        "sources": sources
    }
