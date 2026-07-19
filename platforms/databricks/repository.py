from __future__ import annotations

from datetime import date, datetime
from typing import Any

import pandas as pd

from core.transformers import OUTPUT_COLUMNS
from .config import settings
from .connection import get_connection


def _normalize(value: Any) -> Any:
    if pd.isna(value):
        return None
    if isinstance(value, pd.Timestamp):
        return value.to_pydatetime()
    if isinstance(value, (date, datetime)):
        return value
    if hasattr(value, "item"):
        return value.item()
    return value


class DatabricksOrdersRepository:
    def __init__(self) -> None:
        cfg = settings()
        prefix = f"{cfg['catalog']}.{cfg['schema']}"
        self.source_table = f"{prefix}.raw_orders"
        self.target_table = f"{prefix}.cleaned_orders"

    def read_orders(self) -> pd.DataFrame:
        query = f"""
            SELECT order_id, customer_id, customer_name, order_amount, order_date
            FROM {self.source_table}
            ORDER BY order_id
        """
        with get_connection() as connection:
            with connection.cursor() as cursor:
                cursor.execute(query)
                rows = cursor.fetchall()
                columns = [item[0].lower() for item in cursor.description]
        return pd.DataFrame(rows, columns=columns)

    def replace_orders(self, df: pd.DataFrame) -> int:
        missing = [column for column in OUTPUT_COLUMNS if column not in df.columns]
        if missing:
            raise ValueError(f"Missing columns for Databricks load: {missing}")

        placeholders = ", ".join(["?"] * len(OUTPUT_COLUMNS))
        columns = ", ".join(OUTPUT_COLUMNS)
        insert_sql = f"INSERT INTO {self.target_table} ({columns}) VALUES ({placeholders})"
        records = [
            tuple(_normalize(value) for value in row)
            for row in df[OUTPUT_COLUMNS].itertuples(index=False, name=None)
        ]

        with get_connection() as connection:
            with connection.cursor() as cursor:
                cursor.execute(f"TRUNCATE TABLE {self.target_table}")
                if records:
                    cursor.executemany(insert_sql, records)
        return len(records)
