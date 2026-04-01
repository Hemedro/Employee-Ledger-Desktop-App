from __future__ import annotations

from decimal import Decimal

from models.common import Direction, TransactionStatus, now_iso
from models.transaction import Transaction
from repositories.base_repository import BaseRepository


class TransactionRepository(BaseRepository):
    def create(
        self,
        transaction_id: str,
        employee_id: str,
        transaction_date: str,
        direction: Direction,
        amount: Decimal,
        description: str,
        receipt_reference: str,
    ) -> None:
        timestamp = now_iso()
        self.connection.execute(
            """
            INSERT INTO transactions(
                id, employee_id, transaction_date, direction, amount, description,
                receipt_reference, status, open_amount, correction_note, created_at, updated_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, '', ?, ?)
            """,
            (
                transaction_id,
                employee_id,
                transaction_date,
                direction.value,
                str(amount),
                description,
                receipt_reference,
                TransactionStatus.OPEN.value,
                str(amount),
                timestamp,
                timestamp,
            ),
        )
        self.connection.commit()

    def update(
        self,
        transaction_id: str,
        transaction_date: str,
        amount: Decimal,
        direction: Direction,
        description: str,
        receipt_reference: str,
        correction_note: str,
    ) -> None:
        self.connection.execute(
            """
            UPDATE transactions
            SET transaction_date = ?, amount = ?, open_amount = ?, direction = ?,
                description = ?, receipt_reference = ?, correction_note = ?, updated_at = ?
            WHERE id = ?
            """,
            (
                transaction_date,
                str(amount),
                str(amount),
                direction.value,
                description,
                receipt_reference,
                correction_note,
                now_iso(),
                transaction_id,
            ),
        )
        self.connection.commit()

    def update_post_settlement(
        self,
        transaction_id: str,
        description: str,
        receipt_reference: str,
        correction_note: str,
    ) -> None:
        self.connection.execute(
            """
            UPDATE transactions
            SET description = ?, receipt_reference = ?, correction_note = ?, updated_at = ?
            WHERE id = ?
            """,
            (description, receipt_reference, correction_note, now_iso(), transaction_id),
        )
        self.connection.commit()

    def set_open_amount(self, transaction_id: str, open_amount: Decimal, status: TransactionStatus) -> None:
        self.connection.execute(
            "UPDATE transactions SET open_amount = ?, status = ?, updated_at = ? WHERE id = ?",
            (str(open_amount), status.value, now_iso(), transaction_id),
        )
        self.connection.commit()

    def get(self, transaction_id: str) -> Transaction | None:
        row = self.connection.execute("SELECT * FROM transactions WHERE id = ?", (transaction_id,)).fetchone()
        return self._to_transaction(row) if row else None

    def list_by_employee(self, employee_id: str) -> list[Transaction]:
        rows = self.connection.execute(
            """
            SELECT * FROM transactions
            WHERE employee_id = ?
            ORDER BY transaction_date DESC, created_at DESC
            """,
            (employee_id,),
        ).fetchall()
        return [self._to_transaction(row) for row in rows]

    def list_filtered(
        self,
        employee_id: str | None = None,
        date_from: str | None = None,
        date_to: str | None = None,
        direction: str | None = None,
        status: str | None = None,
        include_archived: bool = False,
    ) -> list[dict]:
        query = """
            SELECT
                t.*,
                e.full_name,
                e.is_archived,
                COALESCE((
                    SELECT SUM(CAST(s.amount AS REAL))
                    FROM settlements s
                    WHERE s.transaction_id = t.id
                ), 0.0) AS total_settled_amount,
                (
                    SELECT s2.settlement_date
                    FROM settlements s2
                    WHERE s2.transaction_id = t.id
                    ORDER BY s2.settlement_date DESC, s2.created_at DESC
                    LIMIT 1
                ) AS last_settlement_date
            FROM transactions t
            JOIN employees e ON e.id = t.employee_id
            WHERE 1 = 1
        """
        params: list[object] = []
        if employee_id:
            query += " AND t.employee_id = ?"
            params.append(employee_id)
        if date_from:
            query += " AND t.transaction_date >= ?"
            params.append(date_from)
        if date_to:
            query += " AND t.transaction_date <= ?"
            params.append(date_to)
        if direction:
            query += " AND t.direction = ?"
            params.append(direction)
        if status:
            query += " AND t.status = ?"
            params.append(status)
        if not include_archived:
            query += " AND e.is_archived = 0"
        query += " ORDER BY t.transaction_date DESC, t.created_at DESC"
        return [dict(row) for row in self.connection.execute(query, tuple(params)).fetchall()]

    def _to_transaction(self, row) -> Transaction:
        return Transaction(
            id=row["id"],
            employee_id=row["employee_id"],
            transaction_date=row["transaction_date"],
            direction=Direction(row["direction"]),
            amount=Decimal(row["amount"]),
            description=row["description"],
            receipt_reference=row["receipt_reference"],
            status=TransactionStatus(row["status"]),
            open_amount=Decimal(row["open_amount"]),
            correction_note=row["correction_note"],
            created_at=row["created_at"],
            updated_at=row["updated_at"],
        )
