from datetime import datetime, timezone
from pathlib import Path
from collections import Counter
import sqlite3

from database.connection import engine
from database.migrations import upgrade_legacy_sqlite_schema


def _backup_database(database_path: Path) -> Path:
    timestamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
    backup_path = database_path.with_name(
        f"{database_path.stem}.backup-{timestamp}{database_path.suffix}"
    )
    source = sqlite3.connect(database_path)
    backup = sqlite3.connect(backup_path)
    try:
        source.backup(backup)
        result = backup.execute("PRAGMA integrity_check").fetchone()
    except Exception:
        backup_path.unlink(missing_ok=True)
        raise
    finally:
        backup.close()
        source.close()
    if result is None or result[0] != "ok":
        backup_path.unlink(missing_ok=True)
        raise RuntimeError(f"SQLite backup integrity check failed: {backup_path}")
    return backup_path


def main() -> None:
    if engine.dialect.name != "sqlite":
        raise RuntimeError("The legacy database migration requires SQLite.")

    database_path = Path(engine.url.database or "").resolve()
    if not database_path.is_file():
        raise FileNotFoundError(f"SQLite database not found: {database_path}")

    backup_path = _backup_database(database_path)
    print(f"Backup created: {backup_path}")
    try:
        upgraded_columns = upgrade_legacy_sqlite_schema(engine)
    except Exception:
        engine.dispose()
        with sqlite3.connect(backup_path) as backup:
            with sqlite3.connect(database_path) as original:
                backup.backup(original)
        raise

    counts_by_table = Counter(column.split(".", 1)[0] for column in upgraded_columns)
    print(
        f"Schema upgrade complete; added {len(upgraded_columns)} columns "
        f"across {len(counts_by_table)} tables."
    )
    for table, count in sorted(counts_by_table.items()):
        print(f"  {table}: {count}")


if __name__ == "__main__":
    main()
