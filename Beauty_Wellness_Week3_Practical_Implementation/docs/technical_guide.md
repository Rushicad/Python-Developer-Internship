# Technical Guide

## Problem and users
Small beauty and wellness businesses often need a simple way to keep appointment records and review basic revenue information. This project demonstrates a lightweight local tool for a salon owner or receptionist.

## Requirements
1. Add an appointment with an ID, customer, service, date, duration, amount and status.
2. Display appointments in date order.
3. Change appointment status.
4. Reject incomplete or invalid data and duplicate IDs.
5. Summarize revenue from completed appointments only.
6. Group completed revenue by service and count non-cancelled visits by customer.

## Architecture
The application uses a simple layered structure:
- Model: `Appointment` represents one record and validates its fields.
- Storage: `AppointmentStorage` reads and writes CSV data.
- Service: `SalonService` applies appointment rules.
- Reporting: pure functions calculate business summaries.
- CLI: `main.py` accepts commands and displays results.

This separation keeps file handling, business rules and user interaction independent. It also makes the service and report logic easier to test.

## Data design
The CSV columns are `appointment_id`, `customer_name`, `service`, `appointment_date`, `duration_minutes`, `amount`, and `status`. The appointment ID is treated as unique. Dates use ISO format (`YYYY-MM-DD`). Amounts are stored as decimal text to two places.

## Reliability decisions
- Validate data before saving it.
- Reject duplicate appointment IDs.
- Use a temporary file before replacing the CSV during a save.
- Show clear errors for missing records and invalid status values.
- Count revenue only for completed appointments; booked and cancelled appointments are not treated as earned revenue.

## Known limitations and next steps
This is a local, single-user learning application. It does not provide a graphical interface, login/roles, online booking, payment processing, concurrent-user protection, tax handling or database backups. A production version should use a database, authentication, audit history, privacy controls and stronger transaction handling. Customer names are used for a simple demonstration; real deployments should minimize and protect personal information.
