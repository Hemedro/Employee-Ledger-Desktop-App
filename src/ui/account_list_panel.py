from __future__ import annotations

import tkinter as tk


class AccountListPanel(tk.Frame):
    def __init__(self, master, on_select) -> None:
        super().__init__(master)
        self.on_select = on_select
        self.items: list[tuple[str, str]] = []
        self.listbox = tk.Listbox(self, exportselection=False, width=36)
        self.listbox.pack(fill=tk.BOTH, expand=True)
        self.listbox.bind("<<ListboxSelect>>", self._handle_select)

    def set_accounts(self, employees) -> None:
        self.listbox.delete(0, tk.END)
        self.items.clear()
        for employee in employees:
            label = f"{employee.full_name} | {employee.balance_direction.value} | {employee.current_balance:.2f}"
            self.items.append((employee.id, label))
            self.listbox.insert(tk.END, label)

    def _handle_select(self, _event) -> None:
        selected = self.listbox.curselection()
        if not selected:
            return
        employee_id, _ = self.items[selected[0]]
        self.on_select(employee_id)
