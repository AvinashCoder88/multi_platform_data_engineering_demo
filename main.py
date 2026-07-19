from __future__ import annotations

import argparse
import logging

from core.pipeline import run_pipeline


def build_repository(platform: str):
    if platform == "databricks":
        from platforms.databricks.repository import DatabricksOrdersRepository
        return DatabricksOrdersRepository()
    if platform == "snowflake":
        from platforms.snowflake.repository import SnowflakeOrdersRepository
        return SnowflakeOrdersRepository()
    raise ValueError(f"Unsupported platform: {platform}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Run the shared orders ETL pipeline")
    parser.add_argument("--platform", choices=["databricks", "snowflake"], required=True)
    args = parser.parse_args()

    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")
    rows = run_pipeline(build_repository(args.platform))
    print(f"{args.platform.title()} pipeline completed. Rows written: {rows}")


if __name__ == "__main__":
    main()
