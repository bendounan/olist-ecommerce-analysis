"""Load Olist tables and build a clean analytical base table."""
from __future__ import annotations

import pandas as pd

import config

DATE_COLS = [
    "order_purchase_timestamp",
    "order_approved_at",
    "order_delivered_carrier_date",
    "order_delivered_customer_date",
    "order_estimated_delivery_date",
]


def _read(name: str) -> pd.DataFrame:
    """Read one Olist table by its logical name."""
    return pd.read_csv(config.DATA_DIR / config.FILES[name])


def load_tables() -> dict[str, pd.DataFrame]:
    """Load all tables into a dictionary."""
    return {name: _read(name) for name in config.FILES}


def build_orders_base() -> pd.DataFrame:
    """Build an order-level table enriched with customer, payment and review data.

    One row per order, with the customer's stable id, total payment, review score
    and parsed timestamps. This is the backbone for RFM, delivery and NPS analyses.
    """
    orders = _read("orders")
    customers = _read("customers")
    payments = _read("payments")
    reviews = _read("reviews")

    # Parse all date columns.
    for col in DATE_COLS:
        if col in orders.columns:
            orders[col] = pd.to_datetime(orders[col], errors="coerce")

    # Aggregate payments and reviews to one row per order.
    pay = payments.groupby("order_id", as_index=False)["payment_value"].sum()
    rev = reviews.groupby("order_id", as_index=False)["review_score"].mean()

    df = (
        orders
        .merge(customers[["customer_id", "customer_unique_id", "customer_state"]], on="customer_id", how="left")
        .merge(pay, on="order_id", how="left")
        .merge(rev, on="order_id", how="left")
    )
    return df


if __name__ == "__main__":
    base = build_orders_base()
    print(f"Loaded {len(base):,} orders from {config.DATA_DIR}")
    print(base[["order_id", "customer_unique_id", "order_status", "payment_value", "review_score"]].head())
