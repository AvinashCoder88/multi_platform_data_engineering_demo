from __future__ import annotations

import logging
from typing import Protocol

import pandas as pd

from .transformers import clean_orders
from .validation import validate_cleaned_orders

logger = logging.getLogger(__name__)


class OrdersRepository(Protocol):
    def read_orders(self) -> pd.DataFrame: ...
    def replace_orders(self, df: pd.DataFrame) -> int: ...


def run_pipeline(repository: OrdersRepository) -> int:
    logger.info("Reading orders")
    raw_df = repository.read_orders()
    logger.info("Read %s rows", len(raw_df))

    cleaned_df = clean_orders(raw_df)
    validate_cleaned_orders(cleaned_df)
    logger.info("Transformation and validation completed")

    rows_written = repository.replace_orders(cleaned_df)
    if rows_written != len(cleaned_df):
        raise RuntimeError(
            f"Row count mismatch: transformed={len(cleaned_df)}, written={rows_written}"
        )

    logger.info("Wrote %s rows", rows_written)
    return rows_written
