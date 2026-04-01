from __future__ import annotations

import sqlite3
from pathlib import Path

from storage.migrations import run_migrations


DEFAULT_DB_NAME = "employee_ledger.db"


def get_database_path(db_path: str | None = None) -> Path:
    return Path(db_path) if db_path else Path.cwd() / DEFAULT_DB_NAME


def create_connection(db_path: str | None = None) -> sqlite3.Connection:
    path = get_database_path(db_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(path)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")
    return connection


def init_database(db_path: str | None = None) -> sqlite3.Connection:
    connection = create_connection(db_path)
    run_migrations(connection)
    return connection
