import unittest
from src.salon_manager import SalonManager

class SalonManagerTests(unittest.TestCase):
    def setUp(self):
        self.salon = SalonManager()

    def test_add_appointment(self):
        self.salon.add_appointment("Asha", "Facial", 800)
        self.assertEqual(len(self.salon.list_appointments()), 1)

    def test_reject_zero_price(self):
        with self.assertRaises(ValueError):
            self.salon.add_appointment("Asha", "Facial", 0)

    def test_completed_revenue_only(self):
        self.salon.add_appointment("Asha", "Facial", 800)
        self.salon.add_appointment("Riya", "Hair Spa", 1200)
        self.salon.complete_appointment(0)
        self.assertEqual(self.salon.total_revenue(), 800)

if __name__ == "__main__":
    unittest.main()
