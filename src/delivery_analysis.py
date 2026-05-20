"""Delivery performance analysis: lead times and on-time delivery rate."""
from __future__ import annotations

import matplotlib
matplotlib.use("Agg")  # headless backend for saving figures
import matplotlib.pyplot as plt

import config
from load_data import build_orders_base


def main() -> None:
    df = build_orders_base()
    d = df[df["order_status"] == "delivered"].copy()

    # Actual delivery time (purchase -> delivered to customer), in days.
    d["delivery_days"] = (d["order_delivered_customer_date"] - d["order_purchase_timestamp"]).dt.days

    # On-time: delivered on or before the estimated date.
    d["on_time"] = d["order_delivered_customer_date"] <= d["order_estimated_delivery_date"]

    # Estimation gap: positive means delivered earlier than promised.
    d["estimation_gap_days"] = (d["order_estimated_delivery_date"] - d["order_delivered_customer_date"]).dt.days

    print(f"Delivered orders            : {len(d):,}")
    print(f"Median delivery time (days) : {d['delivery_days'].median():.1f}")
    print(f"On-time delivery rate       : {d['on_time'].mean() * 100:.1f}%")
    print(f"Avg estimation gap (days)   : {d['estimation_gap_days'].mean():.1f}")

    # Delivery time by state (top 10 by volume).
    by_state = (
        d.groupby("customer_state")
        .agg(orders=("order_id", "count"),
             median_delivery_days=("delivery_days", "median"),
             on_time_rate=("on_time", "mean"))
        .sort_values("orders", ascending=False)
        .head(10)
    )
    print("\nDelivery by state (top 10 by volume):\n", by_state.round(2))

    fig, ax = plt.subplots(figsize=(8, 4))
    d["delivery_days"].clip(0, 60).hist(bins=40, ax=ax)
    ax.set_title("Delivery time distribution (days)")
    ax.set_xlabel("Days from purchase to delivery")
    ax.set_ylabel("Orders")
    fig.tight_layout()
    out = config.OUTPUT_DIR / "delivery_time_distribution.png"
    fig.savefig(out, dpi=150)
    print(f"\nSaved {out}")


if __name__ == "__main__":
    main()
