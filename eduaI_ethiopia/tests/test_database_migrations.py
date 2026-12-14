from sqlalchemy import create_engine, inspect

from database.migrations import upgrade_legacy_sqlite_schema


def test_legacy_sqlite_upgrade_preserves_user_credentials_and_adds_tables(
    tmp_path,
) -> None:
    engine = create_engine(f"sqlite:///{tmp_path / 'legacy.db'}")
    with engine.begin() as connection:
        connection.exec_driver_sql(
            "CREATE TABLE users ("
            "id INTEGER PRIMARY KEY, "
            "email VARCHAR(255), "
            "username VARCHAR(100), "
            "hashed_password VARCHAR(255), "
            "reset_password_token VARCHAR(255), "
            "reset_password_expires DATETIME)"
        )
        connection.exec_driver_sql(
            "INSERT INTO users "
            "(id, email, username, hashed_password, reset_password_token, reset_password_expires) "
            "VALUES (1, 'student@example.com', 'student01', 'legacy-hash', 'reset-token', "
            "'2030-01-01 00:00:00')"
        )

    upgraded_columns = upgrade_legacy_sqlite_schema(engine)

    with engine.connect() as connection:
        row = connection.exec_driver_sql(
            "SELECT password_hash, password_reset_token, password_reset_expires "
            "FROM users WHERE id = 1"
        ).one()
    tables = set(inspect(engine).get_table_names())
    engine.dispose()

    assert row == ("legacy-hash", "reset-token", "2030-01-01 00:00:00")
    assert "users.password_hash" in upgraded_columns
    assert "quiz_attempts" in tables
    assert "subscriptions" in tables
