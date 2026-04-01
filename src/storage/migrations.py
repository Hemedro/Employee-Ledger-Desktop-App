from __future__ import annotations

import sqlite3


SCHEMA = """
PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS employees (
    id TEXT PRIMARY KEY,
    full_name TEXT NOT NULL,
    code TEXT NOT NULL DEFAULT '',
    notes TEXT NOT NULL DEFAULT '',
    is_archived INTEGER NOT NULL DEFAULT 0,
    created_at TEXT NOT NULL,
    updated_at TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS transactions (
    id TEXT PRIMARY KEY,
    employee_id TEXT NOT NULL REFERENCES employees(id) ON DELETE RESTRICT,
    transaction_date TEXT NOT NULL,
    direction TEXT NOT NULL,
    amount TEXT NOT NULL,
    description TEXT NOT NULL,
    receipt_reference TEXT NOT NULL DEFAULT '',
    status TEXT NOT NULL,
    open_amount TEXT NOT NULL,
    correction_note TEXT NOT NULL DEFAULT '',
    created_at TEXT NOT NULL,
    updated_at TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS settlements (
    id TEXT PRIMARY KEY,
    transaction_id TEXT NOT NULL REFERENCES transactions(id) ON DELETE RESTRICT,
    settlement_date TEXT NOT NULL,
    settlement_type TEXT NOT NULL,
    amount TEXT NOT NULL,
    description TEXT NOT NULL,
    receipt_reference TEXT NOT NULL DEFAULT '',
    created_at TEXT NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_transactions_employee_date
ON transactions(employee_id, transaction_date DESC, created_at DESC);

CREATE INDEX IF NOT EXISTS idx_settlements_transaction
ON settlements(transaction_id, settlement_date DESC, created_at DESC);
"""


def run_migrations(connection: sqlite3.Connection) -> None:
    connection.executescript(SCHEMA)
    connection.commit()
