"""Satisfaction analysis from review scores, and link with delivery performance."""
from __future__ import annotations

import config
from load_data import build_orders_base


def satisfaction_label(score: float) -> str:
    """Map a 1-5 review score to a satisfaction bucket (NPS-style)."""
    if score >= 4:
        return "Promoter"
    if score == 3:
        return "Passive"
    return "Detractor"


def main() -> None:
    df = build_orders_base()
    d = df.dropna(subset=["review_score"]).copy()
    d["satisfaction"] = d["review_score"].apply(satisfaction_label)

    dist = d["satisfaction"].value_counts(normalize=True).mul(100).round(1)
    print("Satisfaction distribution (%):\n", dist)

    # NPS = % promoters - % detractors.
    promoters = (d["satisfaction"] == "Promoter").mean() * 100
    detractors = (d["satisfaction"] == "Detractor").mean() * 100
    print(f"\nNPS-style score: {promoters - detractors:.1f}")

    # Does late delivery hurt satisfaction?
    delivered = d[d["order_status"] == "delivered"].copy()
    delivered["on_time"] = (
        delivered["order_delivered_customer_date"] <= delivered["order_estimated_delivery_date"]
    )
    by_ontime = delivered.groupby("on_time")["review_score"].mean().round(2)
    print("\nAverage review score by on-time delivery:\n", by_ontime)

    out = config.OUTPUT_DIR / "satisfaction_by_state.csv"
    (d.groupby("customer_state")["review_score"].mean().round(2)
       .sort_values().to_csv(out))
    print(f"\nSaved {out}")


if __name__ == "__main__":
    main()
