import tempfile
import unittest
from pathlib import Path

from src.salon_app.models import Appointment
from src.salon_app.storage import AppointmentStorage
from src.salon_app.services import SalonService
from src.salon_app.reports import revenue_summary, service_summary, customer_visit_counts

class SalonAppTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.storage = AppointmentStorage(Path(self.temp_dir.name) / "appointments.csv")
        self.service = SalonService(self.storage)

    def tearDown(self):
        self.temp_dir.cleanup()

    def sample(self, appointment_id="A100", status="Booked", customer="Asha",
               service="Facial", amount=1200.0):
        return Appointment(appointment_id, customer, service, "2026-12-20", 60, amount, status)

    def test_add_and_read_appointment(self):
        self.service.add_appointment(self.sample())
        self.assertEqual(self.service.find_appointment("A100").customer_name, "Asha")

    def test_duplicate_id_is_rejected(self):
        self.service.add_appointment(self.sample())
        with self.assertRaisesRegex(ValueError, "already exists"):
            self.service.add_appointment(self.sample())

    def test_blank_customer_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "Customer name"):
            self.service.add_appointment(self.sample(customer=" "))

    def test_invalid_date_is_rejected(self):
        item = self.sample()
        item.appointment_date = "20-12-2026"
        with self.assertRaisesRegex(ValueError, "YYYY-MM-DD"):
            self.service.add_appointment(item)

    def test_zero_duration_is_rejected(self):
        item = self.sample()
        item.duration_minutes = 0
        with self.assertRaisesRegex(ValueError, "Duration"):
            self.service.add_appointment(item)

    def test_negative_amount_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "negative"):
            self.service.add_appointment(self.sample(amount=-1))

    def test_status_can_be_updated(self):
        self.service.add_appointment(self.sample())
        updated = self.service.update_status("A100", "Completed")
        self.assertEqual(updated.status, "Completed")

    def test_missing_appointment_update_returns_clear_error(self):
        with self.assertRaisesRegex(ValueError, "No appointment found"):
            self.service.update_status("MISSING", "Completed")

    def test_revenue_uses_completed_appointments_only(self):
        records = [self.sample("A1", "Completed", amount=1000),
                   self.sample("A2", "Booked", amount=500),
                   self.sample("A3", "Cancelled", amount=900)]
        self.assertEqual(revenue_summary(records), {
            "completed_appointments": 1, "total_revenue": 1000.0, "average_bill": 1000.0
        })

    def test_service_summary_groups_completed_revenue(self):
        records = [self.sample("A1", "Completed", service="Facial", amount=1000),
                   self.sample("A2", "Completed", service="Massage", amount=1500),
                   self.sample("A3", "Booked", service="Facial", amount=700)]
        result = service_summary(records)
        self.assertEqual(result["Facial"]["revenue"], 1000.0)
        self.assertEqual(result["Massage"]["completed_appointments"], 1)

    def test_customer_counts_exclude_cancelled(self):
        records = [self.sample("A1", "Completed", customer="Asha"),
                   self.sample("A2", "Booked", customer="Asha"),
                   self.sample("A3", "Cancelled", customer="Riya")]
        self.assertEqual(customer_visit_counts(records), {"Asha": 2})

    def test_empty_revenue_report_is_safe(self):
        self.assertEqual(revenue_summary([]), {
            "completed_appointments": 0, "total_revenue": 0, "average_bill": 0.0
        })

if __name__ == "__main__":
    unittest.main()
