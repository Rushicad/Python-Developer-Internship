import csv
from pathlib import Path
from typing import List
from .models import Appointment

FIELDS = [
    "appointment_id", "customer_name", "service", "appointment_date",
    "duration_minutes", "amount", "status"
]

class AppointmentStorage:
    """CSV-based storage; the file is created automatically when needed."""

    def __init__(self, file_path: Path):
        self.file_path = Path(file_path)
        self.file_path.parent.mkdir(parents=True, exist_ok=True)
        if not self.file_path.exists():
            with self.file_path.open("w", newline="", encoding="utf-8") as handle:
                csv.DictWriter(handle, fieldnames=FIELDS).writeheader()

    def load_all(self) -> List[Appointment]:
        with self.file_path.open("r", newline="", encoding="utf-8") as handle:
            reader = csv.DictReader(handle)
            return [Appointment.from_dict(row) for row in reader]

    def save_all(self, appointments: List[Appointment]) -> None:
        temporary = self.file_path.with_suffix(self.file_path.suffix + ".tmp")
        with temporary.open("w", newline="", encoding="utf-8") as handle:
            writer = csv.DictWriter(handle, fieldnames=FIELDS)
            writer.writeheader()
            writer.writerows(item.to_dict() for item in appointments)
        temporary.replace(self.file_path)
