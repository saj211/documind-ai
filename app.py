import streamlit as st
import tempfile

from pathlib import Path

from core.qa_service import prepare_document, answer_question


# -----------------------------
# 1. Application configuration
# -----------------------------

st.set_page_config(
    page_title="DocuMind",
    page_icon="📚",
    layout="wide"
)

st.title("📚 DocuMind")
st.caption("Chat with your documents using local AI.")


# -----------------------------
# 2. Initialize session state
# -----------------------------

if "document" not in st.session_state:
    st.session_state.document = None

if "document_name" not in st.session_state:
    st.session_state.document_name = None

if "messages" not in st.session_state:
    st.session_state.messages = []


# -----------------------------
# 3. Sidebar: PDF upload
# -----------------------------

with st.sidebar:

    st.header("Your Documents")

    uploaded_file = st.file_uploader(
        "Upload a PDF",
        type=["pdf"]
    )

    if uploaded_file:

        st.caption(
            f"Selected: {uploaded_file.name}"
        )

        if st.button("Process PDF", type="primary"):

            temp_path = None

            try:

                with st.spinner("Processing document..."):

                    # Create a temporary PDF file
                    with tempfile.NamedTemporaryFile(
                        suffix=".pdf",
                        delete=False
                    ) as temp_file:

                        temp_file.write(
                            uploaded_file.getbuffer()
                        )

                        temp_path = Path(temp_file.name)

                    # Process the PDF
                    document = prepare_document(temp_path)
                    st.session_state.document_stats = {
                        "chunks": len(document["chunks"]),
                        "pages": len({
                            chunk["page"]
                            for chunk in document["chunks"]
                        })
                    }

                    if "document_stats" not in st.session_state:
                        st.session_state.document_stats = None  

                        if st.session_state.document_stats:

                            st.metric(
                                "Pages processed",
                                st.session_state.document_stats["pages"]
                            )

                            st.metric(
                                "Total chunks",
                                st.session_state.document_stats["chunks"]
                            )

                            
                    # Save document in session
                    st.session_state.document = document

                    st.session_state.document_name = (
                        uploaded_file.name
                    )

                    # Reset previous conversation
                    st.session_state.messages = []

                st.success("Document processed successfully!")

            except Exception as error:

                st.error(f"Processing failed: {error}")

            finally:

                if temp_path and temp_path.exists():
                    temp_path.unlink()

    st.divider()

    if st.session_state.document is not None:

        st.success(
            f"Active document: {st.session_state.document_name}"
        )

        if st.button("Clear conversation"):

            st.session_state.messages = []
            st.rerun()


# -----------------------------
# 4. Main chat interface
# -----------------------------

if st.session_state.document is None:

    st.info(
        "Upload a PDF from the sidebar to start chatting."
    )

else:

    st.subheader(
        f"Chatting with: {st.session_state.document_name}"
    )

    # Display previous messages
    for message in st.session_state.messages:

        with st.chat_message(message["role"]):

            st.markdown(message["content"])

            if message["role"] == "assistant":

                sources = message.get("sources", [])

                if sources:

                    with st.expander("View sources"):

                        for source in sources:

                            st.write(
                                f"Page: {source['page']}"
                            )

                            if "score" in source:

                                st.caption(
                                    f"Similarity: {source['score']:.4f}"
                                )

                            if "text" in source:

                                st.write(source["text"])

    # Receive user question
    question = st.chat_input(
        "Ask something about your document..."
    )

    if question:

        # Display user question
        st.session_state.messages.append({
            "role": "user",
            "content": question
        })

        with st.chat_message("user"):
            st.markdown(question)

        # Generate AI response
        with st.chat_message("assistant"):

            with st.spinner("DocuMind is thinking..."):

                try:

                    result = answer_question(
                        question,
                        st.session_state.document,
                        top_k=3
                    )

                    answer = result["answer"]

                    sources = result.get("sources", [])

                    st.markdown(answer)

                    # Display source information
                    if sources:

                        with st.expander("View sources"):

                            for source in sources:

                                st.write(
                                    f"Page: {source['page']}"
                                )

                                if "score" in source:

                                    st.caption(
                                        f"Similarity: {source['score']:.4f}"
                                    )

                                if "text" in source:

                                    st.write(source["text"])

                except Exception as error:

                    answer = (
                        "An error occurred while processing "
                        "your question."
                    )

                    sources = []

                    st.error(str(error))

        # Save assistant response
        st.session_state.messages.append({
            "role": "assistant",
            "content": answer,
            "sources": sources
        })
