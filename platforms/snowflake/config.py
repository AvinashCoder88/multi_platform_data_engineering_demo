import os
from pathlib import Path

from dotenv import load_dotenv


PROJECT_ROOT = Path(__file__).resolve().parents[2]
ENV_FILE = PROJECT_ROOT / "config" / ".env.snowflake"

if not ENV_FILE.exists():
    raise FileNotFoundError(
        f"Snowflake environment file not found: {ENV_FILE}"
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
        "account": _required("SNOWFLAKE_ACCOUNT"),
        "user": _required("SNOWFLAKE_USER"),
        "password": _required("SNOWFLAKE_PASSWORD"),
        "warehouse": _required("SNOWFLAKE_WAREHOUSE"),
        "database": _required("SNOWFLAKE_DATABASE"),
        "schema": _required("SNOWFLAKE_SCHEMA"),
        "role": _required("SNOWFLAKE_ROLE"),
    }