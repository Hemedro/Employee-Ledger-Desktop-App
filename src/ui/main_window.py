from __future__ import annotations

import tkinter as tk
from tkinter import filedialog, messagebox, ttk

from models.common import ValidationError
from repositories.transaction_repository import TransactionRepository
from services.employee_service import EmployeeService
from services.export_service import ExportService
from services.ledger_service import LedgerService
from services.settlement_service import SettlementService
from ui.account_list_panel import AccountListPanel
from ui.error_handlers import show_unexpected_error, show_validation_error
from ui.filters_panel import FiltersPanel
from ui.settlement_dialog import SettlementDialog
from ui.transaction_form import TransactionForm


class MainWindow(tk.Tk):
    def __init__(
        self,
        employee_service: EmployeeService,
        ledger_service: LedgerService,
        settlement_service: SettlementService,
        export_service: ExportService,
        transaction_repository: TransactionRepository,
    ) -> None:
        super().__init__()
        self.title("Employee Ledger Desktop App")
        self.geometry("1180x760")
        self.employee_service = employee_service
        self.ledger_service = ledger_service
        self.settlement_service = settlement_service
        self.export_service = export_service
        self.transaction_repository = transaction_repository
        self.selected_employee_id: str | None = None
        self.selected_transaction_id: str | None = None
        self._build()
        self.refresh_employees()

    def _build(self) -> None:
        left = tk.Frame(self)
        left.pack(side=tk.LEFT, fill=tk.Y, padx=8, pady=8)
        right = tk.Frame(self)
        right.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=8, pady=8)

        tk.Label(left, text="Employees", font=("Segoe UI", 12, "bold")).pack(anchor="w")
        self.account_panel = AccountListPanel(left, self.on_employee_selected)
        self.account_panel.pack(fill=tk.BOTH, expand=True)

        form = tk.LabelFrame(left, text="Employee")
        form.pack(fill=tk.X, pady=8)
        self.employee_name_var = tk.StringVar()
        self.employee_code_var = tk.StringVar()
        self.employee_notes_var = tk.StringVar()
        for idx, (label, variable) in enumerate(
            [("Name", self.employee_name_var), ("Code", self.employee_code_var), ("Notes", self.employee_notes_var)]
        ):
            tk.Label(form, text=label).grid(row=idx, column=0, sticky="w", padx=4, pady=2)
            tk.Entry(form, textvariable=variable, width=26).grid(row=idx, column=1, sticky="ew", padx=4, pady=2)
        tk.Button(form, text="Add Employee", command=self.create_employee).grid(row=3, column=0, columnspan=2, pady=6)
        tk.Button(form, text="Update Selected", command=self.update_employee).grid(row=4, column=0, columnspan=2, pady=2)

        self.summary_var = tk.StringVar(value="No employee selected.")
        tk.Label(right, textvariable=self.summary_var, font=("Segoe UI", 11, "bold")).pack(anchor="w")
        self.totals_var = tk.StringVar(value="")
        tk.Label(right, textvariable=self.totals_var).pack(anchor="w")

        self.filters_panel = FiltersPanel(right, self.apply_filters)
        self.filters_panel.pack(fill=tk.X, pady=(6, 8))

        self.tree = ttk.Treeview(
            right,
            columns=("date", "direction", "amount", "open", "status", "description", "receipt"),
            show="headings",
            height=18,
        )
        for column, label, width in (
            ("date", "Date", 100),
            ("direction", "Direction", 165),
            ("amount", "Amount", 90),
            ("open", "Open", 90),
            ("status", "Status", 130),
            ("description", "Description", 330),
            ("receipt", "Receipt", 180),
        ):
            self.tree.heading(column, text=label)
            self.tree.column(column, width=width, anchor="w")
        self.tree.pack(fill=tk.BOTH, expand=True)
        self.tree.bind("<<TreeviewSelect>>", self.on_transaction_selected)

        actions = tk.Frame(right)
        actions.pack(fill=tk.X, pady=8)
        tk.Button(actions, text="Settle Selected", command=self.open_settlement_dialog).pack(side=tk.LEFT, padx=4)
        tk.Button(actions, text="Load Transaction", command=self.load_selected_transaction).pack(side=tk.LEFT, padx=4)
        tk.Button(actions, text="Export CSV", command=self.export_csv).pack(side=tk.LEFT, padx=4)
        tk.Button(actions, text="Archive Employee", command=self.archive_selected_employee).pack(side=tk.LEFT, padx=4)
        tk.Button(actions, text="Refresh", command=self.refresh_current_view).pack(side=tk.LEFT, padx=4)

        self.transaction_form = TransactionForm(right, self.save_transaction)
        self.transaction_form.pack(fill=tk.X, pady=8)

    def create_employee(self) -> None:
        try:
            employee_id = self.employee_service.create_employee(
                self.employee_name_var.get(),
                self.employee_code_var.get(),
                self.employee_notes_var.get(),
            )
            self.employee_name_var.set("")
            self.employee_code_var.set("")
            self.employee_notes_var.set("")
            self.refresh_employees()
            self.on_employee_selected(employee_id)
        except ValidationError as error:
            show_validation_error(error)
        except Exception as error:  # pragma: no cover
            show_unexpected_error(error)

    def update_employee(self) -> None:
        if not self.selected_employee_id:
            messagebox.showwarning("Select Employee", "Select an employee first.")
            return
        try:
            self.employee_service.update_employee(
                self.selected_employee_id,
                self.employee_name_var.get(),
                self.employee_code_var.get(),
                self.employee_notes_var.get(),
            )
            self.refresh_employees()
            self.refresh_current_view()
        except ValidationError as error:
            show_validation_error(error)
        except Exception as error:  # pragma: no cover
            show_unexpected_error(error)

    def refresh_employees(self) -> None:
        employees = self.employee_service.list_employees(include_archived=True)
        self.account_panel.set_accounts(employees)
        company_owes = sum(
            employee.current_balance for employee in employees if employee.balance_direction.value == "company_owes_employee"
        )
        employee_owes = sum(
            employee.current_balance for employee in employees if employee.balance_direction.value == "employee_owes_company"
        )
        self.totals_var.set(
            f"Totals | company owes employees: {company_owes:.2f} | employees owe company: {employee_owes:.2f}"
        )

    def on_employee_selected(self, employee_id: str) -> None:
        self.selected_employee_id = employee_id
        ledger = self.ledger_service.get_employee_ledger(employee_id)
        employee = ledger["employee"]
        self.employee_name_var.set(employee.full_name)
        self.employee_code_var.set(employee.code)
        self.employee_notes_var.set(employee.notes)
        self.transaction_form.clear()
        self.refresh_current_view()

    def refresh_current_view(self) -> None:
        try:
            if not self.selected_employee_id:
                self.summary_var.set("No employee selected.")
                return
            ledger = self.ledger_service.get_employee_ledger(self.selected_employee_id)
            employee = ledger["employee"]
            self.summary_var.set(
                f"{employee.full_name} | {employee.balance_direction.value} | {employee.current_balance:.2f}"
            )
            self._populate_transactions(ledger["transactions"])
            self.refresh_employees()
        except ValidationError as error:
            show_validation_error(error)

    def _populate_transactions(self, transactions) -> None:
        for item in self.tree.get_children():
            self.tree.delete(item)
        for transaction in transactions:
            self.tree.insert(
                "",
                tk.END,
                iid=transaction.id,
                values=(
                    transaction.transaction_date,
                    transaction.direction.value,
                    f"{transaction.amount:.2f}",
                    f"{transaction.open_amount:.2f}",
                    transaction.status.value,
                    transaction.description,
                    transaction.receipt_reference,
                ),
            )

    def save_transaction(self, payload: dict) -> None:
        if not self.selected_employee_id:
            messagebox.showwarning("Select Employee", "Select an employee before saving a transaction.")
            return
        try:
            if payload["mode"] == "edit" and payload["transaction_id"]:
                self.ledger_service.edit_transaction(
                    transaction_id=payload["transaction_id"],
                    transaction_date=payload["transaction_date"],
                    amount=payload["amount"],
                    direction=payload["direction"],
                    description=payload["description"],
                    receipt_reference=payload["receipt_reference"],
                    correction_note=payload["correction_note"],
                )
            else:
                self.ledger_service.create_transaction(
                    employee_id=self.selected_employee_id,
                    transaction_date=payload["transaction_date"],
                    amount=payload["amount"],
                    direction=payload["direction"],
                    description=payload["description"],
                    receipt_reference=payload["receipt_reference"],
                )
            self.transaction_form.clear()
            self.refresh_current_view()
        except ValidationError as error:
            show_validation_error(error)
        except Exception as error:  # pragma: no cover
            show_unexpected_error(error)

    def on_transaction_selected(self, _event) -> None:
        selected = self.tree.selection()
        self.selected_transaction_id = selected[0] if selected else None

    def load_selected_transaction(self) -> None:
        if not self.selected_transaction_id:
            messagebox.showwarning("Select Transaction", "Select a transaction first.")
            return
        transaction = self.transaction_repository.get(self.selected_transaction_id)
        if transaction:
            self.transaction_form.load_transaction(transaction)

    def open_settlement_dialog(self) -> None:
        if not self.selected_transaction_id:
            messagebox.showwarning("Select Transaction", "Select a transaction first.")
            return
        transaction = self.transaction_repository.get(self.selected_transaction_id)
        if not transaction:
            messagebox.showwarning("Missing", "Transaction was not found.")
            return
        if transaction.open_amount <= 0:
            messagebox.showinfo("Already Settled", "The selected transaction is already settled.")
            return
        SettlementDialog(self, transaction, self.save_settlement)

    def save_settlement(self, payload: dict) -> None:
        try:
            self.settlement_service.create_settlement(
                transaction_id=payload["transaction_id"],
                settlement_date=payload["settlement_date"],
                amount=payload["amount"],
                settlement_type=payload["settlement_type"],
                description=payload["description"],
                receipt_reference=payload["receipt_reference"],
            )
            self.refresh_current_view()
        except ValidationError as error:
            show_validation_error(error)
        except Exception as error:  # pragma: no cover
            show_unexpected_error(error)

    def apply_filters(self, payload: dict) -> None:
        try:
            rows = self.ledger_service.filter_transactions(
                employee_id=self.selected_employee_id,
                date_from=payload["date_from"] or None,
                date_to=payload["date_to"] or None,
                direction=payload["direction"] or None,
                status=payload["status"] or None,
                include_archived=payload["include_archived"],
            )
            for item in self.tree.get_children():
                self.tree.delete(item)
            for row in rows:
                self.tree.insert(
                    "",
                    tk.END,
                    iid=row["id"],
                    values=(
                        row["transaction_date"],
                        row["direction"],
                        f"{float(row['amount']):.2f}",
                        f"{float(row['open_amount']):.2f}",
                        row["status"],
                        row["description"],
                        row["receipt_reference"],
                    ),
                )
            self.summary_var.set(f"Filtered rows: {len(rows)}")
        except ValidationError as error:
            show_validation_error(error)

    def export_csv(self) -> None:
        path = filedialog.asksaveasfilename(
            title="Export CSV",
            defaultextension=".csv",
            filetypes=[("CSV Files", "*.csv")],
            initialfile="employee-ledger-export.csv",
        )
        if not path:
            return
        try:
            exported = self.export_service.export_transactions(
                output_path=path,
                employee_id=self.selected_employee_id,
                date_from=self.filters_panel.date_from_var.get() or None,
                date_to=self.filters_panel.date_to_var.get() or None,
                direction=self.filters_panel.direction_var.get() or None,
                status=self.filters_panel.status_var.get() or None,
                include_archived=self.filters_panel.include_archived_var.get(),
            )
            messagebox.showinfo("Export Complete", f"Exported to {exported}")
        except ValidationError as error:
            show_validation_error(error)
        except Exception as error:  # pragma: no cover
            show_unexpected_error(error)

    def archive_selected_employee(self) -> None:
        if not self.selected_employee_id:
            messagebox.showwarning("Select Employee", "Select an employee first.")
            return
        self.employee_service.archive_employee(self.selected_employee_id, True)
        self.refresh_employees()
        self.refresh_current_view()
