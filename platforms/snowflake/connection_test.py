from __future__ import annotations

from .connection import get_connection


def main() -> None:
    with get_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute(
                "SELECT CURRENT_USER(), CURRENT_ROLE(), CURRENT_WAREHOUSE(), CURRENT_DATABASE(), CURRENT_SCHEMA()"
            )
            user, role, warehouse, database, schema = cursor.fetchone()
    print(
        f"Connected as {user}; role={role}; warehouse={warehouse}; "
        f"database={database}; schema={schema}"
    )


if __name__ == "__main__":
    main()
