from pathlib import Path
from src.salon_manager import SalonManager

BASE = Path(__file__).resolve().parent
DATA_FILE = BASE / "data" / "appointments.csv"

def show_menu():
    print("\n=== BEAUTY & WELLNESS SALON MANAGER ===")
    print("1. Add appointment")
    print("2. View appointments")
    print("3. Mark appointment completed")
    print("4. Show completed-service revenue")
    print("5. Show service summary")
    print("6. Save and exit")

def main():
    salon = SalonManager()
    salon.load_csv(DATA_FILE)
    while True:
        show_menu()
        choice = input("Choose 1-6: ").strip()
        try:
            if choice == "1":
                customer = input("Customer name: ")
                service = input("Service name: ")
                price = input("Price: ")
                item = salon.add_appointment(customer, service, price)
                print(f"Added appointment for {item.customer}.")
            elif choice == "2":
                if not salon.list_appointments():
                    print("No appointments found.")
                for n, a in enumerate(salon.list_appointments(), 1):
                    print(f"{n}. {a.customer} | {a.service} | {a.price:.2f} | {a.status}")
            elif choice == "3":
                for n, a in enumerate(salon.list_appointments(), 1):
                    print(f"{n}. {a.customer} - {a.service} ({a.status})")
                number = int(input("Appointment number: "))
                salon.complete_appointment(number - 1)
                print("Appointment marked completed.")
            elif choice == "4":
                print(f"Completed-service revenue: {salon.total_revenue():.2f}")
            elif choice == "5":
                for service, count in salon.service_summary().items():
                    print(f"{service}: {count} appointment(s)")
            elif choice == "6":
                salon.save_csv(DATA_FILE)
                print(f"Saved records to {DATA_FILE}")
                break
            else:
                print("Choose a number from 1 to 6.")
        except ValueError as e:
            print(f"Input error: {e}")
        except IndexError as e:
            print(f"Selection error: {e}")

if __name__ == "__main__":
    main()
