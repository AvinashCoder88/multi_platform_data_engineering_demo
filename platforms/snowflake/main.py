from __future__ import annotations

import logging

from core.pipeline import run_pipeline
from .repository import SnowflakeOrdersRepository


def main() -> None:
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")
    rows = run_pipeline(SnowflakeOrdersRepository())
    print(f"Snowflake pipeline completed. Rows written: {rows}")


if __name__ == "__main__":
    main()
