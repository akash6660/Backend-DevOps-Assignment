import json


def generate_summary(df):

    summary = {}

    # INR Spending
    inr_spend = 0

    if "currency" in df.columns:

        inr_spend = (
            df[
                df["currency"] == "INR"
            ]["amount"]
            .sum()
        )

    # USD Spending
    usd_spend = 0

    if "currency" in df.columns:

        usd_spend = (
            df[
                df["currency"] == "USD"
            ]["amount"]
            .sum()
        )

    # Top Merchants
    top_merchants = []

    if "merchant" in df.columns:

        top_merchants = (
            df["merchant"]
            .value_counts()
            .head(5)
            .index
            .tolist()
        )

    # Total Anomalies
    anomaly_count = 0

    if "is_anomaly" in df.columns:

        anomaly_count = (
            df["is_anomaly"]
            .sum()
        )

    summary["total_spend_inr"] = float(
        inr_spend
    )

    summary["total_spend_usd"] = float(
        usd_spend
    )

    summary["top_merchants"] = (
        top_merchants
    )

    summary["anomaly_count"] = int(
        anomaly_count
    )

    # Risk Level

    if anomaly_count >= 10:
        risk = "HIGH"

    elif anomaly_count >= 5:
        risk = "MEDIUM"

    else:
        risk = "LOW"

    summary["risk_level"] = risk

    summary["narrative"] = (
        f"Total INR spend: {inr_spend}, "
        f"USD spend: {usd_spend}, "
        f"Anomalies detected: {anomaly_count}."
    )

    return summary