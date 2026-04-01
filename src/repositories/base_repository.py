from __future__ import annotations

import sqlite3
from decimal import Decimal


class BaseRepository:
    def __init__(self, connection: sqlite3.Connection) -> None:
        self.connection = connection

    @staticmethod
    def as_decimal(value: str | None) -> Decimal:
        return Decimal(value or "0.00")
