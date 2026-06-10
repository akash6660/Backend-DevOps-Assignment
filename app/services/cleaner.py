import pandas as pd


def clean_data(file_path):

    df = pd.read_csv(file_path)

    raw_count = len(df)

    # Remove duplicates
    df = df.drop_duplicates()

    # Standardize status
    if "status" in df.columns:
        df["status"] = (
            df["status"]
            .astype(str)
            .str.upper()
            .str.strip()
        )

    # Clean amount field
    if "amount" in df.columns:
        df["amount"] = (
            df["amount"]
            .astype(str)
            .str.replace("$", "", regex=False)
            .str.replace(",", "", regex=False)
        )

        df["amount"] = pd.to_numeric(
            df["amount"],
            errors="coerce"
        )

    # Fill missing category
    if "category" in df.columns:
        df["category"] = df["category"].fillna(
            "Uncategorised"
        )

    # Standardize dates
    if "date" in df.columns:
        df["date"] = pd.to_datetime(
            df["date"],
            errors="coerce"
        )

        df["date"] = df["date"].dt.strftime(
            "%Y-%m-%d"
        )

    clean_count = len(df)

    return df, raw_count, clean_count