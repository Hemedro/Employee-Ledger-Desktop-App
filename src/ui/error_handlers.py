from __future__ import annotations

from tkinter import messagebox

from models.common import ValidationError


def show_validation_error(error: ValidationError) -> None:
    messagebox.showerror("Validation Error", str(error))


def show_unexpected_error(error: Exception) -> None:
    messagebox.showerror("Unexpected Error", str(error))
