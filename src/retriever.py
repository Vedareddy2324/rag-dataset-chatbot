
import json
import faiss
from pathlib import Path
from sentence_transformers import SentenceTransformer

# Project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# File paths
INDEX_PATH = BASE_DIR / "data" / "faiss_index.bin"
DOCUMENTS_PATH = BASE_DIR / "data" / "documents.jsonl"

# Embedding model
MODEL_NAME = "all-MiniLM-L6-v2"

# Number of results to retrieve
TOP_K = 3


def load_retriever():

    # Load FAISS index
    index = faiss.read_index(str(INDEX_PATH))

    # Load documents
    with open(DOCUMENTS_PATH, "r", encoding="utf-8") as file:
        documents = [json.loads(line) for line in file]

    # Load embedding model
    model = SentenceTransformer(MODEL_NAME)

    return index, documents, model


def retrieve_documents(query, index, documents, model):

    # Convert user question into an embedding
    query_embedding = model.encode(
        [query],
        normalize_embeddings=True
    )

    # Search FAISS for the top 3 similar documents
    scores, indices = index.search(query_embedding, TOP_K)

    results = []

    for score, idx in zip(scores[0], indices[0]):

        if idx == -1:
            continue

        results.append({
            "question": documents[idx]["question"],
            "answer": documents[idx]["answer"],
            "similarity_score": float(score)
        })

    return results


if __name__ == "__main__":
    index, documents, model = load_retriever()

    # test_questions = [
    #     "How can I arrange a campus tour?",
    #     "Where can I find the academic calendar?",
    #     "How do I get information about residence rooms?"
    # ]
    test_questions = [
    "What is the admission procedure for Harvard University?",
    "What is the weather today?",
    "How can I arrange a campus tour?",
    "Where can I find the academic calendar?",
    "How do I get information about residence rooms?"
     ]

    print("FAISS retriever loaded successfully!")

    for query in test_questions:
        print("\n" + "=" * 60)
        print("User question:", query)
        print("=" * 60)

        results = retrieve_documents(query, index, documents, model)

        for number, result in enumerate(results, start=1):
            print(f"\nResult {number}")
            print("Question:", result["question"])
            print("Similarity score:", round(result["similarity_score"], 4))