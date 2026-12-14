
import pandas as pd
from pathlib import Path

# Project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Input and output paths
INPUT_PATH = BASE_DIR / "data" / "faq_data_cleaned.csv"
OUTPUT_PATH = BASE_DIR / "data" / "processed_faq.csv"


def preprocess_dataset():

    # Load the original dataset
    df = pd.read_csv(INPUT_PATH)

    print("Original dataset shape:", df.shape)

    # Remove leading and trailing spaces
    df["question"] = df["question"].str.strip()
    df["answer"] = df["answer"].str.strip()

    # Remove empty or missing records
    df = df.dropna(subset=["question", "answer"])

    df = df[
        (df["question"] != "") &
        (df["answer"] != "")
    ]

    # Remove duplicate question-answer pairs
    df = df.drop_duplicates(
        subset=["question", "answer"]
    )

    # Reset index
    df = df.reset_index(drop=True)

    # Save processed dataset
    df.to_csv(OUTPUT_PATH, index=False)

    print("\nPreprocessing completed successfully!")

    print("Processed dataset shape:", df.shape)
    print("\nMissing values:")
    print(df.isnull().sum())

    print("\nFirst 5 processed records:")
    print(df.head())

    print("\nSaved processed dataset to:", OUTPUT_PATH)


if __name__ == "__main__":
    preprocess_dataset()
