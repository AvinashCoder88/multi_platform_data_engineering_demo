from __future__ import annotations

from .connection import get_connection


def main() -> None:
    with get_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute(
                "SELECT current_user(), current_catalog(), current_schema()"
            )
            user, catalog, schema = cursor.fetchone()
    print(f"Connected as {user}; catalog={catalog}; schema={schema}")


if __name__ == "__main__":
    main()
