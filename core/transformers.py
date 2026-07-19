from __future__ import annotations

import numpy as np
import pandas as pd

REQUIRED_SOURCE_COLUMNS = {
    "order_id",
    "customer_id",
    "customer_name",
    "order_amount",
    "order_date",
}

OUTPUT_COLUMNS = [
    "order_id",
    "customer_id",
    "customer_name",
    "order_amount",
    "order_date",
    "discount",
    "final_amount",
    "load_date",
]


def clean_orders(orders_df: pd.DataFrame) -> pd.DataFrame:
    """Apply the shared order-cleaning and discount rules."""
    missing = sorted(REQUIRED_SOURCE_COLUMNS - set(orders_df.columns))
    if missing:
        raise ValueError(f"Missing required source columns: {missing}")

    df = orders_df.copy()
    df["order_amount"] = pd.to_numeric(df["order_amount"], errors="coerce").fillna(0.0)
    df["customer_name"] = df["customer_name"].fillna("UNKNOWN").astype(str).str.strip().str.upper()
    df["discount"] = np.where(df["order_amount"] > 1000, 100.0, 0.0)
    df["final_amount"] = df["order_amount"] - df["discount"]
    df["order_date"] = pd.to_datetime(df["order_date"], errors="raise").dt.date
    df["load_date"] = pd.Timestamp.today().date()
    return df[OUTPUT_COLUMNS]
