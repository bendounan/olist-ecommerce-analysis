"""RFM segmentation of Olist customers.

Recency, Frequency, Monetary scoring + segment labels, the way a CRM team would
use it to prioritize retention and reactivation campaigns.
"""
from __future__ import annotations

import pandas as pd

import config
from load_data import build_orders_base


def compute_rfm(df: pd.DataFrame) -> pd.DataFrame:
    """Compute R, F, M per customer (customer_unique_id)."""
    delivered = df[df["order_status"] == "delivered"].copy()
    snapshot = delivered["order_purchase_timestamp"].max() + pd.Timedelta(days=1)

    rfm = delivered.groupby("customer_unique_id").agg(
        recency=("order_purchase_timestamp", lambda s: (snapshot - s.max()).days),
        frequency=("order_id", "nunique"),
        monetary=("payment_value", "sum"),
    ).reset_index()
    return rfm


def score_rfm(rfm: pd.DataFrame) -> pd.DataFrame:
    """Assign 1-4 scores per dimension and a readable segment label."""
    # Recency: lower is better, so reverse the quartile order.
    rfm["R"] = pd.qcut(rfm["recency"], 4, labels=[4, 3, 2, 1], duplicates="drop").astype(int)
    rfm["F"] = pd.qcut(rfm["frequency"].rank(method="first"), 4, labels=[1, 2, 3, 4]).astype(int)
    rfm["M"] = pd.qcut(rfm["monetary"], 4, labels=[1, 2, 3, 4], duplicates="drop").astype(int)
    rfm["rfm_score"] = rfm["R"] + rfm["F"] + rfm["M"]

    def label(row) -> str:
        if row["rfm_score"] >= 10:
            return "Champions"
        if row["R"] >= 3 and row["F"] >= 3:
            return "Loyal"
        if row["R"] >= 3:
            return "Recent / Promising"
        if row["F"] >= 3:
            return "At risk (was active)"
        return "Hibernating"

    rfm["segment"] = rfm.apply(label, axis=1)
    return rfm


def main() -> None:
    df = build_orders_base()
    rfm = score_rfm(compute_rfm(df))

    summary = (
        rfm.groupby("segment")
        .agg(customers=("customer_unique_id", "count"),
             avg_monetary=("monetary", "mean"),
             avg_frequency=("frequency", "mean"))
        .sort_values("customers", ascending=False)
        .round(1)
    )
    print("RFM segments:\n", summary)

    out = config.OUTPUT_DIR / "rfm_segments.csv"
    rfm.to_csv(out, index=False)
    print(f"\nSaved per-customer RFM to {out}")


if __name__ == "__main__":
    main()
