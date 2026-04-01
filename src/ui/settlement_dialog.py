from __future__ import annotations

import tkinter as tk
from tkinter import ttk


class SettlementDialog(tk.Toplevel):
    def __init__(self, master, transaction, on_submit) -> None:
        super().__init__(master)
        self.title("Settle Transaction")
        self.on_submit = on_submit
        self.transaction = transaction
        self.date_var = tk.StringVar()
        self.amount_var = tk.StringVar(value=f"{transaction.open_amount:.2f}")
        self.type_var = tk.StringVar(
            value="paid" if transaction.direction.value == "payable_to_employee" else "received"
        )
        self.description_var = tk.StringVar()
        self.receipt_var = tk.StringVar()
        self._build()

    def _build(self) -> None:
        tk.Label(self, text=f"Remaining open amount: {self.transaction.open_amount:.2f}").grid(
            row=0, column=0, columnspan=2, sticky="w", padx=8, pady=8
        )
        fields = [
            ("Settlement Date", self.date_var),
            ("Amount", self.amount_var),
            ("Description", self.description_var),
            ("Receipt Reference", self.receipt_var),
        ]
        for row, (label, variable) in enumerate(fields, start=1):
            tk.Label(self, text=label).grid(row=row, column=0, sticky="w", padx=8, pady=4)
            tk.Entry(self, textvariable=variable, width=32).grid(row=row, column=1, sticky="ew", padx=8, pady=4)
        tk.Label(self, text="Action").grid(row=5, column=0, sticky="w", padx=8, pady=4)
        ttk.Combobox(
            self,
            textvariable=self.type_var,
            values=("paid", "received", "receipt_offset"),
            state="readonly",
            width=29,
        ).grid(row=5, column=1, sticky="ew", padx=8, pady=4)
        tk.Button(self, text="Save Settlement", command=self._submit).grid(row=6, column=0, columnspan=2, pady=10)
        self.columnconfigure(1, weight=1)

    def _submit(self) -> None:
        self.on_submit(
            {
                "transaction_id": self.transaction.id,
                "settlement_date": self.date_var.get(),
                "amount": self.amount_var.get(),
                "settlement_type": self.type_var.get(),
                "description": self.description_var.get(),
                "receipt_reference": self.receipt_var.get(),
            }
        )
        self.destroy()
