from __future__ import annotations

import pandas as pd

from .transformers import OUTPUT_COLUMNS


def validate_cleaned_orders(df: pd.DataFrame) -> None:
    missing = [column for column in OUTPUT_COLUMNS if column not in df.columns]
    if missing:
        raise ValueError(f"Cleaned data is missing columns: {missing}")
    if df["order_id"].isna().any():
        raise ValueError("order_id cannot contain null values")
    if df["order_id"].duplicated().any():
        duplicates = df.loc[df["order_id"].duplicated(), "order_id"].tolist()
        raise ValueError(f"Duplicate order_id values found: {duplicates}")
    if (df["order_amount"] < 0).any():
        raise ValueError("order_amount cannot be negative")
    if (df["final_amount"] < 0).any():
        raise ValueError("final_amount cannot be negative")
