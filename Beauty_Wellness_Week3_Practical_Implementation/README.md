# Beauty & Wellness Salon Management System — Week 3

A small command-line application built with Python to manage salon appointments and produce basic business summaries. It is designed as a practical implementation project: the code is split into clear modules, data is stored in CSV, input is validated, and core behaviour is covered by automated unit tests.

## Features

- Add and list salon appointments.
- Update an appointment to Booked, Completed, or Cancelled.
- Validate required fields, dates, duration, amount, status and duplicate IDs.
- Store records in a CSV file so data remains available between runs.
- Report completed appointment revenue, average bill, service revenue and customer visit counts.
- Run without third-party dependencies.

## Requirements

Python 3.9 or newer. The project uses only the Python standard library.

## Run

Open a terminal in this folder:

```bash
python main.py list
python main.py report
```

Add an appointment:

```bash
python main.py add --id A014 --customer "Meera Shah" --service "Facial" --date 2026-12-28 --duration 60 --amount 1500
```

Mark it completed:

```bash
python main.py status --id A014 --value Completed
```

Use another CSV file:

```bash
python main.py --data data/demo.csv list
```

## Test

```bash
python -m unittest discover -s tests -v
```

## Project layout

- `main.py` — command-line interface.
- `src/salon_app/models.py` — appointment data model and validation.
- `src/salon_app/storage.py` — CSV read/write operations.
- `src/salon_app/services.py` — appointment business rules.
- `src/salon_app/reports.py` — revenue and customer summaries.
- `tests/` — automated tests.
- `data/appointments.csv` — small illustrative dataset.
- `docs/` — design and testing notes.

## Data note

The included appointments are fictional sample records created for learning and demonstration. They are not real salon or customer data. Revenue values are illustrative and should not be presented as actual business performance.
