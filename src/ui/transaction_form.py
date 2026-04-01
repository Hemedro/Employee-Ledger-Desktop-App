from __future__ import annotations

import tkinter as tk
from tkinter import ttk


class TransactionForm(tk.LabelFrame):
    def __init__(self, master, on_submit) -> None:
        super().__init__(master, text="Transaction")
        self.on_submit = on_submit
        self.mode = tk.StringVar(value="create")
        self.transaction_id: str | None = None
        self.date_var = tk.StringVar()
        self.amount_var = tk.StringVar()
        self.direction_var = tk.StringVar(value="payable_to_employee")
        self.description_var = tk.StringVar()
        self.receipt_var = tk.StringVar()
        self.correction_note_var = tk.StringVar()
        self._build()

    def _build(self) -> None:
        fields = [
            ("Date (YYYY-MM-DD)", self.date_var),
            ("Amount", self.amount_var),
            ("Description", self.description_var),
            ("Receipt Reference", self.receipt_var),
            ("Correction Note", self.correction_note_var),
        ]
        for row, (label, variable) in enumerate(fields):
            tk.Label(self, text=label).grid(row=row, column=0, sticky="w", padx=4, pady=2)
            tk.Entry(self, textvariable=variable, width=30).grid(row=row, column=1, sticky="ew", padx=4, pady=2)
        tk.Label(self, text="Direction").grid(row=5, column=0, sticky="w", padx=4, pady=2)
        ttk.Combobox(
            self,
            textvariable=self.direction_var,
            values=("payable_to_employee", "receivable_from_employee"),
            state="readonly",
            width=27,
        ).grid(row=5, column=1, sticky="ew", padx=4, pady=2)
        tk.Button(self, text="Save Transaction", command=self._submit).grid(row=6, column=0, columnspan=2, pady=8)
        self.columnconfigure(1, weight=1)

    def load_transaction(self, transaction) -> None:
        self.mode.set("edit")
        self.transaction_id = transaction.id
        self.date_var.set(transaction.transaction_date)
        self.amount_var.set(f"{transaction.amount:.2f}")
        self.direction_var.set(transaction.direction.value)
        self.description_var.set(transaction.description)
        self.receipt_var.set(transaction.receipt_reference)
        self.correction_note_var.set("")

    def clear(self) -> None:
        self.mode.set("create")
        self.transaction_id = None
        self.date_var.set("")
        self.amount_var.set("")
        self.direction_var.set("payable_to_employee")
        self.description_var.set("")
        self.receipt_var.set("")
        self.correction_note_var.set("")

    def _submit(self) -> None:
        self.on_submit(
            {
                "mode": self.mode.get(),
                "transaction_id": self.transaction_id,
                "transaction_date": self.date_var.get(),
                "amount": self.amount_var.get(),
                "direction": self.direction_var.get(),
                "description": self.description_var.get(),
                "receipt_reference": self.receipt_var.get(),
                "correction_note": self.correction_note_var.get(),
            }
        )
