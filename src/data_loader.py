
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATASET_PATH = BASE_DIR / "data" / "faq_data_cleaned.csv"


def load_dataset():
    try:
        df = pd.read_csv(DATASET_PATH)

        print("\nDataset loaded successfully!")

        print("\nFirst 5 records:")
        print(df.head())

        print("\nDataset shape:")
        print(df.shape)

        print("\nColumn names:")
        print(df.columns.tolist())

        print("\nData types:")
        print(df.dtypes)

        print("\nMissing values:")
        print(df.isnull().sum())

        return df

    except FileNotFoundError:
        print("Dataset file not found. Check the data folder.")

    except Exception as error:
        print("Error:", error)

    return None


if __name__ == "__main__":
    load_dataset()
