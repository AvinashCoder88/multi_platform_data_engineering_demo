from __future__ import annotations

from databricks import sql

from .config import settings


def get_connection():
    cfg = settings()
    return sql.connect(
        server_hostname=cfg["server_hostname"],
        http_path=cfg["http_path"],
        auth_type="databricks-oauth",
        catalog=cfg["catalog"],
        schema=cfg["schema"],
    )
