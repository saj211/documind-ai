
from core.qa_service import prepare_document, answer_question


PDF_PATH = "data/sample.pdf"


def main():

    print("Preparing document...")

    document = prepare_document(PDF_PATH)

    print(f"Total chunks: {len(document['chunks'])}")

    question = input("\nAsk a question about your PDF: ")

    result = answer_question(
        question,
        document,
        top_k=3
    )

    print("\nAI ANSWER:")
    print(result["answer"])

    print("\nSOURCES:")

    for source in result["sources"]:
        print(
            f"Page: {source['page']} | "
            f"Score: {source['score']:.4f}"
        )


if __name__ == "__main__":
    main()
