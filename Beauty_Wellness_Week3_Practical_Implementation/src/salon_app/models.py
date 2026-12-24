from dataclasses import dataclass
from datetime import date
from typing import Dict

VALID_STATUSES = {"Booked", "Completed", "Cancelled"}

@dataclass
class Appointment:
    appointment_id: str
    customer_name: str
    service: str
    appointment_date: str
    duration_minutes: int
    amount: float
    status: str = "Booked"

    def validate(self) -> None:
        if not self.appointment_id.strip():
            raise ValueError("Appointment ID is required.")
        if not self.customer_name.strip():
            raise ValueError("Customer name is required.")
        if not self.service.strip():
            raise ValueError("Service name is required.")
        try:
            date.fromisoformat(self.appointment_date)
        except ValueError as exc:
            raise ValueError("Appointment date must use YYYY-MM-DD format.") from exc
        if self.duration_minutes <= 0:
            raise ValueError("Duration must be greater than zero.")
        if self.amount < 0:
            raise ValueError("Amount cannot be negative.")
        if self.status not in VALID_STATUSES:
            raise ValueError(f"Status must be one of: {', '.join(sorted(VALID_STATUSES))}.")

    def to_dict(self) -> Dict[str, str]:
        return {
            "appointment_id": self.appointment_id.strip(),
            "customer_name": self.customer_name.strip(),
            "service": self.service.strip(),
            "appointment_date": self.appointment_date,
            "duration_minutes": str(self.duration_minutes),
            "amount": f"{self.amount:.2f}",
            "status": self.status,
        }

    @classmethod
    def from_dict(cls, row: Dict[str, str]) -> "Appointment":
        return cls(
            appointment_id=row["appointment_id"],
            customer_name=row["customer_name"],
            service=row["service"],
            appointment_date=row["appointment_date"],
            duration_minutes=int(row["duration_minutes"]),
            amount=float(row["amount"]),
            status=row["status"],
        )
