import streamlit as st
import sys
from pathlib import Path

# Add the src folder to Python's import path
BASE_DIR = Path(__file__).resolve().parent
SRC_DIR = BASE_DIR / "src"

sys.path.append(str(SRC_DIR))

from retriever import load_retriever, retrieve_documents
from llm import generate_answer, FALLBACK_MESSAGE


# Page configuration
st.set_page_config(
    page_title="College FAQ Chatbot",
    page_icon="🎓",
    layout="centered"
)


# Chatbot heading
# Sidebar
st.title("🎓 College FAQ Chatbot")

st.write(
    "Ask questions about college services, campus tours, "
    "academic calendars, residence facilities, and more."
)
with st.sidebar:
    st.title("🎓 About This Project")

    st.write(
        "A Retrieval-Augmented Generation (RAG) chatbot "
        "that answers questions using a college FAQ dataset."
    )

    st.divider()

    st.subheader("📚 Dataset Information")
    st.write("Dataset: SMU FAQ")
    st.write("Total FAQ records: 250")
    st.write("Columns: Question and Answer")

    st.divider()

    st.subheader("🛠️ Technologies Used")
    st.write("""
    - Python
    - Pandas
    - Sentence Transformers
    - FAISS
    - Groq LLM (GPT-OSS 120B)
    - Streamlit
    """)

    st.divider()

    st.subheader("✨ Features")
    st.write("""
    - Semantic search
    - Context-based answers
    - Similarity threshold
    - Unsupported-question fallback
    - Source FAQ display
    - Chat history
    """)

# Load the retriever only once
@st.cache_resource
def initialize_chatbot():
    return load_retriever()


with st.spinner("Loading chatbot..."):
    index, documents, embedding_model = initialize_chatbot()


st.success("Chatbot is ready! Ask your question below.")


# Initialize chat history
# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Clear chat button
if st.button("🗑️ Clear Chat"):
    st.session_state.messages = []
    st.rerun()


# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# Chat input
user_question = st.chat_input("Type your college-related question...")


if user_question:

    # Display user question
    st.session_state.messages.append(
        {"role": "user", "content": user_question}
    )

    with st.chat_message("user"):
        st.markdown(user_question)

    # Generate chatbot response
    with st.chat_message("assistant"):

        with st.spinner("Searching the FAQ dataset..."):

            retrieved_documents = retrieve_documents(
                user_question,
                index,
                documents,
                embedding_model
            )

            answer = generate_answer(
                user_question,
                retrieved_documents
            )

            st.markdown(answer)

            # Display retrieved sources
            if answer != FALLBACK_MESSAGE and retrieved_documents:

                with st.expander("View source FAQs and similarity scores"):

                    for number, document in enumerate(
                        retrieved_documents, start=1
                    ):
                        st.markdown(f"**Source {number}**")
                        st.write(document["question"])
                        st.caption(
                            f"Similarity score: "
                            f"{document['similarity_score']:.4f}"
                        )

    # Save assistant response in chat history
    st.session_state.messages.append(
        {"role": "assistant", "content": answer}
    )