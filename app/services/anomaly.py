DOMESTIC_MERCHANTS = [
    "Swiggy",
    "Ola",
    "IRCTC",
    "Zomato"
]


def detect_anomalies(df):

    df["is_anomaly"] = False
    df["anomaly_reason"] = ""

    # Rule 1
    if "amount" in df.columns:

        median_amount = df["amount"].median()

        anomaly_rows = (
            df["amount"] >
            (median_amount * 3)
        )

        df.loc[
            anomaly_rows,
            "is_anomaly"
        ] = True

        df.loc[
            anomaly_rows,
            "anomaly_reason"
        ] = "Amount exceeds 3x median"

    # Rule 2
    if (
        "merchant" in df.columns and
        "currency" in df.columns
    ):

        for index, row in df.iterrows():

            merchant = str(
                row["merchant"]
            ).strip()

            currency = str(
                row["currency"]
            ).upper()

            if (
                merchant in DOMESTIC_MERCHANTS
                and currency == "USD"
            ):

                df.at[
                    index,
                    "is_anomaly"
                ] = True

                df.at[
                    index,
                    "anomaly_reason"
                ] = (
                    "Domestic merchant with USD"
                )

    return df