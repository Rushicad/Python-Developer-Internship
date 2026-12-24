# Testing and Review Record

## Automated checks
The project includes unit tests for:
- successful add and read;
- duplicate appointment ID;
- blank customer name;
- invalid date format;
- zero duration;
- negative amount;
- status update;
- updating an unknown ID;
- revenue calculation using completed records only;
- service-wise revenue grouping;
- customer visit counts excluding cancelled appointments;
- an empty revenue report.

Run the tests from the project root:

```bash
python -m unittest discover -s tests -v
```

The expected result is 12 passing tests. The actual run result is recorded in the accompanying Week 3 report.

## Manual acceptance checklist
- [ ] List the supplied sample appointments.
- [ ] Add a new appointment and confirm it appears in the list.
- [ ] Mark the appointment Completed and run the report.
- [ ] Try a duplicate ID and confirm a clear error is displayed.
- [ ] Try an invalid date and confirm it is rejected.

## Review and feedback
No mentor feedback or external quiz result was supplied with the task brief, so none is claimed in this report. The automated test suite provides reproducible technical evidence. Mentor comments can be added here after an actual review.

## Evidence integrity
The included CSV is fictional sample data. Output values demonstrate program behaviour only and are not findings about a real salon.
