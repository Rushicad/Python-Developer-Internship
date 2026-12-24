import argparse
from pathlib import Path
from src.salon_app.models import Appointment
from src.salon_app.storage import AppointmentStorage
from src.salon_app.services import SalonService
from src.salon_app.reports import revenue_summary, service_summary, customer_visit_counts

ROOT = Path(__file__).resolve().parent
DEFAULT_DATA = ROOT / "data" / "appointments.csv"

def build_parser():
    parser = argparse.ArgumentParser(
        description="Manage appointments and simple reports for a beauty & wellness salon."
    )
    parser.add_argument("--data", default=str(DEFAULT_DATA), help="Path to the appointment CSV file.")
    commands = parser.add_subparsers(dest="command", required=True)

    commands.add_parser("list", help="List all appointments.")

    add = commands.add_parser("add", help="Add a new appointment.")
    add.add_argument("--id", required=True, dest="appointment_id")
    add.add_argument("--customer", required=True)
    add.add_argument("--service", required=True)
    add.add_argument("--date", required=True, dest="appointment_date", help="YYYY-MM-DD")
    add.add_argument("--duration", required=True, type=int, dest="duration_minutes")
    add.add_argument("--amount", required=True, type=float)
    add.add_argument("--status", choices=["Booked", "Completed", "Cancelled"], default="Booked")

    status = commands.add_parser("status", help="Update an appointment status.")
    status.add_argument("--id", required=True, dest="appointment_id")
    status.add_argument("--value", required=True, choices=["Booked", "Completed", "Cancelled"])

    commands.add_parser("report", help="Show revenue, service and customer summaries.")
    return parser

def main():
    args = build_parser().parse_args()
    service = SalonService(AppointmentStorage(Path(args.data)))

    try:
        if args.command == "add":
            service.add_appointment(Appointment(
                args.appointment_id, args.customer, args.service, args.appointment_date,
                args.duration_minutes, args.amount, args.status
            ))
            print(f"Appointment {args.appointment_id} added successfully.")
        elif args.command == "list":
            records = service.list_appointments()
            if not records:
                print("No appointments found.")
            for item in records:
                print(f"{item.appointment_id} | {item.appointment_date} | {item.customer_name} | "
                      f"{item.service} | {item.duration_minutes} min | "
                      f"Rs. {item.amount:.2f} | {item.status}")
        elif args.command == "status":
            updated = service.update_status(args.appointment_id, args.value)
            print(f"{updated.appointment_id} status updated to {updated.status}.")
        elif args.command == "report":
            records = service.list_appointments()
            summary = revenue_summary(records)
            print("SALON PERFORMANCE SUMMARY")
            print(f"Completed appointments: {summary['completed_appointments']}")
            print(f"Total revenue: Rs. {summary['total_revenue']:.2f}")
            print(f"Average bill: Rs. {summary['average_bill']:.2f}")
            print("\nREVENUE BY SERVICE")
            for name, values in service_summary(records).items():
                print(f"{name}: {values['completed_appointments']} appointments, "
                      f"Rs. {values['revenue']:.2f}")
            print("\nCUSTOMER VISIT COUNTS")
            for name, count in customer_visit_counts(records).items():
                print(f"{name}: {count}")
    except (ValueError, OSError) as error:
        raise SystemExit(f"Error: {error}")

if __name__ == "__main__":
    main()
