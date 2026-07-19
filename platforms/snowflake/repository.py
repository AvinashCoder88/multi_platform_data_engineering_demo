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


class SnowflakeOrdersRepository:
    def __init__(self) -> None:
        cfg = settings()
        prefix = f"{cfg['database']}.{cfg['schema']}"
        self.source_table = f"{prefix}.RAW_ORDERS"
        self.target_table = f"{prefix}.CLEANED_ORDERS"

    def read_orders(self) -> pd.DataFrame:
        query = f"""
            SELECT ORDER_ID, CUSTOMER_ID, CUSTOMER_NAME, ORDER_AMOUNT, ORDER_DATE
            FROM {self.source_table}
            ORDER BY ORDER_ID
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
            raise ValueError(f"Missing columns for Snowflake load: {missing}")

        snowflake_columns = [column.upper() for column in OUTPUT_COLUMNS]
        placeholders = ", ".join(["%s"] * len(OUTPUT_COLUMNS))
        columns = ", ".join(snowflake_columns)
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
            connection.commit()
        return len(records)
