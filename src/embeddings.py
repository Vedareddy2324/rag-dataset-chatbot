
import json
import numpy as np
from pathlib import Path
from sentence_transformers import SentenceTransformer

# Project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Input and output paths
INPUT_PATH = BASE_DIR / "data" / "documents.jsonl"
OUTPUT_PATH = BASE_DIR / "data" / "embeddings.npy"

# Embedding model
MODEL_NAME = "all-MiniLM-L6-v2"


def generate_embeddings():

    # Load documents
    documents = []

    with open(INPUT_PATH, "r", encoding="utf-8") as file:
        for line in file:
            documents.append(json.loads(line))

    # Extract document text
    texts = [document["text"] for document in documents]

    print("Total documents:", len(texts))

    # Load Sentence Transformer model
    print("\nLoading embedding model...")
    model = SentenceTransformer(MODEL_NAME)

    # Convert documents into embeddings
    print("\nGenerating embeddings...")
    embeddings = model.encode(
        texts,
        batch_size=32,
        show_progress_bar=True,
        normalize_embeddings=True
    )

    # Convert to NumPy array
    embeddings = np.array(embeddings, dtype=np.float32)

    # Save embeddings
    np.save(OUTPUT_PATH, embeddings)

    print("\nEmbeddings generated successfully!")
    print("Embedding shape:", embeddings.shape)
    print("Vector dimensions:", embeddings.shape[1])
    print("Saved to:", OUTPUT_PATH)


if __name__ == "__main__":
    generate_embeddings()
