import os
from pathlib import Path

from dotenv import load_dotenv


PROJECT_ROOT = Path(__file__).resolve().parents[2]
ENV_FILE = PROJECT_ROOT / "config" / ".env.databricks"

if not ENV_FILE.exists():
    raise FileNotFoundError(
        f"Databricks environment file not found: {ENV_FILE}"
    )

load_dotenv(
    dotenv_path=ENV_FILE,
    override=True,
)


def _required(name: str) -> str:
    value = os.getenv(name)

    if not value:
        raise ValueError(
            f"Missing required environment variable: {name}"
        )

    return value.strip()


def settings() -> dict[str, str]:
    return {
        "server_hostname": _required(
            "DATABRICKS_SERVER_HOSTNAME"
        ),
        "http_path": _required(
            "DATABRICKS_HTTP_PATH"
        ),
        "catalog": _required(
            "DATABRICKS_CATALOG"
        ),
        "schema": _required(
            "DATABRICKS_SCHEMA"
        ),
    }