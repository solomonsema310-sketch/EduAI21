import re

from sqlalchemy.engine import Engine
from sqlalchemy.schema import CreateIndex, CreateTable

from database.connection import Base


LEGACY_COLUMN_ALIASES: dict[tuple[str, str], tuple[str, ...]] = {
    ("users", "password_hash"): ("hashed_password",),
    ("users", "password_reset_token"): ("reset_password_token",),
    ("users", "password_reset_expires"): ("reset_password_expires",),
    ("courses", "teacher_id"): ("instructor_id",),
    ("enrollments", "user_id"): ("student_id",),
    ("payments", "amount"): ("total_amount",),
}


def _drop_legacy_indexes(
    connection, quote, table_name: str, column_name: str
) -> None:
    """Drop indexes that exist only for a legacy column being removed."""
    for index_row in connection.exec_driver_sql(
        f"PRAGMA index_list({quote(table_name)})"
    ).fetchall():
        index_name = index_row[1]
        indexed_columns = [
            info[2]
            for info in connection.exec_driver_sql(
                f"PRAGMA index_info({quote(index_name)})"
            ).fetchall()
        ]
        if indexed_columns == [column_name]:
            connection.exec_driver_sql(f"DROP INDEX {quote(index_name)}")


def _rebuild_table_without_legacy_column(
    connection, engine: Engine, quote, table, legacy_name: str
) -> None:
    """Rebuild a SQLite table to drop a legacy column referenced by a FK.

    SQLite cannot ``ALTER TABLE ... DROP COLUMN`` when the column is part of a
    table-level FOREIGN KEY, so the table is recreated from the current model
    schema and its rows copied across.
    """
    table_name = table.name
    temp_name = f"{table_name}__migrated"
    connection.exec_driver_sql(f"DROP TABLE IF EXISTS {quote(temp_name)}")

    ddl = str(CreateTable(table).compile(engine)).strip()
    ddl = re.sub(
        r"^CREATE TABLE\s+\S+", f"CREATE TABLE {quote(temp_name)}", ddl, count=1
    )
    connection.exec_driver_sql(ddl)

    old_columns = {
        row[1]
        for row in connection.exec_driver_sql(
            f"PRAGMA table_info({quote(table_name)})"
        )
    }
    shared = [column.name for column in table.columns if column.name in old_columns]
    columns_sql = ", ".join(quote(name) for name in shared)
    connection.exec_driver_sql(
        f"INSERT INTO {quote(temp_name)} ({columns_sql}) "
        f"SELECT {columns_sql} FROM {quote(table_name)}"
    )
    connection.exec_driver_sql(f"DROP TABLE {quote(table_name)}")
    connection.exec_driver_sql(
        f"ALTER TABLE {quote(temp_name)} RENAME TO {quote(table_name)}"
    )
    for index in table.indexes:
        connection.exec_driver_sql(str(CreateIndex(index).compile(engine)))


def upgrade_legacy_sqlite_schema(engine: Engine) -> list[str]:
    if engine.dialect.name != "sqlite":
        raise ValueError("The legacy schema upgrade only supports SQLite databases.")

    import models

    Base.metadata.create_all(bind=engine)
    quote = engine.dialect.identifier_preparer.quote
    upgraded_columns: list[str] = []
    with engine.begin() as connection:
        for table in Base.metadata.tables.values():
            table_name = table.name
            actual_columns = {
                row[1]
                for row in connection.exec_driver_sql(
                    f"PRAGMA table_info({quote(table_name)})"
                )
            }
            for column in table.columns:
                if column.name not in actual_columns:
                    column_type = column.type.compile(dialect=engine.dialect)
                    connection.exec_driver_sql(
                        f"ALTER TABLE {quote(table_name)} "
                        f"ADD COLUMN {quote(column.name)} {column_type}"
                    )
                    actual_columns.add(column.name)
                    upgraded_columns.append(f"{table_name}.{column.name}")

                for legacy_name in LEGACY_COLUMN_ALIASES.get(
                    (table_name, column.name), (),
                ):
                    if legacy_name not in actual_columns:
                        continue
                    connection.exec_driver_sql(
                        f"UPDATE {quote(table_name)} "
                        f"SET {quote(column.name)} = {quote(legacy_name)} "
                        f"WHERE {quote(column.name)} IS NULL "
                        f"AND {quote(legacy_name)} IS NOT NULL"
                    )
                    # The legacy column is usually NOT NULL without a default,
                    # which makes every insert via the current model fail.
                    try:
                        _drop_legacy_indexes(
                            connection, quote, table_name, legacy_name
                        )
                        connection.exec_driver_sql(
                            f"ALTER TABLE {quote(table_name)} "
                            f"DROP COLUMN {quote(legacy_name)}"
                        )
                    except Exception:
                        _rebuild_table_without_legacy_column(
                            connection, engine, quote, table, legacy_name
                        )
                    actual_columns.discard(legacy_name)
                    break

    return upgraded_columns
