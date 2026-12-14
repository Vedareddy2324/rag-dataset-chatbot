
import json
import numpy as np
import faiss
from pathlib import Path

# Project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# File paths
EMBEDDINGS_PATH = BASE_DIR / "data" / "embeddings.npy"
DOCUMENTS_PATH = BASE_DIR / "data" / "documents.jsonl"
INDEX_PATH = BASE_DIR / "data" / "faiss_index.bin"


def create_vector_store():

    # Load embeddings
    embeddings = np.load(EMBEDDINGS_PATH)

    # Load original documents
    documents = []

    with open(DOCUMENTS_PATH, "r", encoding="utf-8") as file:
        for line in file:
            documents.append(json.loads(line))

    # Validate data
    if len(embeddings) != len(documents):
        raise ValueError("Number of embeddings and documents do not match.")

    # Convert embeddings to float32
    embeddings = np.asarray(embeddings, dtype=np.float32)

    # Get embedding dimensions
    dimension = embeddings.shape[1]

    # Create FAISS index
    index = faiss.IndexFlatIP(dimension)

    # Add embeddings to the index
    index.add(embeddings)

    # Save FAISS index
    faiss.write_index(index, str(INDEX_PATH))

    print("FAISS vector database created successfully!")

    print("\nTotal documents:", len(documents))
    print("Embedding dimensions:", dimension)
    print("Vectors stored:", index.ntotal)

    print("\nIndex saved to:", INDEX_PATH)


if __name__ == "__main__":
    create_vector_store()
