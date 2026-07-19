from __future__ import annotations

import logging

from core.pipeline import run_pipeline
from .repository import DatabricksOrdersRepository


def main() -> None:
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")
    rows = run_pipeline(DatabricksOrdersRepository())
    print(f"Databricks pipeline completed. Rows written: {rows}")


if __name__ == "__main__":
    main()
