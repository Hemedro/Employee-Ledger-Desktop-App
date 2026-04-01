from __future__ import annotations

from decimal import Decimal

from models.common import SettlementType, now_iso
from models.settlement import Settlement
from repositories.base_repository import BaseRepository


class SettlementRepository(BaseRepository):
    def create(
        self,
        settlement_id: str,
        transaction_id: str,
        settlement_date: str,
        settlement_type: SettlementType,
        amount: Decimal,
        description: str,
        receipt_reference: str,
    ) -> None:
        self.connection.execute(
            """
            INSERT INTO settlements(
                id, transaction_id, settlement_date, settlement_type, amount,
                description, receipt_reference, created_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                settlement_id,
                transaction_id,
                settlement_date,
                settlement_type.value,
                str(amount),
                description,
                receipt_reference,
                now_iso(),
            ),
        )
        self.connection.commit()

    def list_by_transaction(self, transaction_id: str) -> list[Settlement]:
        rows = self.connection.execute(
            """
            SELECT * FROM settlements
            WHERE transaction_id = ?
            ORDER BY settlement_date DESC, created_at DESC
            """,
            (transaction_id,),
        ).fetchall()
        return [self._to_settlement(row) for row in rows]

    def _to_settlement(self, row) -> Settlement:
        return Settlement(
            id=row["id"],
            transaction_id=row["transaction_id"],
            settlement_date=row["settlement_date"],
            settlement_type=SettlementType(row["settlement_type"]),
            amount=Decimal(row["amount"]),
            description=row["description"],
            receipt_reference=row["receipt_reference"],
            created_at=row["created_at"],
        )
