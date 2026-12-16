# QA Automation Framework

![Tests](https://github.com/higgins199/qa-automation-framework/actions/workflows/tests.yml/badge.svg)

Automated UI and API tests written with Python, Playwright and pytest. Tests run automatically on every push using GitHub Actions.

## What is tested

**UI tests**
- OrangeHRM demo (HR system): login (valid, invalid, empty), menu navigation, adding an employee (valid and missing required field)
- Sauce Demo (online shop): login

**API tests** (Restful-Booker)
- Get all bookings and get a booking that does not exist (404)
- Create a booking and read it back
- Delete a booking without logging in (403, access refused)

Each feature has a happy path test and a negative test.

## Tools

Python, Playwright, pytest, requests, GitHub Actions

## Project structure

```
tests/
├── ui/
│   ├── test_login.py
│   └── test_orangehrm_login.py
└── api/
    └── test_booking_api.py
```

## How to run

```
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
playwright install
pytest tests/api
pytest tests/ui --headed
```

## Next steps

- Add search tests for OrangeHRM employees
- Add test data files and reports