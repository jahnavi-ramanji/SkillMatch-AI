
import pandas as pd
from pathlib import Path


# CSV file location
DATASET_PATH = Path(__file__).parent / "opportunities.csv"


# Required columns
REQUIRED_COLUMNS = [
    "opportunity_id",
    "title",
    "company",
    "opportunity_type",
    "domain",
    "required_skills",
    "preferred_skills",
    "eligibility",
    "location",
    "mode",
    "description"
]


def load_opportunities(file_path=DATASET_PATH):

    file_path = Path(file_path)

    # Check whether dataset exists
    if not file_path.exists():
        raise FileNotFoundError(
            f"Opportunities dataset not found: {file_path}"
        )

    # Read CSV
    df = pd.read_csv(file_path)

    # Validate columns
    missing_columns = [
        column for column in REQUIRED_COLUMNS
        if column not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing columns: {missing_columns}"
        )

    # Remove incomplete records
    df = df.dropna(
        subset=["opportunity_id", "title", "required_skills"]
    ).copy()

    # Clean text columns
    text_columns = [
        column for column in REQUIRED_COLUMNS
        if column in df.columns
    ]

    for column in text_columns:
        df[column] = df[column].fillna("").astype(str).str.strip()

    # Convert semicolon-separated skills into lists
    df["required_skills"] = df["required_skills"].apply(
        lambda value: [
            skill.strip().lower()
            for skill in value.split(";")
            if skill.strip()
        ]
    )

    df["preferred_skills"] = df["preferred_skills"].apply(
        lambda value: [
            skill.strip().lower()
            for skill in value.split(";")
            if skill.strip()
        ]
    )

    # Remove duplicate opportunity IDs
    df = df.drop_duplicates(
        subset=["opportunity_id"]
    )

    return df.reset_index(drop=True)


def get_opportunities():

    df = load_opportunities()

    return df.to_dict(orient="records")


if __name__ == "__main__":

    opportunities = load_opportunities()

    print("\nOPPORTUNITIES DATASET LOADED")
    print("-" * 45)

    print("Total Opportunities:", len(opportunities))

    print("\nAVAILABLE OPPORTUNITIES:\n")

    for _, opportunity in opportunities.iterrows():

        print("ID:", opportunity["opportunity_id"])
        print("Title:", opportunity["title"])
        print("Company:", opportunity["company"])
        print("Required Skills:", opportunity["required_skills"])
        print("Preferred Skills:", opportunity["preferred_skills"])
        print("-" * 45)
