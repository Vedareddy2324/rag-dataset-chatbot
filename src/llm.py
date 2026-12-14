import os
from pathlib import Path

from dotenv import load_dotenv
from groq import Groq

from retriever import load_retriever, retrieve_documents

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")

# Groq configuration
MODEL_NAME = "openai/gpt-oss-120b"
FALLBACK_MESSAGE = "I could not find this information in the provided dataset."
SIMILARITY_THRESHOLD = 0.50

# Initialize Groq client
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def generate_answer(query, retrieved_documents):

    if not retrieved_documents:
        return FALLBACK_MESSAGE

    highest_score = max(
        document["similarity_score"]
        for document in retrieved_documents
    )

    if highest_score < SIMILARITY_THRESHOLD:
        return FALLBACK_MESSAGE
# def generate_answer(query, retrieved_documents):

#     if not retrieved_documents:
#         return FALLBACK_MESSAGE

    # Prepare context from retrieved FAQ records
    context = ""

    for document in retrieved_documents:
        context += (
            f"\nQuestion: {document['question']}\n"
            f"Answer: {document['answer']}\n"
        )

    # Send context and question to the LLM
    completion = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[
            {
                "role": "system",
                "content": (
                    "You are a college FAQ chatbot. "
                    "Answer the user's question using ONLY the information "
                    "provided in the dataset context. "
                    "Do not use outside knowledge or make up information. "
                    f"If the answer is not available in the context, "
                    f"reply exactly: '{FALLBACK_MESSAGE}'"
                )
            },
            {
                "role": "user",
                "content": (
                    f"Dataset context:\n{context}\n\n"
                    f"User question: {query}"
                )
            }
        ],
        temperature=0.2,
        max_completion_tokens=500
    )

    answer = completion.choices[0].message.content

    return answer.strip()


# Test the complete RAG pipeline
if __name__ == "__main__":

    index, documents, embedding_model = load_retriever()

    query = "How can I arrange a campus tour?"

    print("User question:", query)

    retrieved_documents = retrieve_documents(
        query,
        index,
        documents,
        embedding_model
    )

    print("\nGenerating answer using Groq LLM...\n")

    answer = generate_answer(query, retrieved_documents)

    print("Chatbot answer:")
    print(answer)