from __future__ import annotations

import uuid

from models.common import ValidationError
from repositories.employee_repository import EmployeeRepository


class EmployeeService:
    def __init__(self, employee_repository: EmployeeRepository) -> None:
        self.employee_repository = employee_repository

    def create_employee(self, full_name: str, code: str = "", notes: str = "") -> str:
        full_name = full_name.strip()
        if not full_name:
            raise ValidationError("Employee name is required.")
        employee_id = str(uuid.uuid4())
        self.employee_repository.create(employee_id, full_name, code.strip(), notes.strip())
        return employee_id

    def update_employee(self, employee_id: str, full_name: str, code: str = "", notes: str = "") -> None:
        full_name = full_name.strip()
        if not full_name:
            raise ValidationError("Employee name is required.")
        self.employee_repository.update(employee_id, full_name, code.strip(), notes.strip())

    def archive_employee(self, employee_id: str, is_archived: bool = True) -> None:
        self.employee_repository.archive(employee_id, is_archived)

    def list_employees(self, include_archived: bool = False):
        return self.employee_repository.list(include_archived=include_archived)
