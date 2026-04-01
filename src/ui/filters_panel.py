from __future__ import annotations

import tkinter as tk
from tkinter import ttk


class FiltersPanel(tk.LabelFrame):
    def __init__(self, master, on_apply) -> None:
        super().__init__(master, text="Filters")
        self.on_apply = on_apply
        self.date_from_var = tk.StringVar()
        self.date_to_var = tk.StringVar()
        self.direction_var = tk.StringVar()
        self.status_var = tk.StringVar()
        self.include_archived_var = tk.BooleanVar(value=False)
        self._build()

    def _build(self) -> None:
        tk.Label(self, text="From").grid(row=0, column=0, padx=4, pady=4)
        tk.Entry(self, textvariable=self.date_from_var, width=12).grid(row=0, column=1, padx=4, pady=4)
        tk.Label(self, text="To").grid(row=0, column=2, padx=4, pady=4)
        tk.Entry(self, textvariable=self.date_to_var, width=12).grid(row=0, column=3, padx=4, pady=4)
        ttk.Combobox(
            self,
            textvariable=self.direction_var,
            values=("", "payable_to_employee", "receivable_from_employee"),
            state="readonly",
            width=22,
        ).grid(row=0, column=4, padx=4, pady=4)
        ttk.Combobox(
            self,
            textvariable=self.status_var,
            values=("", "open", "partially_settled", "settled"),
            state="readonly",
            width=18,
        ).grid(row=0, column=5, padx=4, pady=4)
        tk.Checkbutton(self, text="Include archived", variable=self.include_archived_var).grid(
            row=0, column=6, padx=4, pady=4
        )
        tk.Button(self, text="Apply", command=self._apply).grid(row=0, column=7, padx=4, pady=4)

    def _apply(self) -> None:
        self.on_apply(
            {
                "date_from": self.date_from_var.get(),
                "date_to": self.date_to_var.get(),
                "direction": self.direction_var.get(),
                "status": self.status_var.get(),
                "include_archived": self.include_archived_var.get(),
            }
        )
