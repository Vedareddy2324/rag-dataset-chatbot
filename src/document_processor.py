
import pandas as pd
import json
from pathlib import Path

# Project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# File paths
INPUT_PATH = BASE_DIR / "data" / "processed_faq.csv"
OUTPUT_PATH = BASE_DIR / "data" / "documents.jsonl"


def create_documents():

    # Load processed dataset
    df = pd.read_csv(INPUT_PATH)

    documents = []

    # Convert each FAQ record into a document
    for index, row in df.iterrows():

        document = {
            "id": index,
            "question": row["question"],
            "answer": row["answer"],
            "text": (
                f"Question: {row['question']}\n"
                f"Answer: {row['answer']}"
            )
        }

        documents.append(document)

    # Save documents in JSONL format
    with open(OUTPUT_PATH, "w", encoding="utf-8") as file:

        for document in documents:
            file.write(json.dumps(document, ensure_ascii=False) + "\n")

    print("Documents created successfully!")
    print("Total documents:", len(documents))

    print("\nFirst document:")
    print(documents[0]["text"])

    print("\nSaved to:", OUTPUT_PATH)


if __name__ == "__main__":
    create_documents()
