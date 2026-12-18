from dataclasses import dataclass, asdict
from pathlib import Path
import csv

@dataclass
class Appointment:
    customer: str
    service: str
    price: float
    status: str = "Booked"

class SalonManager:
    def __init__(self):
        self.appointments = []

    def add_appointment(self, customer, service, price):
        customer, service = customer.strip(), service.strip()
        if not customer or not service:
            raise ValueError("Customer and service names cannot be empty.")
        price = float(price)
        if price <= 0:
            raise ValueError("Price must be greater than zero.")
        item = Appointment(customer, service, price)
        self.appointments.append(item)
        return item

    def list_appointments(self):
        return self.appointments.copy()

    def complete_appointment(self, index):
        if index < 0 or index >= len(self.appointments):
            raise IndexError("Appointment number does not exist.")
        self.appointments[index].status = "Completed"

    def total_revenue(self):
        return sum(a.price for a in self.appointments if a.status == "Completed")

    def service_summary(self):
        result = {}
        for a in self.appointments:
            result[a.service] = result.get(a.service, 0) + 1
        return result

    def save_csv(self, path):
        path = Path(path)
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=["customer","service","price","status"])
            writer.writeheader()
            for a in self.appointments:
                writer.writerow(asdict(a))

    def load_csv(self, path):
        path = Path(path)
        if not path.exists():
            return
        with path.open("r", newline="", encoding="utf-8") as f:
            for row in csv.DictReader(f):
                try:
                    self.appointments.append(Appointment(row["customer"],row["service"],float(row["price"]),row.get("status","Booked")))
                except (KeyError, ValueError):
                    continue
