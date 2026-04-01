from __future__ import annotations

from decimal import Decimal

from models.common import compute_balance_direction, now_iso
from models.employee import Employee
from repositories.base_repository import BaseRepository


class EmployeeRepository(BaseRepository):
    def create(self, employee_id: str, full_name: str, code: str = "", notes: str = "") -> None:
        timestamp = now_iso()
        self.connection.execute(
            """
            INSERT INTO employees(id, full_name, code, notes, is_archived, created_at, updated_at)
            VALUES (?, ?, ?, ?, 0, ?, ?)
            """,
            (employee_id, full_name, code, notes, timestamp, timestamp),
        )
        self.connection.commit()

    def update(self, employee_id: str, full_name: str, code: str, notes: str) -> None:
        self.connection.execute(
            """
            UPDATE employees
            SET full_name = ?, code = ?, notes = ?, updated_at = ?
            WHERE id = ?
            """,
            (full_name, code, notes, now_iso(), employee_id),
        )
        self.connection.commit()

    def archive(self, employee_id: str, is_archived: bool = True) -> None:
        self.connection.execute(
            "UPDATE employees SET is_archived = ?, updated_at = ? WHERE id = ?",
            (1 if is_archived else 0, now_iso(), employee_id),
        )
        self.connection.commit()

    def get(self, employee_id: str) -> Employee | None:
        row = self.connection.execute(
            """
            SELECT
                e.*,
                COALESCE(SUM(
                    CASE
                        WHEN t.direction = 'payable_to_employee' THEN CAST(t.open_amount AS REAL)
                        ELSE -CAST(t.open_amount AS REAL)
                    END
                ), 0.0) AS net_balance
            FROM employees e
            LEFT JOIN transactions t ON t.employee_id = e.id
            WHERE e.id = ?
            GROUP BY e.id
            """,
            (employee_id,),
        ).fetchone()
        return self._to_employee(row) if row else None

    def list(self, include_archived: bool = False) -> list[Employee]:
        query = """
            SELECT
                e.*,
                COALESCE(SUM(
                    CASE
                        WHEN t.direction = 'payable_to_employee' THEN CAST(t.open_amount AS REAL)
                        ELSE -CAST(t.open_amount AS REAL)
                    END
                ), 0.0) AS net_balance
            FROM employees e
            LEFT JOIN transactions t ON t.employee_id = e.id
        """
        if not include_archived:
            query += " WHERE e.is_archived = 0"
        query += " GROUP BY e.id ORDER BY e.is_archived ASC, e.full_name COLLATE NOCASE ASC"
        rows = self.connection.execute(query).fetchall()
        return [self._to_employee(row) for row in rows]

    def _to_employee(self, row) -> Employee:
        net_balance = Decimal(str(row["net_balance"])).quantize(Decimal("0.01"))
        return Employee(
            id=row["id"],
            full_name=row["full_name"],
            code=row["code"],
            notes=row["notes"],
            is_archived=bool(row["is_archived"]),
            current_balance=abs(net_balance),
            balance_direction=compute_balance_direction(net_balance),
            created_at=row["created_at"],
            updated_at=row["updated_at"],
        )
