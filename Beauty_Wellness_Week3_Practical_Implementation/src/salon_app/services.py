from typing import List
from .models import Appointment, VALID_STATUSES
from .storage import AppointmentStorage

class SalonService:
    def __init__(self, storage: AppointmentStorage):
        self.storage = storage

    def list_appointments(self) -> List[Appointment]:
        return sorted(self.storage.load_all(), key=lambda item: (item.appointment_date, item.appointment_id))

    def add_appointment(self, appointment: Appointment) -> None:
        appointment.validate()
        records = self.storage.load_all()
        if any(item.appointment_id == appointment.appointment_id for item in records):
            raise ValueError(f"Appointment ID '{appointment.appointment_id}' already exists.")
        records.append(appointment)
        self.storage.save_all(records)

    def update_status(self, appointment_id: str, status: str) -> Appointment:
        if status not in VALID_STATUSES:
            raise ValueError(f"Status must be one of: {', '.join(sorted(VALID_STATUSES))}.")
        records = self.storage.load_all()
        for item in records:
            if item.appointment_id == appointment_id:
                item.status = status
                self.storage.save_all(records)
                return item
        raise ValueError(f"No appointment found with ID '{appointment_id}'.")

    def find_appointment(self, appointment_id: str) -> Appointment:
        for item in self.storage.load_all():
            if item.appointment_id == appointment_id:
                return item
        raise ValueError(f"No appointment found with ID '{appointment_id}'.")
