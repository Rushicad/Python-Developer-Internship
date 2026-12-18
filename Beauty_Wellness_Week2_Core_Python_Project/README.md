# Week 2 – Core Python Concepts and Skills

A command-line Beauty & Wellness Salon Manager built with Python fundamentals.

## Concepts demonstrated
Variables, data types, type conversion, conditions, loops, functions, lists, dictionaries, classes, objects, CSV file handling, exception handling, modular code and unit testing.

## Structure
```text
Beauty_Wellness_Week2_Core_Python_Project/
├── data/appointments.csv
├── src/salon_manager.py
├── tests/test_salon_manager.py
├── docs/learning_notes.md
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Run on Windows (VS Code terminal)
```powershell
py -m venv .venv
.venv\Scripts\activate
py main.py
```
No third-party packages are required. Python 3.10+ recommended.

## Run tests
```powershell
py -m unittest discover -s tests
```

## Menu
1. Add appointment
2. View appointments
3. Mark appointment completed
4. Show completed-service revenue
5. Show service summary
6. Save and exit

Records are stored in `data/appointments.csv`.

## Important
This is a learning demonstration based on the broad Week 2 screenshot. It is not a production booking system. Run it yourself, review the code, and add your own learning observations before submission.
